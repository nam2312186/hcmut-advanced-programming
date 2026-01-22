import unittest
from TestUtils import TestUtils

class TestSymbolTable(unittest.TestCase):
    def test_0(self):
        input = ["INSERT a1 number", "INSERT b2 string"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 100))

    def test_1(self):
        input = ["INSERT x number", "INSERT y string", "INSERT x string"]
        expected = ["Redeclared: INSERT x string"]
        self.assertTrue(TestUtils.check(input, expected, 101))

    def test_2(self):
        input = [
            "INSERT x number",
            "INSERT y string",
            "ASSIGN x 15",
            "ASSIGN y 17",
            "ASSIGN x 'abc'",
        ]
        expected = ["TypeMismatch: ASSIGN y 17"]
        self.assertTrue(TestUtils.check(input, expected, 102))

    def test_3(self):
        input = [
            "INSERT x number",
            "INSERT y string",
            "BEGIN",
            "INSERT x number",
            "BEGIN",
            "INSERT y string",
            "END",
            "END",
        ]
        expected = ["success", "success", "success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 103))

    def test_4(self):
        input = [
            "INSERT x number",
            "INSERT y string",
            "BEGIN",
            "INSERT x number",
            "LOOKUP x",
            "LOOKUP y",
            "END",
        ]
        expected = ["success", "success", "success", "1", "0"]
        self.assertTrue(TestUtils.check(input, expected, 104))

    def test_5(self):
        input = [
            "INSERT x number",
            "INSERT y string",
            "BEGIN",
            "INSERT x number",
            "INSERT z number",
            "PRINT",
            "END",
        ]
        expected = ["success", "success", "success", "success", "y//0 x//1 z//1"]
        self.assertTrue(TestUtils.check(input, expected, 105))

    def test_6(self):
        input = [
            "INSERT x number",
            "INSERT y string",
            "BEGIN",
            "INSERT x number",
            "INSERT z number",
            "RPRINT",
            "END",
        ]
        expected = ["success", "success", "success", "success", "z//1 x//1 y//0"]
        self.assertTrue(TestUtils.check(input, expected, 106))

    def test_7(self):
        """Kiểm tra UnclosedBlock khi có BEGIN nhưng không có END tương ứng."""
        input = ["BEGIN", "INSERT k number", "INSERT m string"]
        expected = ["UnclosedBlock: 1"]
        self.assertTrue(TestUtils.check(input, expected, 107))

    def test_8(self):
        """Kiểm tra UnclosedBlock khi nhiều khối lồng nhau thiếu hai END."""
        input = ["INSERT k string", "BEGIN", "BEGIN", "INSERT m number", "INSERT n string", "BEGIN", "BEGIN", "END", "END"]
        expected = ["UnclosedBlock: 2"]
        self.assertTrue(TestUtils.check(input, expected, 108))

    def test_9(self):
        """Kiểm tra hành vi đúng khi khai báo một biến number."""
        input = ["INSERT k number"]
        expected = ["success"]
        self.assertTrue(TestUtils.check(input, expected, 109))

    def test_10(self):
        """Kiểm tra hành vi đúng khi khai báo hai biến trong scope toàn cục."""
        input = ["INSERT m number", "INSERT n string"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 110))

    def test_11(self):
        """Kiểm tra hành vi đúng khi có khối BEGIN và END với một biến."""
        input = ["BEGIN", "INSERT p number", "END"]
        expected = ["success"]
        self.assertTrue(TestUtils.check(input, expected, 111))

    def test_12(self):
        """Kiểm tra Undeclared khi LOOKUP biến n chưa khai báo."""
        input = ["LOOKUP n"]
        expected = ["Undeclared: LOOKUP n"]
        self.assertTrue(TestUtils.check(input, expected, 112))

    def test_13(self):
        """Kiểm tra LOOKUP với biến trong scope toàn cục."""
        input = ["INSERT z number", "LOOKUP z"]
        expected = ["success", "0"]
        self.assertTrue(TestUtils.check(input, expected, 113))

    def test_14(self):
        """Kiểm tra hành vi đúng khi gán số vào biến number."""
        input = ["INSERT w number", "ASSIGN w 5"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 114))

    def test_15(self):
        """Kiểm tra Undeclared khi gán biến p chưa khai báo."""
        input = ["INSERT z number", "ASSIGN p 5"]
        expected = ["Undeclared: ASSIGN p 5"]
        self.assertTrue(TestUtils.check(input, expected, 115))

    def test_16(self):
        """Kiểm tra hành vi đúng khi gán chuỗi vào biến string."""
        input = ["INSERT q string", "ASSIGN q 's'"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 116))

    def test_17(self):
        """Kiểm tra TypeMismatch khi gán số vào biến string."""
        input = ["INSERT q string", "ASSIGN q 5"]
        expected = ["TypeMismatch: ASSIGN q 5"]
        self.assertTrue(TestUtils.check(input, expected, 117))

    def test_18(self):
        """Kiểm tra Redeclared khi khai báo lại biến z trong cùng scope."""
        input = ["INSERT z number", "INSERT z number"]
        expected = ["Redeclared: INSERT z number"]
        self.assertTrue(TestUtils.check(input, expected, 118))

    def test_19(self):
        """Kiểm tra Redeclared khi khai báo lại biến w trong khối BEGIN."""
        input = ["BEGIN", "INSERT w number", "INSERT w string", "END"]
        expected = ["Redeclared: INSERT w string"]
        self.assertTrue(TestUtils.check(input, expected, 119))

    def test_20(self):
        """Kiểm tra hành vi đúng khi khai báo biến k trong các scope khác nhau."""
        input = ["INSERT k number", "BEGIN", "INSERT k string", "END"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 120))

    def test_21(self):
        """Kiểm tra Undeclared khi gán biến m chưa khai báo trong khối."""
        input = ["INSERT k number", "BEGIN", "INSERT k string", "ASSIGN m 18"]
        expected = ["Undeclared: ASSIGN m 18"]
        self.assertTrue(TestUtils.check(input, expected, 121))

    def test_22(self):
        """Kiểm tra hành vi đúng khi có hai khối lồng nhau."""
        input = ["INSERT r number", "BEGIN", "BEGIN", "END", "END"]
        expected = ["success"]
        self.assertTrue(TestUtils.check(input, expected, 122))

    def test_23(self):
        """Kiểm tra UnknownBlock khi dùng END mà không có BEGIN."""
        input = ["END"]
        expected = ["UnknownBlock"]
        self.assertTrue(TestUtils.check(input, expected, 123))

    def test_24(self):
        """Kiểm tra UnknownBlock khi có quá nhiều END so với BEGIN."""
        input = ["BEGIN", "END", "END"]
        expected = ["UnknownBlock"]
        self.assertTrue(TestUtils.check(input, expected, 124))

    def test_25(self):
        """Kiểm tra UnclosedBlock khi hai BEGIN thiếu END đầy đủ."""
        input = ["BEGIN", "BEGIN", "INSERT z number"]
        expected = ["UnclosedBlock: 2"]
        self.assertTrue(TestUtils.check(input, expected, 125))

    def test_26(self):
        """Kiểm tra UnclosedBlock khi khối lồng thiếu một END."""
        input = ["BEGIN", "BEGIN", "END"]
        expected = ["UnclosedBlock: 1"]
        self.assertTrue(TestUtils.check(input, expected, 126))

    def test_27(self):
        """Kiểm tra hành vi đúng khi hai khối lồng nhau đóng đầy đủ."""
        input = ["BEGIN", "BEGIN", "END", "END"]
        expected = []
        self.assertTrue(TestUtils.check(input, expected, 127))

    def test_28(self):
        """Kiểm tra UnclosedBlock khi BEGIN không được đóng."""
        input = ["BEGIN", "INSERT p number"]
        expected = ["UnclosedBlock: 1"]
        self.assertTrue(TestUtils.check(input, expected, 128))

    def test_29(self):
        """Kiểm tra UnclosedBlock khi khối trong đóng nhưng khối ngoài không."""
        input = ["BEGIN", "BEGIN", "INSERT q number", "END"]
        expected = ["UnclosedBlock: 1"]
        self.assertTrue(TestUtils.check(input, expected, 129))

    def test_30(self):
        """Kiểm tra UnclosedBlock khi khối lồng đóng nhưng thêm lệnh sau."""
        input = ["BEGIN", "BEGIN", "END", "INSERT r string"]
        expected = ["UnclosedBlock: 1"]
        self.assertTrue(TestUtils.check(input, expected, 130))

    def test_31(self):
        """Kiểm tra PRINT với một biến trong scope toàn cục."""
        input = ["INSERT z number", "PRINT"]
        expected = ["success", "z//0"]
        self.assertTrue(TestUtils.check(input, expected, 131))

    def test_32(self):
        """Kiểm tra RPRINT với một biến trong scope toàn cục."""
        input = ["INSERT w number", "RPRINT"]
        expected = ["success", "w//0"]
        self.assertTrue(TestUtils.check(input, expected, 132))

    def test_33(self):
        """Kiểm tra PRINT với hai biến trong cùng scope toàn cục."""
        input = ["INSERT k number", "INSERT m number", "PRINT"]
        expected = ["success", "success", "k//0 m//0"]
        self.assertTrue(TestUtils.check(input, expected, 133))

    def test_34(self):
        """Kiểm tra RPRINT với hai biến trong cùng scope, xuất ngược thứ tự."""
        input = ["INSERT n number", "INSERT p number", "RPRINT"]
        expected = ["success", "success", "p//0 n//0"]
        self.assertTrue(TestUtils.check(input, expected, 134))

    def test_35(self):
        """Kiểm tra PRINT với biến từ scope ngoài và trong khối."""
        input = ["INSERT q number", "BEGIN", "INSERT r string", "PRINT", "END"]
        expected = ["success", "success", "q//0 r//1"]
        self.assertTrue(TestUtils.check(input, expected, 135))

    def test_36(self):
        """Kiểm tra RPRINT với biến từ scope trong và ngoài, xuất ngược."""
        input = ["INSERT s number", "BEGIN", "INSERT t string", "RPRINT", "END"]
        expected = ["success", "success", "t//1 s//0"]
        self.assertTrue(TestUtils.check(input, expected, 136))

    def test_37(self):
        """Kiểm tra PRINT ưu tiên biến trong scope gần nhất."""
        input = ["INSERT u number", "BEGIN", "INSERT u string", "PRINT", "END"]
        expected = ["success", "success", "u//1"]
        self.assertTrue(TestUtils.check(input, expected, 137))

    def test_38(self):
        """Kiểm tra RPRINT ưu tiên biến trong scope gần nhất."""
        input = ["INSERT v number", "BEGIN", "INSERT v string", "RPRINT", "END"]
        expected = ["success", "success", "v//1"]
        self.assertTrue(TestUtils.check(input, expected, 138))

    def test_39(self):
        """Kiểm tra PRINT với biến từ scope ngoài và scope lồng sâu."""
        input = ["INSERT w number", "BEGIN", "BEGIN", "INSERT z string", "PRINT", "END", "END"]
        expected = ["success", "success", "w//0 z//2"]
        self.assertTrue(TestUtils.check(input, expected, 139))

    def test_40(self):
        """Kiểm tra RPRINT với biến từ scope lồng sâu và scope ngoài."""
        input = ["INSERT k number", "BEGIN", "BEGIN", "INSERT m string", "RPRINT", "END", "END"]
        expected = ["success", "success", "m//2 k//0"]
        self.assertTrue(TestUtils.check(input, expected, 140))

    def test_41(self):
        """Kiểm tra PRINT với biến từ scope ngoài và scope lồng một cấp."""
        input = ["INSERT n number", "BEGIN", "INSERT p number", "BEGIN", "PRINT", "END", "END"]
        expected = ["success", "success", "n//0 p//1"]
        self.assertTrue(TestUtils.check(input, expected, 141))

    def test_42(self):
        """Kiểm tra RPRINT với biến từ scope lồng một cấp và scope ngoài."""
        input = ["INSERT q number", "BEGIN", "INSERT r number", "BEGIN", "RPRINT", "END", "END"]
        expected = ["success", "success", "r//1 q//0"]
        self.assertTrue(TestUtils.check(input, expected, 142))

    def test_43(self):
        """Kiểm tra LOOKUP với biến trong scope lồng sâu."""
        input = ["INSERT s number", "BEGIN", "LOOKUP s", "INSERT s string", "BEGIN", "LOOKUP s", "END", "END"]
        expected = ["success", "0", "success", "1"]
        self.assertTrue(TestUtils.check(input, expected, 143))

    def test_44(self):
        """Kiểm tra LOOKUP biến từ scope ngoài trong khối lồng."""
        input = ["INSERT t number", "BEGIN", "BEGIN", "LOOKUP t", "END", "END"]
        expected = ["success", "0"]
        self.assertTrue(TestUtils.check(input, expected, 144))

    def test_45(self):
        """Kiểm tra Undeclared khi LOOKUP biến chưa khai báo trước INSERT."""
        input = ["LOOKUP u", "INSERT u number", "BEGIN", "LOOKUP u", "END"]
        expected = ["Undeclared: LOOKUP u"]
        self.assertTrue(TestUtils.check(input, expected, 145))

    def test_46(self):
        """Kiểm tra LOOKUP biến trong scope lồng một cấp."""
        input = ["BEGIN", "INSERT v number", "BEGIN", "LOOKUP v", "END", "END"]
        expected = ["success", "1"]
        self.assertTrue(TestUtils.check(input, expected, 146))

    def test_47(self):
        """Kiểm tra UnclosedBlock khi ba khối lồng không có END."""
        input = ["BEGIN", "BEGIN", "BEGIN"]
        expected = ["UnclosedBlock: 3"]
        self.assertTrue(TestUtils.check(input, expected, 148))

    def test_48(self):
        """Kiểm tra UnknownBlock khi có quá nhiều END sau khối hợp lệ."""
        input = ["INSERT s number", "BEGIN", "END", "END"]
        expected = ["UnknownBlock"]
        self.assertTrue(TestUtils.check(input, expected, 149))

    def test_49(self):
        """Kiểm tra hành vi đúng khi đóng khối và thêm lệnh sau."""
        input = ["BEGIN", "END", "INSERT w number"]
        expected = ["success"]
        self.assertTrue(TestUtils.check(input, expected, 150))

    def test_50(self):
        """Kiểm tra LOOKUP biến sau khi gán trong scope toàn cục."""
        input = ["INSERT z number", "INSERT k string", "ASSIGN z 10", "LOOKUP k"]
        expected = ["success", "success", "success", "0"]
        self.assertTrue(TestUtils.check(input, expected, 151))

    def test_51(self):
        """Kiểm tra LOOKUP biến sau khi gán chuỗi trong scope toàn cục."""
        input = ["INSERT m number", "INSERT n string", "ASSIGN n 'hi'", "LOOKUP m"]
        expected = ["success", "success", "success", "0"]
        self.assertTrue(TestUtils.check(input, expected, 152))

    def test_52(self):
        """Kiểm tra LOOKUP biến trong scope ngoài sau khi gán trong khối."""
        input = ["INSERT p number", "BEGIN", "INSERT p number", "ASSIGN p 1", "END", "LOOKUP p"]
        expected = ["success", "success", "success", "0"]
        self.assertTrue(TestUtils.check(input, expected, 153))

    def test_53(self):
        """Kiểm tra LOOKUP biến trong scope lồng sau khi gán chuỗi."""
        input = ["INSERT q number", "BEGIN", "INSERT q string", "ASSIGN q 'z'", "LOOKUP q", "END"]
        expected = ["success", "success", "success", "1"]
        self.assertTrue(TestUtils.check(input, expected, 154))

    def test_54(self):
        """Kiểm tra LOOKUP biến ngoài sau khi khai báo trong khối lồng."""
        input = ["INSERT r number", "BEGIN", "BEGIN", "INSERT r number", "END", "END", "LOOKUP r"]
        expected = ["success", "success", "0"]
        self.assertTrue(TestUtils.check(input, expected, 155))

    def test_55(self):
        """Kiểm tra PRINT sau khi gán chuỗi trong khối lồng sâu."""
        input = ["INSERT s number", "BEGIN", "BEGIN", "INSERT s string", "ASSIGN s 't'", "END", "END", "PRINT"]
        expected = ["success", "success", "success", "s//0"]
        self.assertTrue(TestUtils.check(input, expected, 156))

    def test_56(self):
        """Kiểm tra hành vi đúng khi có ba khối lồng, đóng đầy đủ."""
        input = ["BEGIN", "BEGIN", "BEGIN", "END", "END", "END"]
        expected = []
        self.assertTrue(TestUtils.check(input, expected, 157))

    def test_57(self):
        """Kiểm tra UnclosedBlock khi ba khối lồng chỉ đóng một khối."""
        input = ["BEGIN", "BEGIN", "BEGIN", "END"]
        expected = ["UnclosedBlock: 2"]
        self.assertTrue(TestUtils.check(input, expected, 158))

    def test_58(self):
        """Kiểm tra Invalid khi thiếu tham số cho INSERT."""
        input = ["INSERT"]
        expected = ["Invalid: INSERT"]
        self.assertTrue(TestUtils.check(input, expected, 159))

    def test_59(self):
        """Kiểm tra Invalid khi thiếu tham số cho ASSIGN."""
        input = ["ASSIGN m"]
        expected = ["Invalid: ASSIGN m"]
        self.assertTrue(TestUtils.check(input, expected, 160))

    def test_60(self):
        """Kiểm tra Invalid khi sử dụng lệnh không hợp lệ (FOO)."""
        input = ["FOO z 1"]
        expected = ["Invalid: FOO z 1"]
        self.assertTrue(TestUtils.check(input, expected, 161))

    def test_61(self):
        """Kiểm tra hành vi đúng khi gán biến cùng kiểu number."""
        input = ["INSERT w number", "INSERT z number", "ASSIGN w z"]
        expected = ["success", "success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 162))

    def test_62(self):
        """Kiểm tra TypeMismatch khi gán biến string vào biến number."""
        input = ["INSERT u number", "INSERT v string", "ASSIGN u v"]
        expected = ["TypeMismatch: ASSIGN u v"]
        self.assertTrue(TestUtils.check(input, expected, 163))

    def test_63(self):
        """Kiểm tra Undeclared khi gán biến r chưa khai báo."""
        input = ["INSERT k number", "ASSIGN r k"]
        expected = ["Undeclared: ASSIGN r k"]
        self.assertTrue(TestUtils.check(input, expected, 164))

    def test_64(self):
        """Kiểm tra TypeMismatch khi gán chuỗi vào biến number trong khối lồng."""
        input = ["INSERT s number", "BEGIN", "INSERT t string", "ASSIGN s 'hi'"]
        expected = ["TypeMismatch: ASSIGN s 'hi'"]
        self.assertTrue(TestUtils.check(input, expected, 165))

    def test_65(self):
        """Kiểm tra PRINT khi không có biến nào trong scope."""
        input = ["PRINT"]
        expected = [""]
        self.assertTrue(TestUtils.check(input, expected, 166))

    def test_66(self):
        """Kiểm tra RPRINT khi không có biến nào trong scope."""
        input = ["RPRINT"]
        expected = [""]
        self.assertTrue(TestUtils.check(input, expected, 167))

    def test_67(self):
        """Kiểm tra Invalid khi LOOKUP dùng literal thay vì định danh."""
        input = ["LOOKUP 'xyz'"]
        expected = ["Invalid: LOOKUP 'xyz'"]
        self.assertTrue(TestUtils.check(input, expected, 170))

    def test_68(self):
        """Kiểm tra Invalid khi lệnh INSERT viết sai chữ hoa."""
        input = ["insert z number"]
        expected = ["Invalid: insert z number"]
        self.assertTrue(TestUtils.check(input, expected, 171))

    def test_69(self):
        """Kiểm tra Invalid khi lệnh ASSIGN viết sai chữ hoa."""
        input = ["Assign m 1"]
        expected = ["Invalid: Assign m 1"]
        self.assertTrue(TestUtils.check(input, expected, 172))

    def test_70(self):
        """Kiểm tra Invalid khi INSERT có tham số thừa."""
        input = ["INSERT k number extra"]
        expected = ["Invalid: INSERT k number extra"]
        self.assertTrue(TestUtils.check(input, expected, 173))

    def test_71(self):
        """Kiểm tra Invalid khi ASSIGN có tham số thừa."""
        input = ["ASSIGN n 1 extra"]
        expected = ["Invalid: ASSIGN n 1 extra"]
        self.assertTrue(TestUtils.check(input, expected, 174))

    def test_72(self):
        """Kiểm tra Invalid khi INSERT dùng kiểu không hợp lệ."""
        input = ["INSERT p invalidtype"]
        expected = ["Invalid: INSERT p invalidtype"]
        self.assertTrue(TestUtils.check(input, expected, 175))

    def test_73(self):
        """Kiểm tra Invalid khi INSERT dùng định danh bắt đầu bằng số."""
        input = ["INSERT 1xyz number"]
        expected = ["Invalid: INSERT 1xyz number"]
        self.assertTrue(TestUtils.check(input, expected, 176))

    def test_74(self):
        """Kiểm tra Invalid khi INSERT dùng định danh có ký tự đặc biệt."""
        input = ["INSERT k@m string"]
        expected = ["Invalid: INSERT k@m string"]
        self.assertTrue(TestUtils.check(input, expected, 177))

    def test_75(self):
        """Kiểm tra Invalid khi LOOKUP có khoảng trắng thừa trước định danh."""
        input = ["LOOKUP  n"]
        expected = ["Invalid: LOOKUP  n"]
        self.assertTrue(TestUtils.check(input, expected, 178))

    def test_76(self):
        """Kiểm tra Invalid khi LOOKUP có nhiều khoảng trắng trước định danh."""
        input = ["LOOKUP   p"]
        expected = ["Invalid: LOOKUP   p"]
        self.assertTrue(TestUtils.check(input, expected, 179))

    def test_77(self):
        """Kiểm tra Undeclared khi gán biến p chưa khai báo với định danh."""
        input = ["ASSIGN p def"]
        expected = ["Undeclared: ASSIGN p def"]
        self.assertTrue(TestUtils.check(input, expected, 180))

    def test_78(self):
        """Kiểm tra Undeclared khi gán biến q chưa khai báo với chuỗi không hợp lệ."""
        input = ["ASSIGN q 'xy@'"]
        expected = ["Undeclared: ASSIGN q 'xy@'"]
        self.assertTrue(TestUtils.check(input, expected, 181))

    def test_79(self):
        """Kiểm tra Undeclared khi gán biến r chưa khai báo với số thực."""
        input = ["ASSIGN r 12.5"]
        expected = ["Undeclared: ASSIGN r 12.5"]
        self.assertTrue(TestUtils.check(input, expected, 182))

    def test_80(self):
        """Kiểm tra Undeclared khi gán biến s chưa khai báo với biến t."""
        input = ["ASSIGN s t"]
        expected = ["Undeclared: ASSIGN s t"]
        self.assertTrue(TestUtils.check(input, expected, 183))

    def test_81(self):
        """Kiểm tra UnclosedBlock khi bốn khối lồng thiếu END."""
        input = ["BEGIN", "BEGIN", "BEGIN", "BEGIN", "INSERT u number"]
        expected = ["UnclosedBlock: 4"]
        self.assertTrue(TestUtils.check(input, expected, 184))

    def test_82(self):
        """Kiểm tra Invalid khi PRINT có tham số thừa."""
        input = ["PRINT extra"]
        expected = ["Invalid: PRINT extra"]
        self.assertTrue(TestUtils.check(input, expected, 185))

    def test_83(self):
        """Kiểm tra Invalid khi RPRINT có tham số thừa."""
        input = ["RPRINT q"]
        expected = ["Invalid: RPRINT q"]
        self.assertTrue(TestUtils.check(input, expected, 186))

    def test_84(self):
        """Kiểm tra Invalid khi END có khoảng trắng trước."""
        input = [" END"]
        expected = ["Invalid: Invalid command"]
        self.assertTrue(TestUtils.check(input, expected, 187))

    def test_85(self):
        """Kiểm tra Invalid khi END có khoảng trắng sau."""
        input = ["END "]
        expected = ["Invalid: END "]
        self.assertTrue(TestUtils.check(input, expected, 188))

    def test_86(self):
        """Kiểm tra Redeclared khi khai báo lại z trong cùng scope trong khối."""
        input = ["BEGIN", "INSERT z number", "INSERT z number"]
        expected = ["Redeclared: INSERT z number"]
        self.assertTrue(TestUtils.check(input, expected, 190))

    def test_87(self):
        """Kiểm tra TypeMismatch khi gán chuỗi vào biến number sau khối lồng."""
        input = ["BEGIN", "INSERT u number", "BEGIN", "INSERT u string", "END", "ASSIGN u 'xyz'"]
        expected = ["TypeMismatch: ASSIGN u 'xyz'"]
        self.assertTrue(TestUtils.check(input, expected, 191))

    def test_88(self):
        """Kiểm tra Undeclared khi gán biến v chưa khai báo trong khối lồng."""
        input = ["BEGIN", "BEGIN", "ASSIGN v 1"]
        expected = ["Undeclared: ASSIGN v 1"]
        self.assertTrue(TestUtils.check(input, expected, 192))

    def test_89(self):
        """Kiểm tra Invalid khi PRINT có tham số thừa (lặp lại test_82)."""
        input = ["PRINT extra"]
        expected = ["Invalid: PRINT extra"]
        self.assertTrue(TestUtils.check(input, expected, 193))

    def test_90(self):
        """Kiểm tra Invalid khi RPRINT có tham số thừa (lặp lại test_83)."""
        input = ["RPRINT extra"]
        expected = ["Invalid: RPRINT extra"]
        self.assertTrue(TestUtils.check(input, expected, 194))

    def test_91(self):
        """Kiểm tra Invalid khi INSERT dùng định danh bắt đầu bằng dấu gạch dưới."""
        input = ["INSERT _xyz number"]
        expected = ["Invalid: INSERT _xyz number"]
        self.assertTrue(TestUtils.check(input, expected, 195))

    def test_92(self):
        """Kiểm tra hành vi đúng khi khai báo biến hợp lệ với dấu gạch dưới."""
        input = ["INSERT xyz_123_ number"]
        expected = ["success"]
        self.assertTrue(TestUtils.check(input, expected, 196))

    def test_93(self):
        """Kiểm tra Undeclared khi gán biến m chưa khai báo với chuỗi."""
        input = ["ASSIGN m 'xyz'"]
        expected = ["Undeclared: ASSIGN m 'xyz'"]
        self.assertTrue(TestUtils.check(input, expected, 197))

    def test_94(self):
        """Kiểm tra Undeclared khi gán biến n chưa khai báo với giá trị không hợp lệ."""
        input = ["ASSIGN n 123a"]
        expected = ["Undeclared: ASSIGN n 123a"]
        self.assertTrue(TestUtils.check(input, expected, 198))

    def test_95(self):
        """Kiểm tra Invalid khi ASSIGN chuỗi có khoảng trắng."""
        input = ["ASSIGN m 'x y z'"]
        expected = ["Invalid: ASSIGN m 'x y z'"]
        self.assertTrue(TestUtils.check(input, expected, 199))

    def test_96(self):
        """Kiểm tra UnclosedBlock khi có BEGIN và LOOKUP mà không có END."""
        input = ["BEGIN", "INSERT u number", "LOOKUP u"]
        expected = ["UnclosedBlock: 1"]
        self.assertTrue(TestUtils.check(input, expected, 200))

    def test_97(self):
        """Kiểm tra Undeclared khi gán định danh w chưa khai báo."""
        input = ["INSERT k number", "ASSIGN k w"]
        expected = ["Undeclared: ASSIGN k w"]
        self.assertTrue(TestUtils.check(input, expected, 201))

    def test_98(self):
        """Kiểm tra UnknownBlock khi có nhiều END hơn BEGIN."""
        input = ["BEGIN", "BEGIN", "BEGIN", "END", "END", "END", "END"]
        expected = ["UnknownBlock"]
        self.assertTrue(TestUtils.check(input, expected, 202))

    def test_99(self):
        """Kiểm tra UnclosedBlock khi ba khối BEGIN đóng hai, thêm lệnh."""
        input = ["BEGIN", "BEGIN", "BEGIN", "INSERT t number", "END", "END"]
        expected = ["UnclosedBlock: 1"]
        self.assertTrue(TestUtils.check(input, expected, 203))

    def test_100(self):
        """Kiểm tra LOOKUP, PRINT, và RPRINT trong scope toàn cục."""
        input = ["INSERT t number", "PRINT", "RPRINT"]
        expected = ["success", "t//0", "t//0"]
        self.assertTrue(TestUtils.check(input, expected, 204))

    def test_101(self):
        """Kiểm tra PRINT khi khối lồng chưa đóng."""
        input = ["INSERT s number", "BEGIN", "INSERT t number", "PRINT"]
        expected = ["UnclosedBlock: 1"]
        self.assertTrue(TestUtils.check(input, expected, 205))

    def test_102(self):
        """Kiểm tra RPRINT khi khối lồng chưa đóng."""
        input = ["INSERT u number", "BEGIN", "INSERT v number", "RPRINT"]
        expected = ["UnclosedBlock: 1"]
        self.assertTrue(TestUtils.check(input, expected, 206))

    def test_103(self):
        """Kiểm tra Invalid khi LOOKUP dùng chuỗi literal."""
        input = ["LOOKUP 'z'"]
        expected = ["Invalid: LOOKUP 'z'"]
        self.assertTrue(TestUtils.check(input, expected, 208))

    def test_104(self):
        """Kiểm tra UnclosedBlock khi ba khối lồng đóng hai khối."""
        input = ["BEGIN", "BEGIN", "BEGIN", "END", "END"]
        expected = ["UnclosedBlock: 1"]
        self.assertTrue(TestUtils.check(input, expected, 209))

    def test_105(self):
        """Kiểm tra PRINT với biến từ scope ngoài và scope lồng hai cấp."""
        input = ["INSERT w number", "BEGIN", "BEGIN", "INSERT z number", "PRINT", "END", "END"]
        expected = ["success", "success", "w//0 z//2"]
        self.assertTrue(TestUtils.check(input, expected, 210))

    def test_106(self):
        """Kiểm tra TypeMismatch khi gán chuỗi vào biến number."""
        input = ["INSERT z number", "ASSIGN z 'xyz'"]
        expected = ["TypeMismatch: ASSIGN z 'xyz'"]
        self.assertTrue(TestUtils.check(input, expected, 211))

    def test_107(self):
        """Kiểm tra TypeMismatch khi gán số vào biến string."""
        input = ["INSERT w string", "ASSIGN w 5"]
        expected = ["TypeMismatch: ASSIGN w 5"]
        self.assertTrue(TestUtils.check(input, expected, 212))

    def test_108(self):
        """Kiểm tra Undeclared khi gán biến m chưa khai báo với số và chuỗi."""
        input = ["ASSIGN m 5", "ASSIGN m 'xyz'"]
        expected = ["Undeclared: ASSIGN m 5"]
        self.assertTrue(TestUtils.check(input, expected, 213))

    def test_109(self):
        """Kiểm tra hành vi đúng khi gán chuỗi vào biến string và LOOKUP."""
        input = ["INSERT v string", "ASSIGN v 'xyz'", "LOOKUP v"]
        expected = ["success", "success", "0"]
        self.assertTrue(TestUtils.check(input, expected, 214))

    def test_110(self):
        """Kiểm tra hành vi đúng khi gán số vào biến number."""
        input = ["INSERT w number", "ASSIGN w 123"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 215))

    def test_111(self):
        """Kiểm tra hành vi đúng khi gán chuỗi vào biến string."""
        input = ["INSERT z string", "ASSIGN z 'xyz'"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 216))

    def test_112(self):
        """Kiểm tra Undeclared khi gán định danh ghi chưa khai báo."""
        input = ["INSERT k number", "ASSIGN k ghi"]
        expected = ["Undeclared: ASSIGN k ghi"]
        self.assertTrue(TestUtils.check(input, expected, 217))

    def test_113(self):
        """Kiểm tra PRINT khi scope trung gian kết thúc và mở scope mới."""
        input = [
            "INSERT k number",
            "BEGIN",
            "INSERT m string",
            "END",
            "BEGIN",
            "INSERT n number",
            "PRINT",
            "END"
        ]
        expected = ["success", "success", "success", "k//0 n//1"]
        self.assertTrue(TestUtils.check(input, expected, 218))

    def test_114(self):
        """Kiểm tra PRINT và RPRINT khi không có biến nào trong scope."""
        input = ["PRINT", "RPRINT"]
        expected = ["", ""]
        self.assertTrue(TestUtils.check(input, expected, 219))

    def test_115(self):
        """Kiểm tra UnclosedBlock khi hai khối BEGIN lồng nhau không được đóng."""
        input = ["INSERT x number", "INSERT y string", "BEGIN", "INSERT x number", "BEGIN", "INSERT y string"]
        expected = ["UnclosedBlock: 2"]
        self.assertTrue(TestUtils.check(input, expected, 220))
    
    def test_116(self):
        """Kiểm tra Invalid khi lệnh rỗng."""
        input = [""]
        expected = ["Invalid: Invalid command"]
        self.assertTrue(TestUtils.check(input, expected, 221))

    def test_117(self):
        """Kiểm tra Invalid khi lệnh dư token."""
        input = ["END y 1"]
        expected = ["Invalid: END y 1"]
        self.assertTrue(TestUtils.check(input, expected, 222))

    def test_118(self):
        """Kiểm tra Undeclared khi gán biến chưa khai báo."""
        input = ["INSERT x number", "ASSIGN x y"]
        expected = ["Undeclared: ASSIGN x y"]
        self.assertTrue(TestUtils.check(input, expected, 223))

    def test_119(self):
        """Kiểm tra UnclosedBlock khi hai khối BEGIN không có END."""
        input = ["BEGIN", "BEGIN"]
        expected = ["UnclosedBlock: 2"]
        self.assertTrue(TestUtils.check(input, expected, 224))

    def test_120(self):
        """Kiểm tra Invalid khi có khoảng trắng ở đầu câu lệnh."""
        input = ["    INSERT"]
        expected = ["Invalid: Invalid command"]
        self.assertTrue(TestUtils.check(input, expected, 225))

    def test_121(self):
        """Kiểm tra Invalid khi có khoảng trắng ở đầu câu lệnh với tham số."""
        input = ["    INSERT x number"]
        expected = ["Invalid: Invalid command"]
        self.assertTrue(TestUtils.check(input, expected, 226))
    
    def test_122(self):
        """Kiểm tra Invalid khi lệnh rỗng."""
        input = []
        expected = []
        self.assertTrue(TestUtils.check(input, expected, 227))

    def test_123(self):
        """Kiểm tra Invalid khi lệnh chứa ký tự tab giữa các token."""
        input = ["INSERT\tm\tnumber"]
        expected = ["Invalid: Invalid command"]
        self.assertTrue(TestUtils.check(input, expected, 228))

    def test_124(self):
        """Kiểm tra Invalid khi lệnh bắt đầu bằng ký tự tab."""
        input = ["\tINSERT m number"]
        expected = ["Invalid: Invalid command"]
        self.assertTrue(TestUtils.check(input, expected, 229))



    



    

    




    

        

    

    

    