from StaticError import *
from Symbol import *
from functools import reduce

def simulate(list_of_commands):
    def is_valid_identifier(name):
        return name and name[0].islower() and all(c.isalnum() or c == '_' for c in name)

    def process_command(acc, command):
        env, outputs, decl_order = acc
        try:
            tokens = command.strip().split()
            if not tokens:
                raise InvalidInstruction(command)

            cmd = tokens[0]

            if cmd == "INSERT":
                if len(tokens) != 3 or tokens[2] not in ["number", "string"] or not is_valid_identifier(tokens[1]):
                    raise InvalidInstruction(command)
                name, typ = tokens[1], tokens[2]
                curr_scope = env[-1]
                if any(sym.name == name for sym in curr_scope):
                    raise Redeclared(command)
                new_sym = Symbol(name, typ)
                new_scope = curr_scope + [new_sym]
                new_env = env[:-1] + [new_scope]
                new_decl_order = decl_order + [(name, len(env) - 1)]
                return (new_env, outputs + ["success"], new_decl_order)

            elif cmd == "ASSIGN":
                if len(tokens) != 3 or not is_valid_identifier(tokens[1]):
                    raise InvalidInstruction(command)
                lhs, rhs = tokens[1], tokens[2]
                lhs_sym = lookup(lhs, env)
                rhs_type = ("number" if rhs.isdigit() else
                            "string" if len(rhs) >= 2 and rhs[0] == rhs[-1] == "'" and (len(rhs) == 2 or all(c.isalnum() for c in rhs[1:-1]))
                            else lookup(rhs, env).typ)
                if lhs_sym.typ != rhs_type:
                    raise TypeMismatch(command)
                return (env, outputs, decl_order)

            elif cmd == "BEGIN":
                if len(tokens) != 1:
                    raise InvalidInstruction(command)
                return (env + [[]], outputs, decl_order)

            elif cmd == "END":
                if len(tokens) != 1:
                    raise InvalidInstruction(command)
                if len(env) <= 1:
                    raise UnknownBlock(command)
                return (env[:-1], outputs, decl_order)

            elif cmd == "LOOKUP":
                if len(tokens) != 2 or not is_valid_identifier(tokens[1]):
                    raise InvalidInstruction(command)
                name = tokens[1]
                result = lookup_level(name, env)
                return (env, outputs + [str(result)], decl_order)

            elif cmd == "PRINT":
                if len(tokens) != 1:
                    raise InvalidInstruction(command)
                printed = print_scope(env, decl_order)
                return (env, outputs + [printed], decl_order)

            elif cmd == "RPRINT":
                if len(tokens) != 1:
                    raise InvalidInstruction(command)
                printed = rprint_scope(env)
                return (env, outputs + [printed], decl_order)

            else:
                raise InvalidInstruction(command)

        except StaticError as e:
            raise type(e)(f"{command}")

    def lookup(name, env):
        for scope in reversed(env):
            for sym in scope:
                if sym.name == name:
                    return sym
        raise Undeclared(name)

    def lookup_level(name, env):
        for i in reversed(range(len(env))):
            if any(sym.name == name for sym in env[i]):
                return i
        raise Undeclared(name)

    def print_scope(env, decl_order):
        # Tạo tập hợp các identifier khả dụng và mức của chúng
        active_symbols = {}
        for lvl, scope in enumerate(env):
            for sym in scope:
                active_symbols[sym.name] = lvl  # Identifier ở khối con sẽ ghi đè khối cha

        # Lọc decl_order để chỉ giữ các identifier khả dụng, theo thứ tự khai báo
        result = [
            f"{name}//{active_symbols[name]}"
            for name, _ in decl_order
            if name in active_symbols
        ]

        # Loại bỏ trùng lặp, giữ lần xuất hiện cuối cùng (theo thứ tự khai báo)
        seen = set()
        final_result = []
        for item in reversed(result):
            name = item.split("//")[0]
            if name not in seen:
                seen.add(name)
                final_result.append(item)
        final_result.reverse()  # Đảo lại để giữ thứ tự khai báo ban đầu

        return " ".join(final_result) if final_result else ""

    def rprint_scope(env):
        def add_scope(acc, scope_level):
            scope, lvl = scope_level
            seen, ordered = acc
            rev_scope = scope[::-1]
            new_symbols = [s for s in rev_scope if s.name not in seen]
            new_seen = reduce(lambda d, s: {**d, s.name: f"{s.name}//{lvl}"}, new_symbols, seen)
            new_ordered = ordered + [(s.name, lvl) for s in new_symbols]
            return (new_seen, new_ordered)

        seen, ordered = reduce(
            add_scope,
            [(scope, lvl) for lvl, scope in enumerate(env)][::-1],
            ({}, [])
        )

        return " ".join([seen[name] for name, _ in ordered])

    try:
        env, result, _ = reduce(process_command, list_of_commands, ([[]], [], []))
        if len(env) > 1:
            raise UnclosedBlock(str(len(env)-1))
        return result
    except StaticError as e:
        return [str(e)]