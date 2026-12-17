Đề bài / Yêu cầu
Môn IT-301 · Session 08 · Thời gian: 60–90 phút · Tầng: Bắt buộc · Mức AI: Phần A, B là AI-0 (không dùng AI); Phần C là AI-2 (phản biện mã AI, ghi nhật ký)

Starter: tải IT301_S08_thuc_hanh_ve_nha_starter.zip ở link bài mẫu, giải nén và làm trong thư mục starter/.

1. Mục tiêu bài tập
   Vận dụng tổng hợp Session 01–08: danh sách liên kết đơn có head, tail, size (Session 05, 07, 08), test pytest cho trường hợp biên (Session 04, 08), Big-O thời gian (Session 01).
   Viết bốn thao tác trên bảng tin, mỗi thao tác giữ đúng head, tail, size sau khi chạy.
   Đọc một module do AI viết mà test của AI đều xanh, tìm trường hợp biên làm nó sai, viết test chứng minh, sửa và ghi nhật ký giữ – sửa – loại bỏ.
2. Mô tả bối cảnh và yêu cầu bài toán (Input / Output)
   Bối cảnh. Mỗi khóa học trên Rikkei Learn có một bảng tin. Thông báo mới đăng hiện trên cùng; giảng viên có thể ghim một thông báo cũ lên đầu (ví dụ lịch kiểm tra); cuối tuần hệ thống lưu trữ các thông báo cũ, chỉ giữ lại vài thông báo đầu bảng. Trang chủ khóa học hiện số thông báo đang có, nên số này phải đọc được ngay.

Dữ liệu. Tệp starter/bang_tin.py cho sẵn Node(value, next=None) và lớp NoticeBoard có head (thông báo mới nhất), tail (thông báo cũ nhất), size (số thông báo), cùng phương thức to_text() trả chuỗi dạng "TB102 -> TB101 -> None". Mã thông báo dạng TB + 3 chữ số; thông báo kiểm tra dạng KT + số.

Phần A (AI-0, khoảng 40 phút): bốn thao tác của bảng tin
Hàm Đầu vào Đầu ra
post(board, notice_id) bảng tin, mã thông báo Không trả gì; notice_id đứng đầu bảng tin. Thời gian O(1)
latest(board, k) bảng tin, số nguyên k ≥ 0 list mã của tối đa k thông báo đầu bảng, theo thứ tự. Không làm đổi bảng tin
pin(board, notice_id) bảng tin, mã thông báo True nếu có và đã chuyển thông báo notice_id đầu tiên lên đầu bảng (đã ở đầu thì giữ nguyên, vẫn True); False nếu không có. Chuyển chính node đó, không tạo node mới
archive_old(board, keep) bảng tin, số nguyên keep ≥ 0 list mã của các thông báo bị cắt, theo thứ tự trên bảng; bảng chỉ còn keep thông báo đầu. keep lớn hơn hoặc bằng số thông báo thì không cắt gì, trả []
Ví dụ đầu vào và đầu ra. Bảng tin ban đầu: đăng lần lượt TB101, TB102, TB103, TB104 bằng post, được TB104 -> TB103 -> TB102 -> TB101 -> None.

Lệnh (chạy nối tiếp) Kết quả trả về to_text() sau lệnh size tail
latest(board, 2) ["TB104", "TB103"] không đổi 4 TB101
pin(board, "TB102") True TB102 -> TB104 -> TB103 -> TB101 -> None 4 TB101
pin(board, "TB101") True TB101 -> TB102 -> TB104 -> TB103 -> None 4 TB103
pin(board, "TB999") False không đổi 4 TB103
archive_old(board, 1) ["TB102", "TB104", "TB103"] TB101 -> None 1 TB101
archive_old(board, 3) [] không đổi 1 TB101
archive_old(board, 0) ["TB101"] None 0 None
post(board, "TB105") TB105 -> None 1 TB105
Phần B (AI-0, khoảng 10 phút): Big-O
Điền bảng ANSWERS cuối tệp starter/bang_tin.py, n là số thông báo trên bảng tin: Big-O thời gian của post, của pin trong trường hợp xấu nhất, của archive_old trong trường hợp xấu nhất, và của việc đăng một thông báo vào đầu bảng tin nếu bảng tin là một list Python, dùng insert(0, notice_id).

Phần C (AI-2, khoảng 30 phút): phản biện ba hàm do AI viết
Tệp starter/ai_bang_tin.py có ba hàm một bạn nhờ trợ lý AI viết: remove_all(board, notice_id) (xóa mọi thông báo có mã đó, trả số đã xóa), count_with_prefix(board, prefix) (đếm thông báo có mã bắt đầu bằng prefix), oldest(board) (trả mã thông báo cũ nhất, bảng rỗng thì trả None). AI nhắn: chạy test_ai_bang_tin.py đều xanh. Lệnh python -m pytest -q test_ai_bang_tin.py ra 4 passed thật.

Với từng hàm, nghĩ các trường hợp biên: bảng rỗng, phần tử khớp ở đầu, ở cuối, hai phần tử khớp liền nhau, mọi phần tử đều khớp.
Với mỗi trường hợp em cho là AI làm sai, viết một test tên bắt đầu bằng test*em* vào cuối starter/test_ai_bang_tin.py, chạy để thấy nó đỏ với bản của AI. Kiểm tra cả tail và size sau khi xóa, không chỉ to_text().
Quyết định giữ, sửa hay loại bỏ từng hàm; sửa trực tiếp trong ai_bang_tin.py; chạy lại đến khi mọi test xanh.
Ghi starter/nhat_ky_phan_bien.md. Được dùng AI ở phần này; nếu dùng, ghi câu lệnh đã gửi và chỗ em không đồng ý vào cuối nhật ký. 3. Quy định kỹ thuật
Python 3.10 trở lên, pytest như Session 04; chạy trong thư mục starter/.
Không sửa lớp Node, NoticeBoard và tên, tham số của các hàm. Không dùng list Python để lưu bảng tin (list chỉ dùng cho giá trị trả về của latest, archive_old), không dùng collections.
post không được duyệt bảng tin. Sau mọi hàm, size bằng số node thật và tail là node cuối cùng (None khi rỗng).
Big-O ghi dạng chuỗi "O(1)", "O(n)", "O(n²)" (hoặc "O(n^2)").
Kiểm tra Phần A, B bằng python -m pytest -q test_bang_tin.py; khi chưa làm gì, kết quả là 8 failed. Test có sẵn chưa thử hết các trường hợp biên; giảng viên chấm thêm bằng bộ kiểm tra riêng cho cả Phần A và bản ai_bang_tin.py em đã sửa. 5. Nộp bài
Nén thư mục starter/ (gồm bang_tin.py, ai_bang_tin.py, test_ai_bang_tin.py đã thêm test, nhat_ky_phan_bien.md) và nộp trên LMS trước buổi Session 09.
