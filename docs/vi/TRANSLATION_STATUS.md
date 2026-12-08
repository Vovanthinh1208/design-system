# Trạng thái bản dịch tiếng Việt (Translation Status)

Cập nhật lần cuối: 2026-12-08. Dựa trên commit gốc `ae9bbd7` của [System Design Primer](https://github.com/donnemartin/system-design-primer).

## Tổng quan

| Hạng mục | Số lượng |
|---|---|
| File đã kiểm tra (toàn bộ file Git theo dõi ở commit gốc) | 139 |
| File đã dịch | 41 (1 README + 8 lời giải + 6 notebook + 12 file `.py` + `CONTRIBUTING.md` + `TRANSLATIONS.md` + mẫu PR + 3 README tiếng Nhật/Trung + 8 lời giải tiếng Trung) |
| File mới tạo trong `docs/vi/` | 4 |
| File không cần dịch | 98 |
| File chưa dịch (thuộc phạm vi) | 0 |
| File cần kiểm tra lại | 0 bắt buộc; xem "Vấn đề cần lưu ý" |
| Liên kết cục bộ bị lỗi | 0 |

## File đã dịch

| File | Nội dung | Kiểm tra tiêu đề | Kiểm tra code | Liên kết |
|---|---|---|---|---|
| `README.md` | Toàn bộ: động lực, Anki, đóng góp, mục lục, hướng dẫn học tập, cách tiếp cận phỏng vấn, danh sách bài tập, toàn bộ 50 chủ đề, phụ lục (kể cả chữ trong bảng độ trễ và bảng lũy thừa của 2), tiêu đề tài liệu tham khảo, ghi công, liên hệ, giấy phép | 172/172 khớp | 7/9 khối giống hệt; 2 khối bảng số liệu chỉ dịch chữ, số giữ nguyên | OK |
| `solutions/system_design/pastebin/README.md` | Thiết kế Pastebin (Bit.ly) | 23/23 | 8/8 (comment/docstring đã dịch, code giữ nguyên) | OK |
| `solutions/system_design/twitter/README.md` | Thiết kế timeline và tìm kiếm Twitter | 23/23 | 6/6 | OK |
| `solutions/system_design/web_crawler/README.md` | Thiết kế web crawler | 24/24 | 6/6 (comment/docstring đã dịch) | OK |
| `solutions/system_design/mint/README.md` | Thiết kế Mint.com | 23/23 | 10/10 (comment/docstring đã dịch) | OK |
| `solutions/system_design/social_graph/README.md` | Cấu trúc dữ liệu mạng xã hội | 20/20 | 7/7 (comment đã dịch) | OK |
| `solutions/system_design/query_cache/README.md` | Kho key-value cho công cụ tìm kiếm | 23/23 | 4/4 (comment/docstring đã dịch) | OK |
| `solutions/system_design/sales_rank/README.md` | Xếp hạng doanh số Amazon | 21/21 | 6/6 (docstring đã dịch) | OK |
| `solutions/system_design/scaling_aws/README.md` | Mở rộng đến hàng triệu người dùng trên AWS | 46/46 | 0/0 | OK |
| 6 × `solutions/object_oriented_design/*/*.ipynb` | Cell markdown (ghi công, đề bài, ràng buộc, lời giải) và comment/docstring trong cell code | — | Token code giống bản gốc; metadata giống hệt | — |
| 12 × `*.py`: `call_center`, `deck_of_cards`, `lru_cache`, `online_chat`, `parking_lot`, `mint_mapreduce`, `pastebin`, `query_cache_snippets`, `sales_rank_mapreduce`, `social_graph_snippets`, `web_crawler_mapreduce`, `web_crawler_snippets` | Comment và docstring | — | Chuỗi token (bỏ comment/docstring) giống hệt bản gốc; biên dịch được | — |
| `CONTRIBUTING.md` | Hướng dẫn đóng góp | — | Lệnh git giữ nguyên | OK |
| `TRANSLATIONS.md` | Danh sách bản dịch và người duy trì | — | — | OK |
| `.github/PULL_REQUEST_TEMPLATE.md` | Mẫu pull request | — | — | OK |
| `README-ja.md`, `README-zh-Hans.md`, `README-zh-TW.md` | Trước là bản tiếng Nhật/Trung; nay là bản tiếng Việt, nội dung giống `README.md` (theo bản tiếng Anh mới nhất), kèm ghi chú nguồn, ghi công người dịch gốc và liên kết tới bản gốc | 172/172 | 9/9 như `README.md` | OK |
| 8 × `solutions/system_design/*/README-zh-Hans.md` | Trước là bản tiếng Trung; nay là bản tiếng Việt, nội dung giống `README.md` cùng thư mục, kèm liên kết tới bản tiếng Trung gốc | Như bản tiếng Việt | Như bản tiếng Việt | OK |

## File mới tạo

| File | Mục đích |
|---|---|
| `docs/vi/GLOSSARY.md` | Bảng thuật ngữ và quy ước dịch |
| `docs/vi/TRANSLATION_PLAN.md` | Báo cáo audit và kế hoạch dịch |
| `docs/vi/TRANSLATION_STATUS.md` | File này |
| `docs/vi/TRANSLATION_FINAL_REPORT.md` | Báo cáo cuối cùng |

## File không cần dịch

| Nhóm | File | Lý do |
|---|---|---|
| Giấy phép | `LICENSE.txt` | Văn bản pháp lý, giữ nguyên |
| Mã nguồn không có chữ cần dịch | 14 file `*.py` (không có comment/docstring, hoặc chỉ có dữ liệu mẫu) | Không có văn xuôi |
| Cấu hình/script | `.gitattributes`, `.gitignore`, `epub-metadata.yaml`, `generate-epub.sh` | Cấu hình |
| Ảnh | 36 file trong `images/`, 23 file PNG khác | Ảnh, giữ nguyên đường dẫn |
| Dữ liệu nhị phân | 17 file `*.graffle`, 3 file `*.apkg` | Nguồn sơ đồ và bộ thẻ Anki |

## Nội dung giữ tiếng Anh có chủ ý

* Định danh trong code (tên biến, hàm, class, bảng, cột, JSON key), chuỗi trong code và dòng dữ liệu mẫu trong docstring.
* Tên thành phần in đậm trong sơ đồ (**Web Server**, **Write API**...) để khớp với chữ trong hình.
* Câu giấy phép gốc tiếng Anh trong mục Giấy phép (giữ kèm bản dịch tiếng Việt, vì đây là văn bản pháp lý của tác giả) và khối copyright.
* Tiêu đề gốc của tài liệu tham khảo: nằm trong thuộc tính title của liên kết (hiện khi rê chuột), phần hiển thị là tiếng Việt.
* Chữ trong ảnh và bộ thẻ Anki (dữ liệu nhị phân).

## Nội dung còn thiếu so với yêu cầu

* **Thiết kế mảng vòng (Circular Array)**: bản gốc chưa có lời giải (chỉ có liên kết "Contribute"). Bản dịch giữ nguyên trạng thái này và ghi chú rõ trong README; không tự tạo nội dung.
* **Mục "Đang phát triển"** (MapReduce, consistent hashing, scatter gather): bản gốc chỉ liệt kê tên chủ đề; bản dịch dịch đúng danh sách đó.

## Vấn đề cần lưu ý (không chặn việc sử dụng)

Xem chi tiết trong [TRANSLATION_FINAL_REPORT.md](TRANSLATION_FINAL_REPORT.md#6-vấn-đề-còn-tồn-tại).
