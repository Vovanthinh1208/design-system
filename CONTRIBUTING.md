Hướng dẫn đóng góp (Contributing)
================================

*Đây là bản dịch tiếng Việt, không chính thức, của [CONTRIBUTING.md bản gốc tiếng Anh](https://github.com/donnemartin/system-design-primer/blob/master/CONTRIBUTING.md) trong dự án [System Design Primer](https://github.com/donnemartin/system-design-primer) của Donne Martin. File gốc tiếng Anh vẫn là văn bản có hiệu lực cho repository gốc; nếu có khác biệt, hãy theo bản gốc.*

Mọi đóng góp đều được hoan nghênh!

**Vui lòng đọc kỹ trang này để quá trình review code diễn ra suôn sẻ nhất có thể và tăng tối đa khả năng đóng góp của bạn được merge.**

## Báo lỗi (Bug Reports)

Để báo lỗi hoặc gửi yêu cầu, hãy [tạo một issue](https://github.com/donnemartin/system-design-primer/issues).

## Pull Request

Cách đóng góp được ưu tiên là fork
[repository chính](https://github.com/donnemartin/system-design-primer) trên GitHub.

1. Fork [repository chính](https://github.com/donnemartin/system-design-primer). Nhấn nút 'Fork' ở gần đầu trang. Thao tác này tạo một bản sao của mã nguồn dưới tài khoản của bạn trên máy chủ GitHub.

2. Clone bản sao này về ổ đĩa máy bạn:

        $ git clone git@github.com:YourLogin/system-design-primer.git
        $ cd system-design-primer

3. Tạo một branch để chứa các thay đổi của bạn và bắt đầu chỉnh sửa. Đừng làm việc trên branch `master`!

        $ git checkout -b my-feature

4. Làm việc trên bản sao này trên máy tính của bạn, dùng Git để quản lý phiên bản. Khi chỉnh sửa xong, chạy các lệnh sau để ghi nhận thay đổi trong Git:

        $ git add modified_files
        $ git commit

5. Đẩy các thay đổi lên GitHub bằng:

        $ git push -u origin my-feature

6. Cuối cùng, vào trang web của bản fork repo `system-design-primer` của bạn và nhấn 'Pull Request' để gửi thay đổi đi review.

### Tài liệu về Pull Request của GitHub

Nếu bạn chưa quen với pull request, hãy xem [tài liệu về pull request](https://help.github.com/articles/using-pull-requests/).

## Bản dịch (Translations)

Chúng tôi mong muốn hướng dẫn này có mặt ở nhiều ngôn ngữ. Quy trình duy trì các bản dịch như sau:

* Phiên bản gốc và nội dung của hướng dẫn được duy trì bằng tiếng Anh.
* Các bản dịch bám theo nội dung của bản gốc. Người đóng góp phải biết ít nhất một chút tiếng Anh để các bản dịch không bị lệch khỏi bản gốc.
* Mỗi bản dịch có một người duy trì (maintainer) để cập nhật bản dịch khi bản gốc thay đổi và để review thay đổi của người khác. Việc này không tốn nhiều thời gian, nhưng sự review của maintainer là quan trọng để giữ chất lượng.

Xem [Các bản dịch (Translations)](TRANSLATIONS.md).

### Thay đổi đối với các bản dịch

* Thay đổi về nội dung nên được thực hiện ở bản tiếng Anh trước, sau đó mới được dịch sang các ngôn ngữ khác.
* Các thay đổi nhằm cải thiện bản dịch nên được thực hiện trực tiếp trên file của ngôn ngữ đó. Mỗi pull request chỉ nên sửa một ngôn ngữ.
* Gửi pull request với các thay đổi trên file của ngôn ngữ đó. Mỗi ngôn ngữ có một maintainer review các thay đổi của ngôn ngữ đó. Sau đó maintainer chính [@donnemartin](https://github.com/donnemartin) sẽ merge.
* Thêm tiền tố mã ngôn ngữ vào pull request và issue nếu chúng chỉ dành cho bản dịch đó, ví dụ "es: Improve grammar", để các maintainer dễ tìm.
* Tag maintainer của bản dịch để review code, xem danh sách [maintainer các bản dịch](TRANSLATIONS.md).
    * Bạn cần được một người bản ngữ (tốt nhất là maintainer của ngôn ngữ đó) review trước khi pull request được merge.

### Thêm bản dịch cho ngôn ngữ mới

Bản dịch sang ngôn ngữ mới luôn được hoan nghênh! Hãy nhớ rằng một bản dịch cần được duy trì.

* Bạn có thời gian để làm maintainer cho một ngôn ngữ mới không? Hãy xem danh sách [các bản dịch](TRANSLATIONS.md) và cho chúng tôi biết để chúng tôi có thể trông cậy vào bạn trong tương lai.
* Kiểm tra [các bản dịch](TRANSLATIONS.md), các issue và pull request để xem một bản dịch có đang được thực hiện hay bị đình trệ không. Nếu đang được thực hiện, hãy đề nghị giúp đỡ. Nếu bị đình trệ, hãy cân nhắc trở thành maintainer nếu bạn có thể cam kết.
* Nếu một bản dịch chưa được bắt đầu, hãy tạo một issue cho ngôn ngữ của bạn để mọi người biết bạn đang làm và chúng ta sẽ phối hợp. Hãy xác nhận bạn có trình độ bản ngữ với ngôn ngữ đó và sẵn sàng duy trì bản dịch, để nó không bị bỏ rơi.
* Để bắt đầu, hãy fork repo, sau đó gửi một pull request tới repo chính với duy nhất một file README-xx.md được thêm vào, trong đó xx là mã ngôn ngữ. Dùng [thẻ ngôn ngữ IETF](https://www.w3.org/International/articles/language-tags/) chuẩn, tức là giống như Wikipedia đang dùng, *không phải* mã của một quốc gia. Thường đó chỉ là mã hai chữ cái viết thường, ví dụ `fr` cho tiếng Pháp và `uk` cho tiếng Ukraina (không phải `ua`, là mã quốc gia). Với các ngôn ngữ có biến thể, dùng thẻ ngắn nhất, như `zh-Hant`.
* Bạn cứ thoải mái mời bạn bè giúp bản dịch ban đầu bằng cách để họ fork repo của bạn, rồi merge pull request của họ vào repo đã fork của bạn. Dịch thuật là việc khó và thường có lỗi cần người khác phát hiện.
* Thêm liên kết tới bản dịch của bạn ở đầu mọi file README-XX.md. Để thống nhất, liên kết nên được thêm theo thứ tự bảng chữ cái của mã ISO, và văn bản liên kết nên viết bằng chính ngôn ngữ đó.
* Khi bạn đã dịch xong toàn bộ README.md tiếng Anh, hãy bình luận trên pull request ở repo chính rằng nó đã sẵn sàng để merge.
    * Bạn cần có một bản dịch hoàn chỉnh và đã được review của README.md tiếng Anh trước khi bản dịch được merge vào branch `master`.
    * Khi được chấp nhận, pull request của bạn sẽ được squash thành một commit duy nhất vào branch `master`.

### Ghi công mẫu bản dịch

Cảm ơn [The Art of Command Line](https://github.com/jlevy/the-art-of-command-line) về mẫu bản dịch.

---

*Ghi chú về bản dịch tiếng Việt trong fork này:* bản dịch ở fork này dịch trực tiếp `README.md` và các file lời giải (theo yêu cầu của dự án dịch thuật này), khác với quy ước `README-xx.md` nêu ở trên của repository gốc. Nếu muốn gửi bản dịch lên repository gốc, cần chuyển nội dung tiếng Việt sang file `README-vi.md` và khôi phục `README.md` tiếng Anh. Xem [docs/vi/TRANSLATION_FINAL_REPORT.md](docs/vi/TRANSLATION_FINAL_REPORT.md).
