# Báo cáo cuối cùng — Bản dịch tiếng Việt System Design Primer

Ngày: 2026-12-08. Branch: `docs/vietnamese-translation`. Commit gốc: `ae9bbd7`.

Đây là bản dịch tiếng Việt dựa trên dự án [System Design Primer](https://github.com/donnemartin/system-design-primer) của Donne Martin, phân phối theo giấy phép CC BY 4.0. Bản dịch không phải tài liệu chính thức do tác giả gốc phát hành.

## 1. Số liệu tổng hợp

| Chỉ số | Giá trị |
|---|---|
| Tổng số file đã kiểm tra | 139 (toàn bộ file Git theo dõi) |
| Tổng số file đã dịch | 41 (README, 8 lời giải, 6 notebook, 12 file `.py`, `CONTRIBUTING.md`, `TRANSLATIONS.md`, mẫu PR, 3 README tiếng Nhật/Trung, 8 lời giải tiếng Trung) |
| File mới tạo (`docs/vi/`) | 4 |
| Tổng số file không cần dịch | 98 |
| Tổng số file chưa dịch trong phạm vi | 0 |
| Tiêu đề đã đối chiếu 1:1 với bản gốc | 375 (README 172 + 8 lời giải 203) |
| Khối code Markdown đã đối chiếu | 56: 44 giống hệt; 10 chỉ khác ở comment/docstring đã dịch (đảo ngược phép dịch cho lại đúng bản gốc); 2 bảng số liệu (độ trễ, lũy thừa của 2) chỉ dịch chữ, số giữ nguyên |
| Notebook đã đối chiếu | 6/6: metadata, output giống hệt; cell code chỉ khác ở comment/docstring |
| File `.py` đã đối chiếu | 26/26: chuỗi token (bỏ comment/docstring) giống hệt bản gốc; `py_compile` thành công |
| Tiêu đề tài liệu tham khảo / chú thích nguồn ảnh đã dịch | 207 (tiêu đề gốc giữ trong thuộc tính title) |
| Liên kết/ảnh cục bộ đã kiểm tra (gồm anchor) | 1782 (toàn bộ file Markdown), 0 lỗi |
| URL bên ngoài trong README và lời giải | 442, không URL nào bị mất (xem mục 4) |
| Ảnh | 39 tham chiếu ảnh trong README và 20 trong lời giải, giữ nguyên đường dẫn |

## 2. Các nhóm kiến thức đã hoàn thành

| Nhóm | Trạng thái |
|---|---|
| README và Hướng dẫn học tập | Hoàn thành |
| Cách tiếp cận câu hỏi phỏng vấn thiết kế hệ thống | Hoàn thành |
| Nền tảng: Hiệu năng/khả năng mở rộng, Độ trễ/thông lượng | Hoàn thành |
| Tính sẵn sàng và tính nhất quán (CAP, mô hình nhất quán, fail-over, replication, tính sẵn sàng qua các con số) | Hoàn thành |
| DNS, CDN (push/pull), Bộ cân bằng tải (tầng 4/7, mở rộng theo chiều ngang), Reverse proxy | Hoàn thành |
| Tầng ứng dụng, Microservices, Service discovery | Hoàn thành |
| Cơ sở dữ liệu: RDBMS, master-slave, master-master, federation, sharding, phi chuẩn hóa, tinh chỉnh SQL, NoSQL (key-value, document, wide column, graph), SQL hay NoSQL | Hoàn thành |
| Bộ nhớ đệm: client, CDN, web server, database, application, mức truy vấn, mức đối tượng, cache-aside, write-through, write-behind, refresh-ahead | Hoàn thành |
| Xử lý bất đồng bộ: message queue, task queue, back pressure | Hoàn thành |
| Giao tiếp: HTTP, TCP, UDP, RPC, REST, so sánh RPC/REST | Hoàn thành |
| Bảo mật | Hoàn thành |
| 8 lời giải thiết kế hệ thống | Hoàn thành |
| 6 bài thiết kế hướng đối tượng (phần giải thích trong notebook) | Hoàn thành; bài Circular Array không có nội dung trong bản gốc |
| Phụ lục: lũy thừa của 2, các con số về độ trễ, câu hỏi bổ sung, kiến trúc thực tế, kiến trúc công ty, blog kỹ thuật | Hoàn thành |
| Bảng thuật ngữ, hướng dẫn đóng góp, danh sách bản dịch, mẫu PR | Hoàn thành |
| Comment và docstring trong code (`.py`, notebook, khối code Markdown) | Hoàn thành |

## 3. Kiểm tra tự động đã chạy

| Kiểm tra | Kết quả |
|---|---|
| Thuật toán sinh anchor kiểu GitHub, kiểm chứng trên bản gốc tiếng Anh | 213 liên kết cục bộ, 0 lỗi |
| Căn chỉnh tiêu đề bản dịch với bản gốc (số lượng, thứ tự, cấp) | 9/9 file khớp |
| Liên kết nội bộ, đường dẫn tương đối, đường dẫn ảnh, anchor (gồm mục lục và liên kết lời giải → README) | 0 lỗi |
| Khối code so với bản gốc | 56/56 đạt (giống hệt, hoặc chỉ khác ở comment/docstring/chữ trong bảng số liệu) |
| Cell code và metadata của notebook | 6/6 đạt; JSON hợp lệ; độ lệch giữa cell `%%writefile` và file `.py` giữ nguyên như bản gốc |
| Token Python so với bản gốc | 26/26 file giống hệt (bỏ comment/docstring); biên dịch được |
| URL bên ngoài và ảnh so với bản gốc | Không mất URL/ảnh nào |
| Quét đoạn văn chưa dịch | 3 dòng bị gắn cờ, cả 3 là chủ ý (tiêu đề tiếng Việt không dấu "Kho key-value", câu giấy phép gốc tiếng Anh được giữ kèm bản dịch, danh sách tên công cụ) |
| Bảng Markdown | Giữ nguyên số cột |

## 4. Các lỗi phát hiện và đã sửa trong quá trình làm

| Lỗi | Cách phát hiện | Xử lý |
|---|---|---|
| Phần "Các điểm thảo luận bổ sung" của 4 lời giải (query_cache, scaling_aws, social_graph, web_crawler) đặt mục "Các mô hình mở rộng SQL" sai vị trí so với bản gốc | Kiểm tra căn chỉnh tiêu đề báo lệch cấp | Sắp xếp lại đúng thứ tự gốc, kiểm tra lại: khớp |
| Liên kết tới thảo luận bản dịch tiếng Việt (issue #127) bị thay khi trỏ "tiếng Việt" trong thanh ngôn ngữ về README này | Kiểm tra tập URL so với bản gốc | Bổ sung lại liên kết issue #127 trong khung "Về bản dịch tiếng Việt" |

## 5. Các thay đổi có chủ ý so với bản gốc

* `README.md` và 8 file `solutions/system_design/*/README.md` được dịch **tại chỗ** (thay nội dung tiếng Anh) để README chính trở thành điểm bắt đầu cho người đọc tiếng Việt. Bản gốc tiếng Anh vẫn có trong lịch sử Git (commit `ae9bbd7`) và trên repository gốc; thanh ngôn ngữ của README có liên kết "English (bản gốc)" tới đó.
* Liên kết trong các lời giải trỏ tới README gốc trên GitHub (`https://github.com/donnemartin/system-design-primer#...`) được đổi thành liên kết tương đối `../../../README.md#<anchor tiếng Việt>` để người đọc ở lại bản tiếng Việt.
* Thêm khung "Về bản dịch tiếng Việt" ở đầu README, ghi chú bản dịch ở mục Giấy phép, và câu ghi công (tiếng Việt, giữ tên tác giả và liên kết) ở đầu mỗi notebook.
* Thêm chú thích tiếng Việt cho các ảnh có chữ tiếng Anh mà phần văn bản xung quanh không mô tả: định lý CAP, mô hình OSI 7 tầng, hướng dẫn học tập. Các sơ đồ kiến trúc khác đã được mô tả bởi văn bản tiếng Việt ngay xung quanh; nhãn "Source:" dưới ảnh được dịch thành "Nguồn:".
* Dịch tại chỗ chữ trong khối "Latency Comparison Numbers" và bảng lũy thừa của 2; mọi con số giữ nguyên định dạng gốc.
* Dịch comment và docstring trong file `.py`, cell code notebook và khối code Markdown; không đổi token code nào.
* Tiêu đề tài liệu tham khảo được dịch; tiêu đề gốc tiếng Anh giữ trong thuộc tính title của liên kết.
* `CONTRIBUTING.md`, `TRANSLATIONS.md` và `.github/PULL_REQUEST_TEMPLATE.md` được dịch tại chỗ, kèm liên kết tới bản gốc.
* 11 file tiếng Nhật/Trung được Việt hóa theo yêu cầu (xem mục 6.2).

## 6. Vấn đề còn tồn tại

1. **Khác quy ước dịch của repository gốc.** [CONTRIBUTING.md gốc](https://github.com/donnemartin/system-design-primer/blob/master/CONTRIBUTING.md) yêu cầu bản dịch nằm trong một file `README-xx.md` và giữ `README.md` bằng tiếng Anh. Fork này dịch tại chỗ theo yêu cầu của dự án dịch thuật. Nếu muốn gửi lên repository gốc, cần chuyển nội dung sang `README-vi.md` và khôi phục `README.md` tiếng Anh (khi đó các file lời giải, code, CONTRIBUTING, TRANSLATIONS và mẫu PR cũng phải giữ tiếng Anh hoặc tách thành file riêng).
2. **Các file tiếng Nhật/Trung đã được Việt hóa và trùng nội dung.** Theo yêu cầu, `README-ja.md`, `README-zh-Hans.md`, `README-zh-TW.md` và 8 file `README-zh-Hans.md` của lời giải nay là tiếng Việt, nội dung giống bản `README.md` tương ứng (theo bản tiếng Anh mới nhất, vốn mới hơn các bản tiếng Nhật/Trung, ví dụ có thêm mục "Tính sẵn sàng qua các con số" và nhiều liên kết đã được cập nhật). Bản tiếng Nhật/Trung gốc không còn trong fork này (vẫn có trong lịch sử Git và trên repository gốc; mỗi file có liên kết tới bản gốc). Thanh ngôn ngữ và `TRANSLATIONS.md` trỏ 日本語/简体中文/繁體中文 tới bản gốc trên repository gốc. Khi sửa bản dịch, cần sửa đồng thời các bản sao này.
3. **Script EPUB.** `generate-epub.sh` gắn nhãn ngôn ngữ `en` cho `README.md` và các lời giải, `ja`/`zh-Hans`/`zh-TW` cho các file nay đã là tiếng Việt. Nếu tạo EPUB từ fork này, nên đổi thành `vi`. Script không được sửa vì là file cấu hình.
4. **Ảnh trong lời giải dùng URL imgur bên ngoài** (`http://i.imgur.com/...`) như bản gốc; các bản PNG cục bộ tương ứng có trong từng thư mục lời giải. Đường dẫn không được đổi theo nguyên tắc giữ nguyên ảnh.
5. **Chữ trong ảnh và bộ thẻ Anki vẫn là tiếng Anh** (dữ liệu nhị phân).
6. **Lỗi có sẵn trong code mẫu của bản gốc** được giữ nguyên, không sửa, vì quy tắc không thay đổi code (chỉ comment/docstring được dịch): ví dụ `while num > 0` thiếu dấu `:` (pastebin), `def __init__(self, db);` (web_crawler), `def get(self, query)` thiếu `:` (query_cache), `def mapper(self, _ line)` thiếu dấu phẩy (sales_rank), `reducer(self, key, value)` dùng biến `values` (mint, sales_rank). Đây là mã giả minh họa trong tài liệu gốc.
7. **Các liên kết bên ngoài không được kiểm tra trực tuyến.** URL được đối chiếu đầy đủ với bản gốc (không thêm, không mất), nhưng khả năng truy cập của từng trang bên ngoài phụ thuộc vào các trang đó, như trong bản gốc.
8. **Chưa có review của người bản ngữ thứ hai.** Theo quy trình của dự án gốc, bản dịch nên được một người khác review trước khi coi là ổn định.

## 7. Kết quả kiểm tra cuối cùng

* Toàn bộ văn xuôi trong repository đã được Việt hóa: README, 8 lời giải, 6 notebook, comment/docstring trong code, CONTRIBUTING, TRANSLATIONS, mẫu PR và 11 file tiếng Nhật/Trung. Phần còn tiếng Anh có chủ ý: định danh và chuỗi trong code, dòng dữ liệu mẫu, nhãn sơ đồ in đậm, câu giấy phép gốc và khối copyright, tiêu đề gốc trong thuộc tính title, chữ trong ảnh và thẻ Anki.
* Mục lục và mọi liên kết nội bộ hoạt động (0 lỗi trên toàn bộ file đã dịch và `docs/vi`).
* Logic code, cấu hình, ảnh và giấy phép không bị thay đổi.
* Bản quyền và ghi công của tác giả gốc được giữ nguyên.

Tỷ lệ hoàn thành trong phạm vi đã xác định: **41/41 file cần dịch (100%)**. Các mục ở phần 6 là việc nên làm tiếp, không phải nội dung chưa dịch.
