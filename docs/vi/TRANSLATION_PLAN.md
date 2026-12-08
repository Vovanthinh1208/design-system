# Kế hoạch Việt hóa System Design Primer (Translation Plan)

Tài liệu này ghi lại kết quả audit repository và kế hoạch dịch đã được áp dụng cho bản dịch tiếng Việt của [System Design Primer](https://github.com/donnemartin/system-design-primer) (tác giả: Donne Martin, giấy phép CC BY 4.0). Bản dịch không phải tài liệu chính thức do tác giả gốc phát hành.

## 1. Audit repository

* Branch gốc: `master` (sạch, không có thay đổi chưa commit). Commit gốc: `ae9bbd7`.
* Branch làm việc: `docs/vietnamese-translation`.
* Tổng số file được Git theo dõi: **139**.

| Nhóm file | Số lượng | Quyết định |
|---|---|---|
| Markdown (`*.md`) | 23 | Dịch toàn bộ: 12 file tiếng Anh (README, 8 lời giải, CONTRIBUTING, TRANSLATIONS, mẫu PR) và 11 file tiếng Nhật/Trung |
| Jupyter notebook (`*.ipynb`) — bài thiết kế hướng đối tượng | 6 | Dịch các cell markdown; trong cell code chỉ dịch comment/docstring, đồng bộ với file `.py` |
| Mã nguồn Python (`*.py`) | 26 | Dịch comment và docstring (12 file có nội dung cần dịch); không đổi bất kỳ token code nào |
| Ảnh trong `images/` | 36 | Giữ nguyên; thêm chú thích tiếng Việt khi cần |
| Ảnh PNG khác (`solutions/**`, `resources/study_guide.png`) | 23 | Giữ nguyên (bản sao cục bộ của sơ đồ) |
| File nhị phân `*.graffle` (nguồn sơ đồ) và `*.apkg` (bộ thẻ Anki) | 20 | Không dịch (dữ liệu nhị phân) |
| `LICENSE.txt` | 1 | Giữ nguyên (văn bản pháp lý) |
| Cấu hình/script: `.gitattributes`, `.gitignore`, `epub-metadata.yaml`, `generate-epub.sh` | 4 | Không sửa |

### Phân loại các file Markdown

| File | Loại | Quyết định |
|---|---|---|
| `README.md` | Tài liệu chính | **Dịch tại chỗ** — trở thành điểm bắt đầu cho người đọc tiếng Việt |
| `solutions/system_design/{pastebin,twitter,web_crawler,mint,social_graph,query_cache,sales_rank,scaling_aws}/README.md` | Lời giải phỏng vấn thiết kế hệ thống | **Dịch tại chỗ** |
| `CONTRIBUTING.md` | Tài liệu đóng góp của dự án gốc | **Dịch tại chỗ**, kèm liên kết tới bản gốc tiếng Anh |
| `TRANSLATIONS.md` | Danh sách maintainer các bản dịch của dự án gốc | **Dịch tại chỗ**; giữ nguyên tên người, username và liên kết |
| `.github/PULL_REQUEST_TEMPLATE.md` | Mẫu mô tả pull request | **Dịch tại chỗ**; giữ ví dụ tiền tố `ja: Fix ...` |
| `README-ja.md`, `README-zh-Hans.md`, `README-zh-TW.md` | Bản dịch ngôn ngữ khác (dựa trên một phiên bản tiếng Anh cũ hơn) | **Việt hóa theo yêu cầu**: dùng bản tiếng Việt của `README.md` (theo bản tiếng Anh mới nhất) để thuật ngữ thống nhất; thêm ghi chú nguồn, ghi công người dịch gốc, liên kết tới bản gốc |
| `solutions/system_design/*/README-zh-Hans.md` (8 file) | Bản dịch tiếng Trung giản thể của lời giải | **Việt hóa theo yêu cầu**, cùng cách làm như trên |

### Giấy phép

Nội dung được phân phối theo Creative Commons Attribution 4.0 International (CC BY 4.0). Giấy phép này cho phép tạo tác phẩm phái sinh (bản dịch) với điều kiện ghi công. Kế hoạch: giữ nguyên `LICENSE.txt`, giữ nguyên khối copyright trong README, giữ ghi công tác giả trong mọi notebook, và thêm thông báo "bản dịch không chính thức" ở đầu README.

## 2. Thuật ngữ

Xây dựng [GLOSSARY.md](GLOSSARY.md) trước khi dịch, gồm quy ước chung (thuật ngữ nào giữ tiếng Anh, cách ghi số, cách dịch các cụm lặp lại như "Source(s) and further reading" → "Nguồn và đọc thêm") và bảng thuật ngữ có định nghĩa, ví dụ, chủ đề liên quan.

## 3. Thứ tự dịch

1. README: phần mở đầu, Hướng dẫn học tập, Cách tiếp cận câu hỏi phỏng vấn.
2. Nền tảng: Hiệu năng và khả năng mở rộng, Độ trễ và thông lượng.
3. Tính sẵn sàng và tính nhất quán: CAP, các mô hình nhất quán, các mô hình sẵn sàng.
4. DNS, CDN, Bộ cân bằng tải, Reverse proxy, Tầng ứng dụng.
5. Cơ sở dữ liệu: RDBMS (nhân bản, federation, sharding, phi chuẩn hóa, tinh chỉnh SQL), NoSQL, SQL hay NoSQL.
6. Bộ nhớ đệm và các chiến lược cập nhật cache.
7. Xử lý bất đồng bộ.
8. Giao tiếp: HTTP, TCP, UDP, RPC, REST.
9. Bảo mật.
10. Lời giải thiết kế hệ thống (8 bài).
11. Thiết kế hướng đối tượng (6 notebook).
12. Phụ lục.
13. Tài liệu khác (CONTRIBUTING, TRANSLATIONS, mẫu PR, docs/vi).
14. Comment và docstring trong code (file `.py`, cell code notebook, khối code trong Markdown) và phần chữ của bảng độ trễ, bảng lũy thừa của 2.

## 4. Chiến lược bảo toàn liên kết

Khi dịch tiêu đề, anchor do GitHub sinh ra sẽ thay đổi (ví dụ `#load-balancer` → `#bộ-cân-bằng-tải-load-balancer`). Quy trình:

1. Dịch nhưng giữ **đúng số lượng, thứ tự và cấp** của mọi tiêu đề so với bản gốc.
2. Một script căn chỉnh tiêu đề bản gốc và bản dịch theo vị trí, sinh bảng ánh xạ anchor cũ → anchor mới (đồng thời phát hiện tiêu đề bị thiếu/thừa/sai cấp).
3. Viết lại mọi liên kết nội bộ bằng bảng ánh xạ, kể cả liên kết từ các file lời giải và từ `docs/vi` tới README.
4. Các liên kết từ lời giải tới README gốc trên GitHub (`https://github.com/donnemartin/system-design-primer#...`) được chuyển thành liên kết tương đối `../../../README.md#...` để người đọc ở lại bản tiếng Việt.
5. Thuật toán sinh anchor được kiểm chứng trên bản gốc trước (213 liên kết cục bộ, 0 lỗi).

## 5. Kiểm tra chất lượng sau mỗi nhóm

* Căn chỉnh tiêu đề (số lượng, thứ tự, cấp).
* Kiểm tra liên kết/ảnh cục bộ và anchor.
* So sánh từng khối code với bản gốc: sau khi đảo ngược phép dịch comment/docstring phải giống hệt từng byte; với file `.py`, chuỗi token (bỏ comment và docstring) phải giống hệt bản gốc.
* So sánh tập URL bên ngoài và tập ảnh với bản gốc.
* Quét các dòng văn xuôi còn tiếng Anh.
* Với notebook: metadata, output và execution count giống bản gốc; cell code chỉ khác ở comment/docstring.

Tiến độ: [TRANSLATION_STATUS.md](TRANSLATION_STATUS.md). Kết quả: [TRANSLATION_FINAL_REPORT.md](TRANSLATION_FINAL_REPORT.md).
