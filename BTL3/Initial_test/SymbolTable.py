from StaticError import *
from Symbol import *
from functools import *

def simulate(command_list):
    """
    Executes a list of commands and processes them sequentially.

    Args:
        list_of_commands (list[str]): A list of commands to be executed.

    Returns:
        list[str]: A list of return messages corresponding to each command.
    """
    def is_valid_identifier(name):
        return (name and name[0].islower() and name[0] != '_' and 
                all(c.isalnum() or c == '_' for c in name))

    def is_valid_type(typ):
        return typ in ['number', 'string']

    def get_value_type(value):
        if (len(value) >= 2 and value[0] == "'" and value[-1] == "'" and 
            all(c.isalnum() or c in ' _' for c in value[1:-1])):
            return 'string'
        if value.isdigit() or (value.startswith('-') and value[1:].isdigit()):
            return 'number'
        if is_valid_identifier(value):
            return 'id'
        return None

    def lookup_symbol(name, env):
        def scan_level(level, symbols):
            if not symbols:
                return None, -1
            if symbols[0].name == name:
                return symbols[0], level
            return scan_level(level, symbols[1:])
        
        def scan_env(levels):
            if not levels:
                return None, -1
            symbol, level = scan_level(len(levels)-1, levels[-1])
            if symbol:
                return symbol, level
            return scan_env(levels[:-1])
        
        return scan_env(env)

    def execute_commands(commands, env, results):
        if not commands:
            if len(env) > 1:
                raise UnclosedBlock(len(env) - 1)
            return results

        command = commands[0]


        if not command.strip():
            raise InvalidInstruction("Invalid command")
    
        if command[0] == ' ':
            raise InvalidInstruction("Invalid command")
        
        if '\t' in command:
            raise InvalidInstruction("Invalid command")

        if command != command.strip():
            raise InvalidInstruction(command)

        tokens = command.split()
        if len(tokens) != len(command.split(' ')):
            raise InvalidInstruction(command)
        
        if not tokens:
            raise InvalidInstruction(command)

        op = tokens[0]

        try:
            if op == 'INSERT':
                if len(tokens) != 3 or not is_valid_identifier(tokens[1]) or not is_valid_type(tokens[2]):
                    raise InvalidInstruction(command)
                var_name, var_type = tokens[1], tokens[2]
                sym, level = lookup_symbol(var_name, env)
                if sym and level == len(env) - 1:
                    raise Redeclared(command)
                new_scope = env[-1] + [Symbol(var_name, var_type)]
                new_env = env[:-1] + [new_scope]
                return execute_commands(
                    commands[1:], 
                    new_env, 
                    results + ["success"]
                )

            elif op == 'ASSIGN':
                if len(tokens) != 3 or not is_valid_identifier(tokens[1]):
                    raise InvalidInstruction(command)
                target, value = tokens[1], tokens[2]
                target_sym, _ = lookup_symbol(target, env)
                if not target_sym:
                    raise Undeclared(command)
                
                def resolve_value_type(val):
                    val_type = get_value_type(val)
                    if val_type == 'id':
                        sym, _ = lookup_symbol(val, env)
                        if not sym:
                            raise Undeclared(command)
                        return sym.typ
                    if not val_type:
                        raise InvalidInstruction(command)
                    return val_type
    
                actual_type = resolve_value_type(value)
                if target_sym.typ != actual_type:
                    raise TypeMismatch(command)

                return execute_commands(
                    commands[1:], 
                    env, 
                    results + ["success"]
                )

            elif op == 'LOOKUP':
                if len(tokens) != 2 or not is_valid_identifier(tokens[1]) or command != f"LOOKUP {tokens[1]}":
                    raise InvalidInstruction(command)
                var_name = tokens[1]
                _, level = lookup_symbol(var_name, env)
                if level == -1:
                    raise Undeclared(command)
                return execute_commands(
                    commands[1:], 
                    env, 
                    results + [str(level)]
                )

            elif op == 'BEGIN':
                if len(tokens) != 1:
                    raise InvalidInstruction(command)
                return execute_commands(
                    commands[1:], 
                    env + [[]], 
                    results
                )

            elif op == 'END':
                if len(tokens) != 1:
                    raise InvalidInstruction(command)
                if len(env) == 1:
                    raise UnknownBlock()
                return execute_commands(
                    commands[1:], 
                    env[:-1], 
                    results
                )

            elif op == 'PRINT':
                if len(tokens) != 1:
                    raise InvalidInstruction(command)

                print_symbols = list(reversed(reduce(
                    lambda acc, pair: acc if pair[0] in {x[0] for x in acc} else acc + [pair],
                    reduce(
                        lambda acc, idx: acc + [(sym.name, idx) for sym in env[idx][::-1]],
                        reversed(range(len(env))),
                        []
                    ),
                    []
                )))

                return execute_commands(
                    commands[1:],
                    env,
                    results + [' '.join(f'{name}//{level}' for name, level in print_symbols)]
                )

            elif op == 'RPRINT':
                if len(tokens) != 1:
                    raise InvalidInstruction(command)

                rprint_symbols = reduce(
                    lambda acc, pair: acc if pair[0] in {x[0] for x in acc} else acc + [pair],
                    reduce(
                        lambda acc, idx: acc + [(sym.name, idx) for sym in env[idx][::-1]],
                        reversed(range(len(env))),
                        []
                    ),
                    []
                )

                return execute_commands(
                    commands[1:],
                    env,
                    results + [' '.join(f'{name}//{level}' for name, level in rprint_symbols)]
                )

            else:
                raise InvalidInstruction(command)

        except StaticError as e:
            return [str(e)]

    try:
        return execute_commands(command_list, [[]], [])
    except StaticError as e:
        return [str(e)]