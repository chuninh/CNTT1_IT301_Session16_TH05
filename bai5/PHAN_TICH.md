
# Phân tích và thiết kế: Điện Máy Xanh Price Sort CLI

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem sản phẩm | Chọn thuật toán 1–3 | Danh sách tăng dần theo giá và số phép so sánh | Chọn sai thuật toán |
| Thêm sản phẩm | Mã, tên, giá | Đã thêm mã sản phẩm | Mã sai, mã trùng, tên trống, giá sai |
| Đo thời gian | Các kích thước 500, 1000, 2000 | Bảng thời gian ba thuật toán | Không có dữ liệu nhập |
| Thoát | Chọn 4 | Tạm biệt | Nhập sai lựa chọn |

Dữ liệu mỗi sản phẩm gồm mã, tên và giá.
Mã có dạng DMX cùng 3 chữ số, không phân biệt hoa thường.
Giá là số nguyên từ 10 đến 100000 nghìn đồng.

Khi sắp xếp, sản phẩm có giá thấp hơn đứng trước.
Nếu hai sản phẩm bằng giá thì mã nhỏ hơn đứng trước.

Các lỗi dữ liệu đều được kiểm tra trước khi thêm sản phẩm.
Vì vậy, dữ liệu sai không làm thay đổi danh sách.

## 2. Luồng chương trình

Chương trình bắt đầu bằng danh sách sản phẩm mẫu.

Menu chính có 4 chức năng:

- Chọn 1: Xem sản phẩm theo giá.
  - Chọn 1: Selection Sort.
  - Chọn 2: Bubble Sort.
  - Chọn 3: Insertion Sort.
  - In danh sách đã xếp và số phép so sánh.
- Chọn 2: Nhập mã, tên và giá sản phẩm.
  - Kiểm tra mã hợp lệ và không trùng.
  - Kiểm tra tên không được trống.
  - Kiểm tra giá là số nguyên trong khoảng cho phép.
  - Nếu hợp lệ thì thêm sản phẩm.
- Chọn 3: Đo thời gian ba thuật toán.
  - Tạo dữ liệu ngẫu nhiên với n = 500, 1000, 2000.
  - Dùng timeit để đo từng thuật toán.
  - In kết quả theo đơn vị mili giây.
- Chọn 4: Thoát chương trình.

Nếu nhập sai lựa chọn hoặc dữ liệu, chương trình in thông báo lỗi và tiếp tục chạy.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Dữ liệu ban đầu theo thứ tự giá:

| Mã | Giá |
|---|---:|
| DMX104 | 1290 |
| DMX101 | 690 |
| DMX107 | 890 |
| DMX102 | 690 |
| DMX110 | 2190 |

Thứ tự đúng là:

DMX101, DMX102, DMX107, DMX104, DMX110.

### 3.1. Selection Sort

- Lượt 1: Tìm sản phẩm nhỏ nhất trong 5 sản phẩm: 4 phép so sánh.
- Lượt 2: Tìm sản phẩm nhỏ nhất trong 4 sản phẩm còn lại: 3 phép.
- Lượt 3: So sánh 3 sản phẩm: 2 phép.
- Lượt 4: So sánh 2 sản phẩm: 1 phép.

Tổng số phép so sánh: 4 + 3 + 2 + 1 = 10.

### 3.2. Bubble Sort

- Lượt 1: So sánh 4 cặp, có đổi chỗ.
- Lượt 2: So sánh 3 cặp, có đổi chỗ.
- Lượt 3: So sánh 2 cặp, không đổi chỗ.

Tổng số phép so sánh: 4 + 3 + 2 = 9.

Do lượt cuối không có đổi chỗ nên thuật toán dừng sớm.

### 3.3. Insertion Sort

- Đưa DMX101 vào đúng vị trí: 1 phép so sánh.
- Chèn DMX107: 2 phép so sánh.
- Chèn DMX102: 3 phép so sánh.
- Chèn DMX110: 1 phép so sánh.

Tổng số phép so sánh: 1 + 2 + 3 + 1 = 7.

### 3.4. Kết quả

| Thuật toán | Số phép so sánh |
|---|---:|
| Selection Sort | 10 |
| Bubble Sort | 9 |
| Insertion Sort | 7 |

Cả ba thuật toán đều cho cùng kết quả sắp xếp.

## 4. Bảng số đo trên máy

Dữ liệu được tạo trước khi đo bằng timeit.
Mỗi thuật toán nhận cùng một dữ liệu đầu vào và tự tạo bản sao khi sắp xếp.

Chạy chương trình, chọn chức năng 3 để lấy số đo thực tế.

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---:|---:|---:|
| 500 | Ghi kết quả | Ghi kết quả | Ghi kết quả |
| 1000 | Ghi kết quả | Ghi kết quả | Ghi kết quả |
| 2000 | Ghi kết quả | Ghi kết quả | Ghi kết quả |

Phiên bản Python: Ghi phiên bản đang sử dụng bằng lệnh `python --version`.

Khi n tăng gấp đôi, thời gian chạy thường tăng khoảng 4 lần với dữ liệu ngẫu nhiên vì cả ba thuật toán có độ phức tạp trung bình O(n²). Kết quả thực tế có thể chênh lệch do máy tính và môi trường chạy.

## 5. Nhận xét

Selection Sort luôn thực hiện n(n-1)/2 phép so sánh, không phụ thuộc thứ tự ban đầu.

Bubble Sort có cờ dừng sớm nên nhanh hơn khi danh sách gần hoặc đã được sắp xếp.

Insertion Sort phù hợp với danh sách nhỏ hoặc gần có thứ tự. Với dữ liệu ngẫu nhiên, số phép so sánh trung bình vẫn tăng theo O(n²).

Số phép so sánh là thước đo tốt để so sánh thuật toán vì nó không phụ thuộc cấu hình máy tính. Thời gian chạy phụ thuộc CPU, hệ điều hành và môi trường Python nên có thể thay đổi giữa các máy.

Chương trình tạo bản sao danh sách trước khi sắp xếp nên không làm thay đổi dữ liệu gốc.
