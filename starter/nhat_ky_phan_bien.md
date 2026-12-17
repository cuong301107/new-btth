# Nhật ký phản biện

## remove_all

- Giữ và sửa
- Kiểm tra phần tử ở đầu, ở cuối, hai phần tử liền nhau và trường hợp mọi node đều khớp
- Cập nhật lại `tail` và `size` sau khi xóa

## count_with_prefix

- Giữ
- Duyệt từng node và kiểm tra mã bắt đầu bằng tiền tố
- Đã kiểm tra bảng rỗng

## oldest

- Giữ
- Bảng rỗng trả `None`; bảng không rỗng trả giá trị của `tail`

## Test vi phạm tìm ra

Đã thêm các test tên bắt đầu `test_em_` để kiểm tra xóa hai node liền nhau, xóa tất cả node và cập nhật tail sau xóa ở đầu
