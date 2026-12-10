# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ               | Thông báo trong các bẫy                                                                                                  |
| --------- | ------------------- | -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| 1         | float               | Đã lưu tiền gửi và lãi suất thành công | Tiền gửi phải là số nguyên từ 1.000.000 đến 10.000.000.000; lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân |
| 2         | int                 | In số dư sau n tháng                   | Chưa nhập tiền gửi và lãi suất (chức năng 1); số tháng phải từ 1 đến 600                                                 |
| 3         | int                 | In số tháng cần để đạt mục tiêu        | Số dư không tăng, không bao giờ đạt mục tiêu; Cần hơn 600 tháng để đạt mục tiêu                                          |
| 4         | int                 | Hiển thị số dư cuối mỗi năm            | Chưa nhập tiền gửi và lãi suất (chức năng 1); số năm phải từ 1 đến 50                                                    |
| menu      | int                 | Hiển thị menu chức năng                | Lựa chọn không hợp lệ. Vui lòng chọn lại 1-5                                                                             |

## 2. Luồng chương trình

Chức năng 1: Nhập tiền gửi và lãi suất

1. Nhập số tiền gửi
2. Kiểm tra số tiền bằng hàm parse_money
3. Nhập lãi suất
4. Kiểm tra lãi suất bằng hàm parse_rate
5. Nếu hợp lệ: lưu thông tin và hiển thị thông báo đã lưu
6. Nếu không hợp lệ: hiển thị lỗi

Chức năng 2: Số dư sau n tháng

1. Kiểm tra đã nhập tiền gửi và lãi suất chưa
2. Nếu chưa nhập: hiển thị thông báo yêu cầu thực hiện chức năng 1
3. Nếu đã nhập: nhập số tháng từ 1 đến 600
4. Gọi hàm balance_after để tính số dư
5. Hiển thị số dư sau số tháng đã nhập

Chức năng 3: Số tháng để đạt mục tiêu

1. Kiểm tra đã nhập tiền gửi và lãi suất chưa
2. Nếu chưa nhập: hiển thị thông báo yêu cầu thực hiện chức năng 1
3. Nhập số tiền mục tiêu
4. Gọi hàm months_to_reach để tính số tháng cần thiết
5. Nếu tiền gửi ban đầu đã đạt mục tiêu thì kết quả là 0 tháng
6. Nếu lãi một tháng bằng 0: hiển thị Số dư không tăng, không bao giờ đạt mục tiêu
7. Nếu cần hơn 600 tháng: hiển thị Cần hơn 600 tháng để đạt mục tiêu
8. Nếu hợp lệ: in số tháng cần để đạt mục tiêu

Chức năng 4: Bảng số dư cuối mỗi năm

1. Kiểm tra đã nhập tiền gửi và lãi suất chưa
2. Nếu chưa nhập: hiển thị thông báo yêu cầu thực hiện chức năng 1
3. Nếu đã nhập: nhập số năm từ 1 đến 50
4. Gọi hàm yearly_table để tính số dư cuối mỗi năm
5. Hiển thị số dư của từng năm theo thứ tự

Chức năng 5: Thoát

1. Kết thúc chương trình

MENU:

1. Hiển thị menu gồm 5 chức năng
2. Nhập lựa chọn từ 1 đến 5
3. Nếu lựa chọn hợp lệ: sử dụng match case để thực hiện chức năng tương ứng
4. Nếu lựa chọn không hợp lệ: hiển thị thông báo lỗi và quay lại menu

## 3. Ba hàm đệ quy

| Hàm             | Trường hợp cơ sở                                                 | Bước đệ quy                                                                           | Vì sao dừng                                                                                       |
| --------------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| balance_after   | Nếu số tháng bằng 0 thì trả về số dư hiện tại                    | Tính lãi một tháng, cộng vào số dư rồi gọi lại hàm với số tháng giảm đi 1             | Mỗi lần gọi số tháng giảm 1. Khi số tháng bằng 0 thì hàm dừng                                     |
| months_to_reach | Nếu số dư lớn hơn hoặc bằng mục tiêu thì trả về số tháng đã tính | Tính lãi tháng tiếp theo, cộng vào số dư rồi gọi lại hàm với số tháng tăng 1          | Khi đạt mục tiêu thì dừng. Nếu lãi bằng 0 thì báo lỗi ngay. Nếu quá 600 tháng thì báo lỗi và dừng |
| yearly_table    | Nếu số năm bằng 0 thì trả về danh sách rỗng                      | Tính số dư sau 12 tháng bằng balance_after, sau đó tiếp tục gọi hàm với số năm giảm 1 | Mỗi lần gọi số năm giảm 1. Khi số năm bằng 0 thì hàm dừng                                         |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

Nếu mục tiêu cần hơn 600 tháng mới đạt được thì chương trình có thể gặp lỗi giới hạn độ sâu đệ quy (RecursionError)

Hàm months_to_reach được giới hạn tối đa 600 tháng

- Nếu đã đạt mục tiêu thì trả về số tháng
- Nếu lãi một tháng bằng 0 thì báo Số dư không tăng, không bao giờ đạt mục tiêu
- Nếu sau 600 tháng vẫn chưa đạt mục tiêu thì báo Cần hơn 600 tháng để đạt mục tiêu
