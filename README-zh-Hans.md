*[English (bản gốc)](https://github.com/donnemartin/system-design-primer/blob/master/README.md) ∙ [日本語](https://github.com/donnemartin/system-design-primer/blob/master/README-ja.md) ∙ [简体中文](https://github.com/donnemartin/system-design-primer/blob/master/README-zh-Hans.md) ∙ [繁體中文](https://github.com/donnemartin/system-design-primer/blob/master/README-zh-TW.md) | [العَرَبِيَّة‎](https://github.com/donnemartin/system-design-primer/issues/170) ∙ [বাংলা](https://github.com/donnemartin/system-design-primer/issues/220) ∙ [Português do Brasil](https://github.com/donnemartin/system-design-primer/issues/40) ∙ [Deutsch](https://github.com/donnemartin/system-design-primer/issues/186) ∙ [ελληνικά](https://github.com/donnemartin/system-design-primer/issues/130) ∙ [עברית](https://github.com/donnemartin/system-design-primer/issues/272) ∙ [Italiano](https://github.com/donnemartin/system-design-primer/issues/104) ∙ [한국어](https://github.com/donnemartin/system-design-primer/issues/102) ∙ [فارسی](https://github.com/donnemartin/system-design-primer/issues/110) ∙ [Polski](https://github.com/donnemartin/system-design-primer/issues/68) ∙ [русский язык](https://github.com/donnemartin/system-design-primer/issues/87) ∙ [Español](https://github.com/donnemartin/system-design-primer/issues/136) ∙ [ภาษาไทย](https://github.com/donnemartin/system-design-primer/issues/187) ∙ [Türkçe](https://github.com/donnemartin/system-design-primer/issues/39) ∙ [tiếng Việt](README.md) ∙ [Français](https://github.com/donnemartin/system-design-primer/issues/250) | [Thêm bản dịch](https://github.com/donnemartin/system-design-primer/issues/28 "Add Translation")*

> **Về bản dịch tiếng Việt**
>
> Đây là bản dịch tiếng Việt dựa trên dự án [System Design Primer](https://github.com/donnemartin/system-design-primer) của [Donne Martin](https://github.com/donnemartin). Bản dịch **không phải** tài liệu chính thức do tác giả gốc phát hành. Nội dung gốc và bản dịch đều được phân phối theo giấy phép [Creative Commons Attribution 4.0 International (CC BY 4.0)](#giấy-phép-license).
>
> * Repository gốc: https://github.com/donnemartin/system-design-primer
> * Thảo luận về bản dịch tiếng Việt trên repository gốc: [issue #127](https://github.com/donnemartin/system-design-primer/issues/127)
> * Bảng thuật ngữ dùng thống nhất trong bản dịch: [docs/vi/GLOSSARY.md](docs/vi/GLOSSARY.md)
> * Trạng thái bản dịch: [docs/vi/TRANSLATION_STATUS.md](docs/vi/TRANSLATION_STATUS.md)
>
> Các hình ảnh và sơ đồ được giữ nguyên từ bản gốc (chữ trong hình là tiếng Anh). Nhiều thuật ngữ kỹ thuật được giữ tiếng Anh trong ngoặc để bạn dễ đối chiếu với tài liệu quốc tế.
>
> **Ghi chú về file này:** `README-zh-Hans.md` vốn là bản dịch tiếng Trung giản thể của System Design Primer (người duy trì: [@sqrthree](https://github.com/sqrthree)). Trong fork này, file đã được Việt hóa và có nội dung giống [README.md](README.md), dựa trên phiên bản tiếng Anh mới nhất (mới hơn bản tiếng Trung giản thể gốc). Bản tiếng Trung giản thể gốc: [README-zh-Hans.md trên repository gốc](https://github.com/donnemartin/system-design-primer/blob/master/README-zh-Hans.md).
>
> Bản tiếng Trung giản thể gốc do [Dự án dịch thuật Juejin (掘金翻译计划)](https://github.com/xitu/gold-miner) thực hiện. Người dịch: [XatMassacrE](https://github.com/XatMassacrE), [L9m](https://github.com/L9m), [Airmacho](https://github.com/Airmacho), [xiaoyusilen](https://github.com/xiaoyusilen), [jifaxu](https://github.com/jifaxu), [根号三](https://github.com/sqrthree). Có thể so sánh bản dịch đó với bản tiếng Anh qua [liên kết này](https://github.com/xitu/system-design-primer/compare/master...donnemartin:master). Ghi chú của người dịch bản tiếng Trung: bài "Các con số về độ trễ" có [bản dịch tiếng Trung trên OSChina](https://www.oschina.net/news/30009/every-programmer-should-know).

**Hãy giúp [dịch](TRANSLATIONS.md) tài liệu hướng dẫn này!**

# System Design Primer — Nhập môn Thiết kế Hệ thống

<p align="center">
  <img src="images/jj3A5N8.png">
  <br/>
</p>

## Động lực

> Học cách thiết kế các hệ thống quy mô lớn.
>
> Chuẩn bị cho vòng phỏng vấn thiết kế hệ thống.

### Học cách thiết kế các hệ thống quy mô lớn

Học cách thiết kế các hệ thống có khả năng mở rộng (scalable) sẽ giúp bạn trở thành một kỹ sư giỏi hơn.

Thiết kế hệ thống (system design) là một chủ đề rộng. Có **vô số tài liệu nằm rải rác trên web** về các nguyên lý thiết kế hệ thống.

Repo này là một **bộ sưu tập có tổ chức** các tài liệu giúp bạn học cách xây dựng hệ thống ở quy mô lớn.

### Học hỏi từ cộng đồng mã nguồn mở

Đây là một dự án mã nguồn mở, được cập nhật liên tục.

Mọi [đóng góp](#đóng-góp) đều được hoan nghênh!

### Chuẩn bị cho vòng phỏng vấn thiết kế hệ thống

Bên cạnh phỏng vấn lập trình (coding interview), thiết kế hệ thống là một **phần bắt buộc** trong **quy trình phỏng vấn kỹ thuật** tại nhiều công ty công nghệ.

**Luyện tập các câu hỏi phỏng vấn thiết kế hệ thống phổ biến** và **so sánh** kết quả của bạn với **lời giải mẫu**: phần thảo luận, mã nguồn và sơ đồ.

Các chủ đề bổ sung để chuẩn bị phỏng vấn:

* [Hướng dẫn học tập](#hướng-dẫn-học-tập)
* [Cách tiếp cận một câu hỏi phỏng vấn thiết kế hệ thống](#cách-tiếp-cận-một-câu-hỏi-phỏng-vấn-thiết-kế-hệ-thống)
* [Câu hỏi phỏng vấn thiết kế hệ thống, **kèm lời giải**](#câu-hỏi-phỏng-vấn-thiết-kế-hệ-thống-kèm-lời-giải)
* [Câu hỏi phỏng vấn thiết kế hướng đối tượng, **kèm lời giải**](#câu-hỏi-phỏng-vấn-thiết-kế-hướng-đối-tượng-kèm-lời-giải)
* [Các câu hỏi phỏng vấn thiết kế hệ thống bổ sung](#các-câu-hỏi-phỏng-vấn-thiết-kế-hệ-thống-bổ-sung)

## Thẻ ghi nhớ Anki

<p align="center">
  <img src="images/zdCAkB3.png">
  <br/>
</p>

Các [bộ thẻ ghi nhớ Anki](https://apps.ankiweb.net/) được cung cấp sử dụng phương pháp lặp lại ngắt quãng (spaced repetition) để giúp bạn ghi nhớ các khái niệm thiết kế hệ thống then chốt.

* [Bộ thẻ thiết kế hệ thống](https://github.com/donnemartin/system-design-primer/tree/master/resources/flash_cards/System%20Design.apkg)
* [Bộ thẻ bài tập thiết kế hệ thống](https://github.com/donnemartin/system-design-primer/tree/master/resources/flash_cards/System%20Design%20Exercises.apkg)
* [Bộ thẻ bài tập thiết kế hướng đối tượng](https://github.com/donnemartin/system-design-primer/tree/master/resources/flash_cards/OO%20Design.apkg)

Rất tiện để ôn tập khi đang di chuyển.

*Lưu ý của bản dịch: nội dung các bộ thẻ Anki vẫn là tiếng Anh (file `.apkg` là dữ liệu nhị phân, không được dịch).*

### Tài nguyên lập trình: Interactive Coding Challenges

Bạn đang tìm tài liệu để chuẩn bị cho [**vòng phỏng vấn lập trình (Coding Interview)**](https://github.com/donnemartin/interactive-coding-challenges)?

<p align="center">
  <img src="images/b4YtAEN.png">
  <br/>
</p>

Hãy xem repo "chị em" [**Interactive Coding Challenges**](https://github.com/donnemartin/interactive-coding-challenges), trong đó có thêm một bộ thẻ Anki:

* [Bộ thẻ lập trình](https://github.com/donnemartin/interactive-coding-challenges/tree/master/anki_cards/Coding.apkg)

## Đóng góp

> Học hỏi từ cộng đồng.

Bạn cứ thoải mái gửi pull request để giúp:

* Sửa lỗi
* Cải thiện các phần
* Thêm phần mới
* [Dịch thuật](https://github.com/donnemartin/system-design-primer/issues/28)

Những nội dung cần được trau chuốt thêm được đặt trong mục [đang phát triển](#đang-phát-triển-under-development).

Hãy xem [Hướng dẫn đóng góp](CONTRIBUTING.md).

## Mục lục các chủ đề thiết kế hệ thống

> Tóm tắt nhiều chủ đề thiết kế hệ thống, bao gồm ưu và nhược điểm. **Mọi thứ đều là sự đánh đổi (trade-off)**.
>
> Mỗi phần đều có liên kết đến các tài liệu chuyên sâu hơn.

<p align="center">
  <img src="images/jrUBAF7.png">
  <br/>
</p>

* [Các chủ đề thiết kế hệ thống: bắt đầu từ đây](#các-chủ-đề-thiết-kế-hệ-thống-bắt-đầu-từ-đây)
    * [Bước 1: Xem bài giảng video về khả năng mở rộng](#bước-1-xem-bài-giảng-video-về-khả-năng-mở-rộng)
    * [Bước 2: Đọc bài viết về khả năng mở rộng](#bước-2-đọc-bài-viết-về-khả-năng-mở-rộng)
    * [Các bước tiếp theo](#các-bước-tiếp-theo)
* [Hiệu năng và khả năng mở rộng](#hiệu-năng-và-khả-năng-mở-rộng-performance-vs-scalability)
* [Độ trễ và thông lượng](#độ-trễ-và-thông-lượng-latency-vs-throughput)
* [Tính sẵn sàng và tính nhất quán](#tính-sẵn-sàng-và-tính-nhất-quán-availability-vs-consistency)
    * [Định lý CAP](#định-lý-cap)
        * [CP - tính nhất quán và khả năng chịu phân vùng](#cp---tính-nhất-quán-và-khả-năng-chịu-phân-vùng)
        * [AP - tính sẵn sàng và khả năng chịu phân vùng](#ap---tính-sẵn-sàng-và-khả-năng-chịu-phân-vùng)
* [Các mô hình nhất quán](#các-mô-hình-nhất-quán-consistency-patterns)
    * [Nhất quán yếu](#nhất-quán-yếu-weak-consistency)
    * [Nhất quán cuối cùng](#nhất-quán-cuối-cùng-eventual-consistency)
    * [Nhất quán mạnh](#nhất-quán-mạnh-strong-consistency)
* [Các mô hình đảm bảo tính sẵn sàng](#các-mô-hình-đảm-bảo-tính-sẵn-sàng-availability-patterns)
    * [Chuyển đổi dự phòng (Fail-over)](#chuyển-đổi-dự-phòng-fail-over)
    * [Nhân bản (Replication)](#nhân-bản-replication)
    * [Tính sẵn sàng qua các con số](#tính-sẵn-sàng-qua-các-con-số)
* [Hệ thống tên miền (DNS)](#hệ-thống-tên-miền-domain-name-system---dns)
* [Mạng phân phối nội dung (CDN)](#mạng-phân-phối-nội-dung-content-delivery-network---cdn)
    * [Push CDN](#push-cdn)
    * [Pull CDN](#pull-cdn)
* [Bộ cân bằng tải (Load balancer)](#bộ-cân-bằng-tải-load-balancer)
    * [Chủ động - bị động (Active-passive)](#chủ-động---bị-động-active-passive)
    * [Chủ động - chủ động (Active-active)](#chủ-động---chủ-động-active-active)
    * [Cân bằng tải tầng 4](#cân-bằng-tải-tầng-4-layer-4-load-balancing)
    * [Cân bằng tải tầng 7](#cân-bằng-tải-tầng-7-layer-7-load-balancing)
    * [Mở rộng theo chiều ngang](#mở-rộng-theo-chiều-ngang-horizontal-scaling)
* [Reverse proxy (máy chủ web)](#reverse-proxy-máy-chủ-web)
    * [Bộ cân bằng tải và reverse proxy](#bộ-cân-bằng-tải-và-reverse-proxy)
* [Tầng ứng dụng (Application layer)](#tầng-ứng-dụng-application-layer)
    * [Microservices](#microservices)
    * [Khám phá dịch vụ (Service discovery)](#khám-phá-dịch-vụ-service-discovery)
* [Cơ sở dữ liệu](#cơ-sở-dữ-liệu-database)
    * [Hệ quản trị cơ sở dữ liệu quan hệ (RDBMS)](#hệ-quản-trị-cơ-sở-dữ-liệu-quan-hệ-relational-database-management-system---rdbms)
        * [Nhân bản master-slave](#nhân-bản-master-slave-master-slave-replication)
        * [Nhân bản master-master](#nhân-bản-master-master-master-master-replication)
        * [Liên kết (Federation)](#liên-kết-federation)
        * [Phân mảnh (Sharding)](#phân-mảnh-sharding)
        * [Phi chuẩn hóa (Denormalization)](#phi-chuẩn-hóa-denormalization)
        * [Tinh chỉnh SQL (SQL tuning)](#tinh-chỉnh-sql-sql-tuning)
    * [NoSQL](#nosql)
        * [Kho key-value (Key-value store)](#kho-key-value-key-value-store)
        * [Kho tài liệu (Document store)](#kho-tài-liệu-document-store)
        * [Kho cột rộng (Wide column store)](#kho-cột-rộng-wide-column-store)
        * [Cơ sở dữ liệu đồ thị (Graph database)](#cơ-sở-dữ-liệu-đồ-thị-graph-database)
    * [SQL hay NoSQL](#sql-hay-nosql)
* [Bộ nhớ đệm (Cache)](#bộ-nhớ-đệm-cache)
    * [Cache phía client](#cache-phía-client-client-caching)
    * [Cache trên CDN](#cache-trên-cdn-cdn-caching)
    * [Cache trên máy chủ web](#cache-trên-máy-chủ-web-web-server-caching)
    * [Cache cơ sở dữ liệu](#cache-cơ-sở-dữ-liệu-database-caching)
    * [Cache ứng dụng](#cache-ứng-dụng-application-caching)
    * [Cache ở mức truy vấn cơ sở dữ liệu](#cache-ở-mức-truy-vấn-cơ-sở-dữ-liệu)
    * [Cache ở mức đối tượng](#cache-ở-mức-đối-tượng)
    * [Khi nào cập nhật cache](#khi-nào-cập-nhật-cache)
        * [Cache-aside](#cache-aside)
        * [Write-through](#write-through)
        * [Write-behind (write-back)](#write-behind-write-back)
        * [Refresh-ahead](#refresh-ahead)
* [Xử lý bất đồng bộ (Asynchronism)](#xử-lý-bất-đồng-bộ-asynchronism)
    * [Hàng đợi thông điệp (Message queue)](#hàng-đợi-thông-điệp-message-queues)
    * [Hàng đợi tác vụ (Task queue)](#hàng-đợi-tác-vụ-task-queues)
    * [Áp lực ngược (Back pressure)](#áp-lực-ngược-back-pressure)
* [Giao tiếp (Communication)](#giao-tiếp-communication)
    * [Giao thức điều khiển truyền vận (TCP)](#giao-thức-điều-khiển-truyền-vận-transmission-control-protocol---tcp)
    * [Giao thức gói dữ liệu người dùng (UDP)](#giao-thức-gói-dữ-liệu-người-dùng-user-datagram-protocol---udp)
    * [Gọi thủ tục từ xa (RPC)](#gọi-thủ-tục-từ-xa-remote-procedure-call---rpc)
    * [Chuyển giao trạng thái đại diện (REST)](#chuyển-giao-trạng-thái-đại-diện-representational-state-transfer---rest)
* [Bảo mật](#bảo-mật-security)
* [Phụ lục](#phụ-lục-appendix)
    * [Bảng lũy thừa của 2](#bảng-lũy-thừa-của-2-powers-of-two-table)
    * [Các con số về độ trễ mà mọi lập trình viên nên biết](#các-con-số-về-độ-trễ-mà-mọi-lập-trình-viên-nên-biết)
    * [Các câu hỏi phỏng vấn thiết kế hệ thống bổ sung](#các-câu-hỏi-phỏng-vấn-thiết-kế-hệ-thống-bổ-sung)
    * [Kiến trúc thực tế](#kiến-trúc-thực-tế-real-world-architectures)
    * [Kiến trúc của các công ty](#kiến-trúc-của-các-công-ty-company-architectures)
    * [Blog kỹ thuật của các công ty](#blog-kỹ-thuật-của-các-công-ty-company-engineering-blogs)
* [Đang phát triển](#đang-phát-triển-under-development)
* [Ghi công](#ghi-công-credits)
* [Thông tin liên hệ](#thông-tin-liên-hệ-contact-info)
* [Giấy phép](#giấy-phép-license)

## Hướng dẫn học tập

> Các chủ đề nên ôn tập, được gợi ý dựa trên quỹ thời gian chuẩn bị phỏng vấn của bạn (ngắn, trung bình, dài).

![Imgur](images/OfVllex.png)

*Chú thích hình (tiếng Việt): bảng gợi ý những chủ đề cần ôn theo ba mức quỹ thời gian — ngắn, trung bình và dài.*

**Hỏi: Để đi phỏng vấn, tôi có cần biết mọi thứ ở đây không?**

**Đáp: Không, bạn không cần biết mọi thứ ở đây để chuẩn bị cho buổi phỏng vấn**.

Những gì bạn được hỏi trong một buổi phỏng vấn phụ thuộc vào các yếu tố như:

* Bạn có bao nhiêu kinh nghiệm
* Nền tảng kỹ thuật của bạn là gì
* Bạn đang ứng tuyển vào vị trí nào
* Bạn đang phỏng vấn với những công ty nào
* May mắn

Các ứng viên nhiều kinh nghiệm hơn thường được kỳ vọng hiểu biết nhiều hơn về thiết kế hệ thống. Kiến trúc sư (architect) hoặc trưởng nhóm (team lead) có thể được kỳ vọng biết nhiều hơn so với các thành viên đóng góp cá nhân (individual contributor). Các công ty công nghệ hàng đầu thường có một hoặc nhiều vòng phỏng vấn thiết kế.

Hãy bắt đầu từ bao quát rồi đi sâu vào một vài lĩnh vực. Biết một chút về nhiều chủ đề thiết kế hệ thống then chốt sẽ rất có ích. Hãy điều chỉnh hướng dẫn sau đây dựa trên quỹ thời gian, kinh nghiệm, vị trí bạn ứng tuyển và những công ty bạn phỏng vấn.

* **Quỹ thời gian ngắn** - Hướng đến **độ bao quát** các chủ đề thiết kế hệ thống. Luyện tập bằng cách giải **một số** câu hỏi phỏng vấn.
* **Quỹ thời gian trung bình** - Hướng đến **độ bao quát** và **một chút chiều sâu** về các chủ đề thiết kế hệ thống. Luyện tập bằng cách giải **nhiều** câu hỏi phỏng vấn.
* **Quỹ thời gian dài** - Hướng đến **độ bao quát** và **nhiều chiều sâu hơn** về các chủ đề thiết kế hệ thống. Luyện tập bằng cách giải **hầu hết** các câu hỏi phỏng vấn.

| | Ngắn | Trung bình | Dài |
|---|---|---|---|
| Đọc qua các [chủ đề thiết kế hệ thống](#mục-lục-các-chủ-đề-thiết-kế-hệ-thống) để có hiểu biết tổng quát về cách các hệ thống hoạt động | :+1: | :+1: | :+1: |
| Đọc một vài bài viết trong [Blog kỹ thuật của các công ty](#blog-kỹ-thuật-của-các-công-ty-company-engineering-blogs) mà bạn sắp phỏng vấn | :+1: | :+1: | :+1: |
| Đọc qua một vài [Kiến trúc thực tế](#kiến-trúc-thực-tế-real-world-architectures) | :+1: | :+1: | :+1: |
| Ôn lại [Cách tiếp cận một câu hỏi phỏng vấn thiết kế hệ thống](#cách-tiếp-cận-một-câu-hỏi-phỏng-vấn-thiết-kế-hệ-thống) | :+1: | :+1: | :+1: |
| Luyện giải [Câu hỏi phỏng vấn thiết kế hệ thống kèm lời giải](#câu-hỏi-phỏng-vấn-thiết-kế-hệ-thống-kèm-lời-giải) | Một số | Nhiều | Hầu hết |
| Luyện giải [Câu hỏi phỏng vấn thiết kế hướng đối tượng kèm lời giải](#câu-hỏi-phỏng-vấn-thiết-kế-hướng-đối-tượng-kèm-lời-giải) | Một số | Nhiều | Hầu hết |
| Ôn lại [Các câu hỏi phỏng vấn thiết kế hệ thống bổ sung](#các-câu-hỏi-phỏng-vấn-thiết-kế-hệ-thống-bổ-sung) | Một số | Nhiều | Hầu hết |

## Cách tiếp cận một câu hỏi phỏng vấn thiết kế hệ thống

> Cách giải quyết một câu hỏi phỏng vấn thiết kế hệ thống.

Phỏng vấn thiết kế hệ thống là một **cuộc trò chuyện mở**. Bạn được kỳ vọng là người dẫn dắt nó.

Bạn có thể dùng các bước sau để định hướng cuộc thảo luận. Để củng cố quy trình này, hãy luyện giải phần [Câu hỏi phỏng vấn thiết kế hệ thống kèm lời giải](#câu-hỏi-phỏng-vấn-thiết-kế-hệ-thống-kèm-lời-giải) theo các bước dưới đây.

### Bước 1: Phác thảo các trường hợp sử dụng, ràng buộc và giả định

Thu thập yêu cầu và xác định phạm vi bài toán. Đặt câu hỏi để làm rõ các trường hợp sử dụng (use case) và ràng buộc (constraint). Thảo luận về các giả định.

* Ai sẽ sử dụng hệ thống?
* Họ sẽ sử dụng nó như thế nào?
* Có bao nhiêu người dùng?
* Hệ thống làm gì?
* Đầu vào và đầu ra của hệ thống là gì?
* Chúng ta dự kiến phải xử lý bao nhiêu dữ liệu?
* Chúng ta dự kiến có bao nhiêu request mỗi giây?
* Tỷ lệ đọc/ghi dự kiến là bao nhiêu?

### Bước 2: Tạo thiết kế tổng quan

Phác thảo một thiết kế tổng quan (high level design) với tất cả các thành phần quan trọng.

* Vẽ phác các thành phần chính và các kết nối giữa chúng
* Giải thích, biện luận cho các ý tưởng của bạn

### Bước 3: Thiết kế các thành phần cốt lõi

Đi sâu vào chi tiết của từng thành phần cốt lõi. Ví dụ, nếu bạn được yêu cầu [thiết kế một dịch vụ rút gọn URL](solutions/system_design/pastebin/README.md), hãy thảo luận về:

* Sinh và lưu trữ mã băm (hash) của URL đầy đủ
    * [MD5](solutions/system_design/pastebin/README.md) và [Base62](solutions/system_design/pastebin/README.md)
    * Xung đột băm (hash collision)
    * SQL hay NoSQL
    * Lược đồ cơ sở dữ liệu (database schema)
* Chuyển một URL đã băm thành URL đầy đủ
    * Tra cứu trong cơ sở dữ liệu
* API và thiết kế hướng đối tượng

### Bước 4: Mở rộng thiết kế

Xác định và xử lý các điểm nghẽn (bottleneck) dựa trên các ràng buộc. Ví dụ, bạn có cần những thứ sau để giải quyết các vấn đề về khả năng mở rộng không?

* Bộ cân bằng tải (Load balancer)
* Mở rộng theo chiều ngang (Horizontal scaling)
* Bộ nhớ đệm (Caching)
* Phân mảnh cơ sở dữ liệu (Database sharding)

Thảo luận các giải pháp tiềm năng và sự đánh đổi. Mọi thứ đều là sự đánh đổi. Xử lý các điểm nghẽn bằng [các nguyên lý thiết kế hệ thống có khả năng mở rộng](#mục-lục-các-chủ-đề-thiết-kế-hệ-thống).

### Tính toán ước lượng nhanh (Back-of-the-envelope)

Bạn có thể được yêu cầu ước lượng một số con số bằng tay. Tham khảo [Phụ lục](#phụ-lục-appendix) để có các tài liệu sau:

* [Sử dụng phép tính ước lượng nhanh](http://highscalability.com/blog/2011/1/26/google-pro-tip-use-back-of-the-envelope-calculations-to-choo.html)
* [Bảng lũy thừa của 2](#bảng-lũy-thừa-của-2-powers-of-two-table)
* [Các con số về độ trễ mà mọi lập trình viên nên biết](#các-con-số-về-độ-trễ-mà-mọi-lập-trình-viên-nên-biết)

### Nguồn và đọc thêm

Hãy xem các liên kết sau để hình dung rõ hơn những gì bạn sẽ gặp:

* [Cách vượt qua xuất sắc buổi phỏng vấn thiết kế hệ thống](https://web.archive.org/web/20210505130322/https://www.palantir.com/2011/10/how-to-rock-a-systems-design-interview/ "How to ace a systems design interview")
* [Buổi phỏng vấn thiết kế hệ thống](http://www.hiredintech.com/system-design "The system design interview")
* [Giới thiệu về phỏng vấn kiến trúc và thiết kế hệ thống](https://www.youtube.com/watch?v=ZgdS0EUmn70 "Intro to Architecture and Systems Design Interviews")
* [Mẫu trình bày thiết kế hệ thống](https://leetcode.com/discuss/career/229177/My-System-Design-Template "System design template")

## Câu hỏi phỏng vấn thiết kế hệ thống kèm lời giải

> Các câu hỏi phỏng vấn thiết kế hệ thống phổ biến, kèm phần thảo luận mẫu, mã nguồn và sơ đồ.
>
> Lời giải được liên kết tới nội dung trong thư mục `solutions/`.

| Câu hỏi | |
|---|---|
| Thiết kế Pastebin.com (hoặc Bit.ly) | [Lời giải](solutions/system_design/pastebin/README.md) |
| Thiết kế dòng thời gian (timeline) và tìm kiếm của Twitter (hoặc news feed và tìm kiếm của Facebook) | [Lời giải](solutions/system_design/twitter/README.md) |
| Thiết kế một trình thu thập dữ liệu web (web crawler) | [Lời giải](solutions/system_design/web_crawler/README.md) |
| Thiết kế Mint.com | [Lời giải](solutions/system_design/mint/README.md) |
| Thiết kế cấu trúc dữ liệu cho một mạng xã hội | [Lời giải](solutions/system_design/social_graph/README.md) |
| Thiết kế một kho key-value cho công cụ tìm kiếm | [Lời giải](solutions/system_design/query_cache/README.md) |
| Thiết kế tính năng xếp hạng doanh số theo danh mục của Amazon | [Lời giải](solutions/system_design/sales_rank/README.md) |
| Thiết kế một hệ thống mở rộng đến hàng triệu người dùng trên AWS | [Lời giải](solutions/system_design/scaling_aws/README.md) |
| Thêm một câu hỏi thiết kế hệ thống | [Đóng góp](#đóng-góp) |

### Thiết kế Pastebin.com (hoặc Bit.ly)

[Xem bài tập và lời giải](solutions/system_design/pastebin/README.md)

![Imgur](images/4edXG0T.png)

### Thiết kế dòng thời gian và tìm kiếm của Twitter (hoặc news feed và tìm kiếm của Facebook)

[Xem bài tập và lời giải](solutions/system_design/twitter/README.md)

![Imgur](images/jrUBAF7.png)

### Thiết kế một trình thu thập dữ liệu web (web crawler)

[Xem bài tập và lời giải](solutions/system_design/web_crawler/README.md)

![Imgur](images/bWxPtQA.png)

### Thiết kế Mint.com

[Xem bài tập và lời giải](solutions/system_design/mint/README.md)

![Imgur](images/V5q57vU.png)

### Thiết kế cấu trúc dữ liệu cho một mạng xã hội

[Xem bài tập và lời giải](solutions/system_design/social_graph/README.md)

![Imgur](images/cdCv5g7.png)

### Thiết kế một kho key-value cho công cụ tìm kiếm

[Xem bài tập và lời giải](solutions/system_design/query_cache/README.md)

![Imgur](images/4j99mhe.png)

### Thiết kế tính năng xếp hạng doanh số theo danh mục của Amazon

[Xem bài tập và lời giải](solutions/system_design/sales_rank/README.md)

![Imgur](images/MzExP06.png)

### Thiết kế một hệ thống mở rộng đến hàng triệu người dùng trên AWS

[Xem bài tập và lời giải](solutions/system_design/scaling_aws/README.md)

![Imgur](images/jj3A5N8.png)

## Câu hỏi phỏng vấn thiết kế hướng đối tượng kèm lời giải

> Các câu hỏi phỏng vấn thiết kế hướng đối tượng phổ biến, kèm phần thảo luận mẫu, mã nguồn và sơ đồ.
>
> Lời giải được liên kết tới nội dung trong thư mục `solutions/`.

>**Lưu ý: Phần này đang được phát triển**

| Câu hỏi | |
|---|---|
| Thiết kế một hash map | [Lời giải](solutions/object_oriented_design/hash_table/hash_map.ipynb)  |
| Thiết kế một bộ nhớ đệm LRU (least recently used - ít được dùng gần đây nhất) | [Lời giải](solutions/object_oriented_design/lru_cache/lru_cache.ipynb)  |
| Thiết kế một tổng đài (call center) | [Lời giải](solutions/object_oriented_design/call_center/call_center.ipynb)  |
| Thiết kế một bộ bài | [Lời giải](solutions/object_oriented_design/deck_of_cards/deck_of_cards.ipynb)  |
| Thiết kế một bãi đỗ xe | [Lời giải](solutions/object_oriented_design/parking_lot/parking_lot.ipynb)  |
| Thiết kế một máy chủ chat | [Lời giải](solutions/object_oriented_design/online_chat/online_chat.ipynb)  |
| Thiết kế một mảng vòng (circular array) | [Đóng góp](#đóng-góp)  |
| Thêm một câu hỏi thiết kế hướng đối tượng | [Đóng góp](#đóng-góp) |

*Lưu ý của bản dịch: bài "Thiết kế một mảng vòng" chưa có lời giải trong bản gốc; bản dịch giữ nguyên trạng thái này.*

## Các chủ đề thiết kế hệ thống: bắt đầu từ đây

Bạn mới làm quen với thiết kế hệ thống?

Trước tiên, bạn cần hiểu cơ bản về các nguyên lý phổ biến: chúng là gì, được sử dụng như thế nào, cùng ưu và nhược điểm của chúng.

### Bước 1: Xem bài giảng video về khả năng mở rộng

[Bài giảng về khả năng mở rộng (Scalability) tại Harvard](https://www.youtube.com/watch?v=-W9F__D3oY4)

* Các chủ đề được đề cập:
    * Mở rộng theo chiều dọc (Vertical scaling)
    * Mở rộng theo chiều ngang (Horizontal scaling)
    * Bộ nhớ đệm (Caching)
    * Cân bằng tải (Load balancing)
    * Nhân bản cơ sở dữ liệu (Database replication)
    * Phân vùng cơ sở dữ liệu (Database partitioning)

### Bước 2: Đọc bài viết về khả năng mở rộng

[Khả năng mở rộng (loạt bài Scalability for Dummies)](https://web.archive.org/web/20221030091841/http://www.lecloud.net/tagged/scalability/chrono "Scalability")

* Các chủ đề được đề cập:
    * [Nhân bản máy chủ (Clones)](https://web.archive.org/web/20220530193911/https://www.lecloud.net/post/7295452622/scalability-for-dummies-part-1-clones)
    * [Cơ sở dữ liệu (Databases)](https://web.archive.org/web/20220602114024/https://www.lecloud.net/post/7994751381/scalability-for-dummies-part-2-database)
    * [Bộ nhớ đệm (Caches)](https://web.archive.org/web/20230126233752/https://www.lecloud.net/post/9246290032/scalability-for-dummies-part-3-cache)
    * [Xử lý bất đồng bộ (Asynchronism)](https://web.archive.org/web/20220926171507/https://www.lecloud.net/post/9699762917/scalability-for-dummies-part-4-asynchronism)

### Các bước tiếp theo

Tiếp theo, chúng ta sẽ xem xét các sự đánh đổi ở mức tổng quan:

* **Hiệu năng (Performance)** và **khả năng mở rộng (Scalability)**
* **Độ trễ (Latency)** và **thông lượng (Throughput)**
* **Tính sẵn sàng (Availability)** và **tính nhất quán (Consistency)**

Hãy luôn nhớ rằng **mọi thứ đều là sự đánh đổi**.

Sau đó, chúng ta sẽ đi sâu vào các chủ đề cụ thể hơn như DNS, CDN và bộ cân bằng tải.

## Hiệu năng và khả năng mở rộng (Performance vs scalability)

Một dịch vụ được coi là **có khả năng mở rộng (scalable)** nếu **hiệu năng (performance)** của nó tăng lên tương ứng với lượng tài nguyên được bổ sung. Thông thường, tăng hiệu năng nghĩa là phục vụ được nhiều đơn vị công việc hơn, nhưng cũng có thể là xử lý được những đơn vị công việc lớn hơn, chẳng hạn khi tập dữ liệu tăng lên.<sup><a href=http://www.allthingsdistributed.com/2006/03/a_word_on_scalability.html>1</a></sup>

Một cách khác để nhìn nhận hiệu năng và khả năng mở rộng:

* Nếu bạn gặp vấn đề về **hiệu năng**, hệ thống của bạn chậm ngay cả với một người dùng.
* Nếu bạn gặp vấn đề về **khả năng mở rộng**, hệ thống của bạn nhanh với một người dùng nhưng chậm khi chịu tải lớn.

### Nguồn và đọc thêm

* [Đôi lời về khả năng mở rộng](http://www.allthingsdistributed.com/2006/03/a_word_on_scalability.html "A word on scalability")
* [Khả năng mở rộng, tính sẵn sàng, tính ổn định và các mô hình](http://www.slideshare.net/jboner/scalability-availability-stability-patterns/ "Scalability, availability, stability, patterns")

## Độ trễ và thông lượng (Latency vs throughput)

**Độ trễ (Latency)** là thời gian cần để thực hiện một hành động hoặc tạo ra một kết quả.

**Thông lượng (Throughput)** là số lượng hành động hoặc kết quả như vậy trên một đơn vị thời gian.

Nhìn chung, bạn nên hướng tới **thông lượng tối đa** với **độ trễ chấp nhận được**.

### Nguồn và đọc thêm

* [Hiểu về độ trễ và thông lượng](https://community.cadence.com/cadence_blogs_8/b/fv/posts/understanding-latency-vs-throughput "Understanding latency vs throughput")

## Tính sẵn sàng và tính nhất quán (Availability vs consistency)

### Định lý CAP

<p align="center">
  <img src="images/bgLMI2u.png">
  <br/>
  <i><a href="https://robertgreiner.com/cap-theorem-revisited" title="CAP theorem revisited">Nguồn: Nhìn lại định lý CAP</a></i>
</p>

*Chú thích hình (tiếng Việt): ba thuộc tính C (Consistency - tính nhất quán), A (Availability - tính sẵn sàng) và P (Partition tolerance - khả năng chịu phân vùng); một hệ thống phân tán chỉ có thể đảm bảo đồng thời hai trong ba thuộc tính.*

Trong một hệ thống máy tính phân tán, bạn chỉ có thể hỗ trợ hai trong số các đảm bảo sau:

* **Tính nhất quán (Consistency)** - Mọi thao tác đọc đều nhận được dữ liệu ghi gần nhất hoặc một lỗi
* **Tính sẵn sàng (Availability)** - Mọi request đều nhận được phản hồi, nhưng không đảm bảo phản hồi đó chứa phiên bản mới nhất của thông tin
* **Khả năng chịu phân vùng (Partition Tolerance)** - Hệ thống tiếp tục hoạt động bất chấp việc bị phân vùng tùy ý do lỗi mạng

*Mạng không bao giờ hoàn toàn đáng tin cậy, vì vậy bạn cần hỗ trợ khả năng chịu phân vùng. Bạn sẽ phải đưa ra sự đánh đổi trong phần mềm giữa tính nhất quán và tính sẵn sàng.*

#### CP - tính nhất quán và khả năng chịu phân vùng

Việc chờ phản hồi từ node bị phân vùng có thể dẫn đến lỗi hết thời gian chờ (timeout). CP là lựa chọn tốt nếu nhu cầu nghiệp vụ của bạn đòi hỏi các thao tác đọc và ghi nguyên tử (atomic).

#### AP - tính sẵn sàng và khả năng chịu phân vùng

Phản hồi trả về phiên bản dữ liệu sẵn có nhất trên bất kỳ node nào, và có thể không phải là phiên bản mới nhất. Các thao tác ghi có thể mất một khoảng thời gian để lan truyền khi tình trạng phân vùng được khắc phục.

AP là lựa chọn tốt nếu nghiệp vụ chấp nhận [tính nhất quán cuối cùng (eventual consistency)](#nhất-quán-cuối-cùng-eventual-consistency) hoặc khi hệ thống cần tiếp tục hoạt động bất chấp các lỗi bên ngoài.

### Nguồn và đọc thêm

* [Nhìn lại định lý CAP](https://robertgreiner.com/cap-theorem-revisited/ "CAP theorem revisited")
* [Giới thiệu định lý CAP bằng ngôn ngữ dễ hiểu](http://ksat.me/a-plain-english-introduction-to-cap-theorem "A plain english introduction to CAP theorem")
* [Hỏi đáp về CAP](https://github.com/henryr/cap-faq "CAP FAQ")
* [Định lý CAP](https://www.youtube.com/watch?v=k-Yaq8AHlFA "The CAP theorem")

## Các mô hình nhất quán (Consistency patterns)

Khi có nhiều bản sao của cùng một dữ liệu, chúng ta phải lựa chọn cách đồng bộ hóa chúng để các client có một góc nhìn nhất quán về dữ liệu. Hãy nhớ lại định nghĩa tính nhất quán trong [định lý CAP](#định-lý-cap) - Mọi thao tác đọc đều nhận được dữ liệu ghi gần nhất hoặc một lỗi.

### Nhất quán yếu (Weak consistency)

Sau một thao tác ghi, các thao tác đọc có thể thấy hoặc không thấy dữ liệu đó. Hệ thống áp dụng cách tiếp cận "cố gắng hết mức" (best effort).

Cách tiếp cận này thấy ở các hệ thống như memcached. Nhất quán yếu phù hợp với các trường hợp sử dụng thời gian thực như VoIP, gọi video và game nhiều người chơi thời gian thực. Ví dụ, nếu bạn đang gọi điện thoại và bị mất sóng vài giây, khi kết nối lại bạn sẽ không nghe được những gì đã nói trong lúc mất kết nối.

### Nhất quán cuối cùng (Eventual consistency)

Sau một thao tác ghi, các thao tác đọc cuối cùng sẽ thấy dữ liệu đó (thường trong vòng vài mili giây). Dữ liệu được nhân bản bất đồng bộ (asynchronously).

Cách tiếp cận này thấy ở các hệ thống như DNS và email. Nhất quán cuối cùng phù hợp với các hệ thống có tính sẵn sàng cao.

### Nhất quán mạnh (Strong consistency)

Sau một thao tác ghi, các thao tác đọc sẽ thấy dữ liệu đó. Dữ liệu được nhân bản đồng bộ (synchronously).

Cách tiếp cận này thấy ở các hệ thống file và các RDBMS. Nhất quán mạnh phù hợp với các hệ thống cần giao dịch (transaction).

### Nguồn và đọc thêm

* [Giao dịch xuyên trung tâm dữ liệu](http://snarfed.org/transactions_across_datacenters_io.html "Transactions across data centers")

## Các mô hình đảm bảo tính sẵn sàng (Availability patterns)

Có hai mô hình bổ trợ cho nhau để hỗ trợ tính sẵn sàng cao: **chuyển đổi dự phòng (fail-over)** và **nhân bản (replication)**.

### Chuyển đổi dự phòng (Fail-over)

#### Chủ động - bị động (Active-passive)

Với fail-over chủ động - bị động, tín hiệu nhịp tim (heartbeat) được gửi qua lại giữa máy chủ chủ động (active) và máy chủ bị động (passive) đang ở chế độ chờ. Nếu heartbeat bị gián đoạn, máy chủ bị động sẽ tiếp quản địa chỉ IP của máy chủ chủ động và tiếp tục cung cấp dịch vụ.

Thời gian ngừng hoạt động (downtime) dài hay ngắn phụ thuộc vào việc máy chủ bị động đang chạy ở chế độ chờ "nóng" (hot standby) hay cần khởi động từ chế độ chờ "lạnh" (cold standby). Chỉ có máy chủ chủ động xử lý lưu lượng (traffic).

Failover chủ động - bị động cũng có thể được gọi là failover master-slave.

#### Chủ động - chủ động (Active-active)

Ở chế độ chủ động - chủ động, cả hai máy chủ đều xử lý lưu lượng, chia đều tải giữa chúng.

Nếu các máy chủ phục vụ công khai (public-facing), DNS cần biết địa chỉ IP công khai của cả hai máy chủ. Nếu các máy chủ phục vụ nội bộ (internal-facing), logic ứng dụng cần biết về cả hai máy chủ.

Failover chủ động - chủ động cũng có thể được gọi là failover master-master.

### Nhược điểm: failover

* Fail-over đòi hỏi thêm phần cứng và làm tăng độ phức tạp.
* Có khả năng mất dữ liệu nếu hệ thống chủ động gặp sự cố trước khi dữ liệu mới ghi kịp được nhân bản sang hệ thống bị động.

### Nhân bản (Replication)

#### Master-slave và master-master

Chủ đề này được thảo luận kỹ hơn trong phần [Cơ sở dữ liệu](#cơ-sở-dữ-liệu-database):

* [Nhân bản master-slave](#nhân-bản-master-slave-master-slave-replication)
* [Nhân bản master-master](#nhân-bản-master-master-master-master-replication)

### Tính sẵn sàng qua các con số

Tính sẵn sàng thường được định lượng bằng thời gian hoạt động (uptime) (hoặc thời gian ngừng hoạt động - downtime) dưới dạng phần trăm thời gian dịch vụ khả dụng. Tính sẵn sàng thường được đo bằng số lượng chữ số 9 -- một dịch vụ có tính sẵn sàng 99,99% được mô tả là có "bốn số 9".

#### Tính sẵn sàng 99,9% - ba số 9

| Khoảng thời gian            | Downtime chấp nhận được |
|-----------------------------|-------------------------|
| Downtime mỗi năm            | 8h 45min 57s            |
| Downtime mỗi tháng          | 43m 49.7s               |
| Downtime mỗi tuần           | 10m 4.8s                |
| Downtime mỗi ngày           | 1m 26.4s                |

#### Tính sẵn sàng 99,99% - bốn số 9

| Khoảng thời gian            | Downtime chấp nhận được |
|-----------------------------|-------------------------|
| Downtime mỗi năm            | 52min 35.7s             |
| Downtime mỗi tháng          | 4m 23s                  |
| Downtime mỗi tuần           | 1m 5s                   |
| Downtime mỗi ngày           | 8.6s                    |

#### Tính sẵn sàng khi song song và khi nối tiếp

Nếu một dịch vụ gồm nhiều thành phần có thể gặp sự cố, tính sẵn sàng tổng thể của dịch vụ phụ thuộc vào việc các thành phần được sắp xếp nối tiếp hay song song.

###### Nối tiếp (In sequence)

Tính sẵn sàng tổng thể giảm xuống khi hai thành phần có tính sẵn sàng < 100% được mắc nối tiếp:

```
Availability (Total) = Availability (Foo) * Availability (Bar)
```

Nếu cả `Foo` và `Bar` đều có tính sẵn sàng 99,9%, tính sẵn sàng tổng của chúng khi nối tiếp sẽ là 99,8%.

###### Song song (In parallel)

Tính sẵn sàng tổng thể tăng lên khi hai thành phần có tính sẵn sàng < 100% được mắc song song:

```
Availability (Total) = 1 - (1 - Availability (Foo)) * (1 - Availability (Bar))
```

Nếu cả `Foo` và `Bar` đều có tính sẵn sàng 99,9%, tính sẵn sàng tổng của chúng khi song song sẽ là 99,9999%.

## Hệ thống tên miền (Domain name system - DNS)

<p align="center">
  <img src="images/IOyLj4i.jpg">
  <br/>
  <i><a href=http://www.slideshare.net/srikrupa5/dns-security-presentation-issa title="DNS security presentation">Nguồn: Bài trình bày về bảo mật DNS</a></i>
</p>

Hệ thống tên miền (Domain Name System - DNS) chuyển đổi một tên miền như www.example.com thành một địa chỉ IP.

DNS có cấu trúc phân cấp, với một vài máy chủ có thẩm quyền (authoritative server) ở cấp cao nhất. Router hoặc nhà cung cấp dịch vụ Internet (ISP) của bạn cung cấp thông tin về (các) máy chủ DNS cần liên hệ khi tra cứu. Các máy chủ DNS cấp thấp hơn lưu cache các ánh xạ, và những ánh xạ này có thể trở nên lỗi thời do độ trễ lan truyền DNS. Kết quả DNS cũng có thể được trình duyệt hoặc hệ điều hành lưu cache trong một khoảng thời gian nhất định, được xác định bởi [thời gian sống (time to live - TTL)](https://en.wikipedia.org/wiki/Time_to_live).

* **Bản ghi NS (name server)** - Chỉ định các máy chủ DNS cho domain/subdomain của bạn.
* **Bản ghi MX (mail exchange)** - Chỉ định các máy chủ mail để nhận thư.
* **Bản ghi A (address)** - Trỏ một tên tới một địa chỉ IP.
* **CNAME (canonical)** - Trỏ một tên tới một tên khác hoặc `CNAME` (example.com tới www.example.com) hoặc tới một bản ghi `A`.

Các dịch vụ như [CloudFlare](https://www.cloudflare.com/dns/) và [Route 53](https://aws.amazon.com/route53/) cung cấp dịch vụ DNS được quản lý (managed DNS). Một số dịch vụ DNS có thể định tuyến lưu lượng bằng nhiều phương pháp:

* [Weighted round robin (xoay vòng có trọng số)](https://www.jscape.com/blog/load-balancing-algorithms)
    * Ngăn lưu lượng đi tới các máy chủ đang bảo trì
    * Cân bằng giữa các cụm (cluster) có kích thước khác nhau
    * Kiểm thử A/B
* [Dựa trên độ trễ (Latency-based)](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-latency.html)
* [Dựa trên vị trí địa lý (Geolocation-based)](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geo.html)

### Nhược điểm: DNS

* Truy cập máy chủ DNS gây ra một độ trễ nhỏ, dù đã được giảm thiểu nhờ cơ chế cache mô tả ở trên.
* Việc quản lý máy chủ DNS có thể phức tạp và thường do [chính phủ, các ISP và các công ty lớn](http://superuser.com/questions/472695/who-controls-the-dns-servers/472729) đảm nhận.
* Các dịch vụ DNS gần đây đã trở thành mục tiêu của [tấn công DDoS](http://dyn.com/blog/dyn-analysis-summary-of-friday-october-21-attack/), khiến người dùng không thể truy cập các website như Twitter nếu không biết (các) địa chỉ IP của Twitter.

### Nguồn và đọc thêm

* [Kiến trúc DNS](https://technet.microsoft.com/en-us/library/dd197427(v=ws.10 "DNS architecture").aspx)
* [Wikipedia](https://en.wikipedia.org/wiki/Domain_Name_System)
* [Các bài viết về DNS](https://support.dnsimple.com/categories/dns/ "DNS articles")

## Mạng phân phối nội dung (Content delivery network - CDN)

<p align="center">
  <img src="images/h9TAuGI.jpg">
  <br/>
  <i><a href=https://www.creative-artworks.eu/why-use-a-content-delivery-network-cdn/ title="Why use a CDN">Nguồn: Vì sao nên dùng CDN</a></i>
</p>

Mạng phân phối nội dung (content delivery network - CDN) là một mạng lưới các máy chủ proxy phân tán trên toàn cầu, phục vụ nội dung từ những vị trí gần người dùng hơn. Thông thường, các file tĩnh như HTML/CSS/JS, ảnh và video được phục vụ từ CDN, mặc dù một số CDN như CloudFront của Amazon có hỗ trợ nội dung động. Quá trình phân giải DNS của website sẽ cho client biết cần liên hệ với máy chủ nào.

Phục vụ nội dung từ CDN có thể cải thiện đáng kể hiệu năng theo hai cách:

* Người dùng nhận nội dung từ các trung tâm dữ liệu gần họ
* Máy chủ của bạn không phải phục vụ những request mà CDN đã đáp ứng

### Push CDN

Push CDN nhận nội dung mới mỗi khi có thay đổi trên máy chủ của bạn. Bạn chịu hoàn toàn trách nhiệm cung cấp nội dung, tải trực tiếp lên CDN và viết lại URL để trỏ tới CDN. Bạn có thể cấu hình khi nào nội dung hết hạn và khi nào được cập nhật. Nội dung chỉ được tải lên khi mới hoặc có thay đổi, giúp giảm thiểu lưu lượng nhưng tối đa hóa dung lượng lưu trữ.

Các website có lưu lượng nhỏ hoặc có nội dung ít được cập nhật hoạt động tốt với push CDN. Nội dung được đặt lên CDN một lần, thay vì phải kéo lại theo định kỳ.

### Pull CDN

Pull CDN lấy nội dung mới từ máy chủ của bạn khi người dùng đầu tiên yêu cầu nội dung đó. Bạn để nội dung trên máy chủ của mình và viết lại URL để trỏ tới CDN. Điều này khiến request đầu tiên chậm hơn cho đến khi nội dung được lưu cache trên CDN.

[Thời gian sống (time-to-live - TTL)](https://en.wikipedia.org/wiki/Time_to_live) xác định nội dung được lưu cache trong bao lâu. Pull CDN giúp giảm thiểu không gian lưu trữ trên CDN, nhưng có thể tạo ra lưu lượng dư thừa nếu các file hết hạn và bị kéo lại trước khi chúng thực sự thay đổi.

Các website có lưu lượng lớn hoạt động tốt với pull CDN, vì lưu lượng được phân bổ đều hơn và chỉ những nội dung được yêu cầu gần đây mới còn nằm trên CDN.

### Nhược điểm: CDN

* Chi phí CDN có thể đáng kể tùy theo lưu lượng, tuy nhiên cần cân nhắc so với các chi phí phát sinh nếu không sử dụng CDN.
* Nội dung có thể bị lỗi thời nếu được cập nhật trước khi TTL hết hạn.
* CDN yêu cầu thay đổi URL của nội dung tĩnh để trỏ tới CDN.

### Nguồn và đọc thêm

* [Phân phối nội dung phân tán toàn cầu](https://figshare.com/articles/Globally_distributed_content_delivery/6605972 "Globally distributed content delivery")
* [Sự khác nhau giữa push CDN và pull CDN](https://www.geeksforgeeks.org/system-design/pull-cdn-vs-push-cdn/ "The differences between push and pull CDNs")
* [Wikipedia](https://en.wikipedia.org/wiki/Content_delivery_network)

## Bộ cân bằng tải (Load balancer)

<p align="center">
  <img src="images/h81n9iK.png">
  <br/>
  <i><a href=http://horicky.blogspot.com/2010/10/scalable-system-design-patterns.html title="Scalable system design patterns">Nguồn: Các mô hình thiết kế hệ thống có khả năng mở rộng</a></i>
</p>

Bộ cân bằng tải (load balancer) phân phối các request đến từ client tới các tài nguyên tính toán như máy chủ ứng dụng và cơ sở dữ liệu. Trong mỗi trường hợp, bộ cân bằng tải trả phản hồi từ tài nguyên tính toán về đúng client tương ứng. Bộ cân bằng tải hiệu quả trong việc:

* Ngăn request đi tới các máy chủ không khỏe mạnh (unhealthy)
* Ngăn tình trạng quá tải tài nguyên
* Giúp loại bỏ điểm lỗi đơn (single point of failure)

Bộ cân bằng tải có thể được triển khai bằng phần cứng (đắt tiền) hoặc bằng phần mềm như HAProxy.

Các lợi ích bổ sung gồm:

* **Kết thúc SSL (SSL termination)** - Giải mã các request đến và mã hóa phản hồi của máy chủ, để các máy chủ backend không phải thực hiện những thao tác có thể tốn kém này
    * Loại bỏ nhu cầu cài đặt [chứng chỉ X.509](https://en.wikipedia.org/wiki/X.509) trên từng máy chủ
* **Duy trì phiên (Session persistence)** - Cấp cookie và định tuyến các request của một client cụ thể tới cùng một instance nếu ứng dụng web không tự theo dõi phiên (session)

Để phòng tránh sự cố, người ta thường thiết lập nhiều bộ cân bằng tải, ở chế độ [chủ động - bị động](#chủ-động---bị-động-active-passive) hoặc [chủ động - chủ động](#chủ-động---chủ-động-active-active).

Bộ cân bằng tải có thể định tuyến lưu lượng dựa trên nhiều tiêu chí, bao gồm:

* Ngẫu nhiên (Random)
* Ít tải nhất (Least loaded)
* Session/cookie
* [Xoay vòng (round robin) hoặc xoay vòng có trọng số (weighted round robin)](https://www.g33kinfo.com/info/round-robin-vs-weighted-round-robin-lb)
* [Tầng 4 (Layer 4)](#cân-bằng-tải-tầng-4-layer-4-load-balancing)
* [Tầng 7 (Layer 7)](#cân-bằng-tải-tầng-7-layer-7-load-balancing)

### Cân bằng tải tầng 4 (Layer 4 load balancing)

Bộ cân bằng tải tầng 4 xem xét thông tin ở [tầng giao vận (transport layer)](#giao-tiếp-communication) để quyết định cách phân phối request. Thông thường, việc này liên quan đến địa chỉ IP nguồn, IP đích và các cổng (port) trong header, chứ không xét nội dung của gói tin. Bộ cân bằng tải tầng 4 chuyển tiếp các gói tin mạng đến và đi từ máy chủ upstream, thực hiện [chuyển đổi địa chỉ mạng (Network Address Translation - NAT)](https://web.archive.org/web/20240117134735/https://www.nginx.com/resources/glossary/layer-4-load-balancing/).

### Cân bằng tải tầng 7 (Layer 7 load balancing)

Bộ cân bằng tải tầng 7 xem xét [tầng ứng dụng (application layer)](#giao-tiếp-communication) để quyết định cách phân phối request. Việc này có thể liên quan đến nội dung của header, thông điệp và cookie. Bộ cân bằng tải tầng 7 kết thúc (terminate) lưu lượng mạng, đọc thông điệp, đưa ra quyết định cân bằng tải, rồi mở một kết nối tới máy chủ được chọn. Ví dụ, một bộ cân bằng tải tầng 7 có thể chuyển lưu lượng video tới các máy chủ lưu trữ video, đồng thời chuyển lưu lượng thanh toán nhạy cảm của người dùng tới các máy chủ đã được tăng cường bảo mật.

Đổi lại sự kém linh hoạt, cân bằng tải tầng 4 cần ít thời gian và tài nguyên tính toán hơn so với tầng 7, mặc dù ảnh hưởng về hiệu năng có thể không đáng kể trên phần cứng phổ thông hiện đại.

### Mở rộng theo chiều ngang (Horizontal scaling)

Bộ cân bằng tải cũng có thể hỗ trợ mở rộng theo chiều ngang, giúp cải thiện hiệu năng và tính sẵn sàng. Mở rộng ra (scale out) bằng các máy phổ thông (commodity machine) hiệu quả hơn về chi phí và mang lại tính sẵn sàng cao hơn so với việc nâng cấp (scale up) một máy chủ duy nhất lên phần cứng đắt tiền hơn, cách làm được gọi là **Mở rộng theo chiều dọc (Vertical Scaling)**. Tuyển dụng nhân sự làm việc với phần cứng phổ thông cũng dễ dàng hơn so với các hệ thống doanh nghiệp chuyên dụng.

#### Nhược điểm: mở rộng theo chiều ngang

* Mở rộng theo chiều ngang làm tăng độ phức tạp và đòi hỏi nhân bản (clone) máy chủ
    * Các máy chủ nên là phi trạng thái (stateless): chúng không nên chứa bất kỳ dữ liệu nào liên quan đến người dùng như session hay ảnh đại diện
    * Session có thể được lưu trong một kho dữ liệu tập trung như [cơ sở dữ liệu](#cơ-sở-dữ-liệu-database) (SQL, NoSQL) hoặc một [bộ nhớ đệm](#bộ-nhớ-đệm-cache) bền vững (Redis, Memcached)
* Các máy chủ downstream như cache và cơ sở dữ liệu cần xử lý nhiều kết nối đồng thời hơn khi các máy chủ upstream được mở rộng ra

### Nhược điểm: bộ cân bằng tải

* Bộ cân bằng tải có thể trở thành điểm nghẽn hiệu năng nếu nó không có đủ tài nguyên hoặc không được cấu hình đúng.
* Việc đưa vào một bộ cân bằng tải để giúp loại bỏ điểm lỗi đơn sẽ làm tăng độ phức tạp.
* Một bộ cân bằng tải duy nhất chính là một điểm lỗi đơn, còn cấu hình nhiều bộ cân bằng tải lại càng làm tăng độ phức tạp.

### Nguồn và đọc thêm

* [Kiến trúc NGINX](https://www.nginx.com/blog/inside-nginx-how-we-designed-for-performance-scale/ "NGINX architecture")
* [Hướng dẫn kiến trúc HAProxy](http://www.haproxy.org/download/1.2/doc/architecture.txt "HAProxy architecture guide")
* [Khả năng mở rộng (loạt bài Scalability for Dummies)](https://web.archive.org/web/20220530193911/https://www.lecloud.net/post/7295452622/scalability-for-dummies-part-1-clones "Scalability")
* [Wikipedia](https://en.wikipedia.org/wiki/Load_balancing_(computing))
* [Cân bằng tải tầng 4](https://www.nginx.com/resources/glossary/layer-4-load-balancing/ "Layer 4 load balancing")
* [Cân bằng tải tầng 7](https://www.nginx.com/resources/glossary/layer-7-load-balancing/ "Layer 7 load balancing")
* [Cấu hình listener của ELB](http://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-listener-config.html "ELB listener config")

## Reverse proxy (máy chủ web)

<p align="center">
  <img src="images/n41Azff.png">
  <br/>
  <i><a href=https://upload.wikimedia.org/wikipedia/commons/6/67/Reverse_proxy_h2g2bob.svg>Nguồn: Wikipedia</a></i>
  <br/>
</p>

Reverse proxy (proxy ngược) là một máy chủ web tập trung hóa các dịch vụ nội bộ và cung cấp giao diện thống nhất ra bên ngoài. Request từ client được chuyển tiếp tới một máy chủ có thể đáp ứng nó, sau đó reverse proxy trả phản hồi của máy chủ đó về cho client.

Các lợi ích bổ sung gồm:

* **Tăng cường bảo mật** - Ẩn thông tin về các máy chủ backend, đưa IP vào danh sách đen (blacklist), giới hạn số lượng kết nối trên mỗi client
* **Tăng khả năng mở rộng và tính linh hoạt** - Client chỉ thấy IP của reverse proxy, cho phép bạn mở rộng số máy chủ hoặc thay đổi cấu hình của chúng
* **Kết thúc SSL (SSL termination)** - Giải mã các request đến và mã hóa phản hồi của máy chủ, để các máy chủ backend không phải thực hiện những thao tác có thể tốn kém này
    * Loại bỏ nhu cầu cài đặt [chứng chỉ X.509](https://en.wikipedia.org/wiki/X.509) trên từng máy chủ
* **Nén (Compression)** - Nén phản hồi của máy chủ
* **Bộ nhớ đệm (Caching)** - Trả về phản hồi cho các request đã được cache
* **Nội dung tĩnh (Static content)** - Phục vụ trực tiếp nội dung tĩnh
    * HTML/CSS/JS
    * Ảnh
    * Video
    * v.v.

### Bộ cân bằng tải và reverse proxy

* Triển khai bộ cân bằng tải hữu ích khi bạn có nhiều máy chủ. Thông thường, bộ cân bằng tải định tuyến lưu lượng tới một tập các máy chủ thực hiện cùng một chức năng.
* Reverse proxy có thể hữu ích ngay cả khi chỉ có một máy chủ web hoặc máy chủ ứng dụng, mang lại các lợi ích đã mô tả ở phần trước.
* Các giải pháp như NGINX và HAProxy có thể hỗ trợ cả reverse proxy tầng 7 lẫn cân bằng tải.

### Nhược điểm: reverse proxy

* Việc đưa vào reverse proxy làm tăng độ phức tạp.
* Một reverse proxy duy nhất là một điểm lỗi đơn, còn cấu hình nhiều reverse proxy (tức là một cơ chế [failover](https://en.wikipedia.org/wiki/Failover)) lại càng làm tăng độ phức tạp.

### Nguồn và đọc thêm

* [Reverse proxy và bộ cân bằng tải](https://www.nginx.com/resources/glossary/reverse-proxy-vs-load-balancer/ "Reverse proxy vs load balancer")
* [Kiến trúc NGINX](https://www.nginx.com/blog/inside-nginx-how-we-designed-for-performance-scale/ "NGINX architecture")
* [Hướng dẫn kiến trúc HAProxy](http://www.haproxy.org/download/1.2/doc/architecture.txt "HAProxy architecture guide")
* [Wikipedia](https://en.wikipedia.org/wiki/Reverse_proxy)

## Tầng ứng dụng (Application layer)

<p align="center">
  <img src="images/yB5SYwm.png">
  <br/>
  <i><a href=http://lethain.com/introduction-to-architecting-systems-for-scale/#platform_layer title="Intro to architecting systems for scale">Nguồn: Nhập môn kiến trúc hệ thống quy mô lớn</a></i>
</p>

Tách tầng web khỏi tầng ứng dụng (còn gọi là tầng nền tảng - platform layer) cho phép bạn mở rộng và cấu hình hai tầng này một cách độc lập. Thêm một API mới đồng nghĩa với việc thêm máy chủ ứng dụng mà không nhất thiết phải thêm máy chủ web. **Nguyên lý đơn trách nhiệm (single responsibility principle)** ủng hộ các dịch vụ nhỏ và tự chủ, phối hợp làm việc với nhau. Các nhóm nhỏ với các dịch vụ nhỏ có thể lên kế hoạch mạnh dạn hơn cho việc tăng trưởng nhanh.

Các worker ở tầng ứng dụng cũng giúp hiện thực hóa [xử lý bất đồng bộ](#xử-lý-bất-đồng-bộ-asynchronism).

### Microservices

Liên quan đến chủ đề này là [microservices](https://en.wikipedia.org/wiki/Microservices), có thể được mô tả là một bộ các dịch vụ nhỏ, dạng mô-đun, có thể triển khai độc lập. Mỗi dịch vụ chạy một tiến trình riêng và giao tiếp thông qua một cơ chế gọn nhẹ, được định nghĩa rõ ràng để phục vụ một mục tiêu nghiệp vụ. <sup><a href=https://smartbear.com/learn/api-design/what-are-microservices>1</a></sup>

Ví dụ, Pinterest có thể có các microservice sau: hồ sơ người dùng, người theo dõi, bảng tin (feed), tìm kiếm, tải ảnh lên, v.v.

### Khám phá dịch vụ (Service Discovery)

Các hệ thống như [Consul](https://www.consul.io/docs/index.html), [Etcd](https://coreos.com/etcd/docs/latest) và [Zookeeper](http://www.slideshare.net/sauravhaloi/introduction-to-apache-zookeeper) có thể giúp các dịch vụ tìm thấy nhau bằng cách theo dõi các tên, địa chỉ và cổng đã được đăng ký. [Kiểm tra sức khỏe (health check)](https://www.consul.io/intro/getting-started/checks.html) giúp xác minh tính toàn vẹn của dịch vụ và thường được thực hiện qua một endpoint [HTTP](#giao-thức-truyền-tải-siêu-văn-bản-hypertext-transfer-protocol---http). Cả Consul và Etcd đều có sẵn một [kho key-value](#kho-key-value-key-value-store) tích hợp, hữu ích cho việc lưu các giá trị cấu hình và dữ liệu dùng chung khác.

### Nhược điểm: tầng ứng dụng

* Thêm một tầng ứng dụng với các dịch vụ liên kết lỏng (loosely coupled) đòi hỏi một cách tiếp cận khác về mặt kiến trúc, vận hành và quy trình (so với một hệ thống nguyên khối - monolithic).
* Microservices có thể làm tăng độ phức tạp trong triển khai và vận hành.

### Nguồn và đọc thêm

* [Nhập môn kiến trúc hệ thống quy mô lớn](http://lethain.com/introduction-to-architecting-systems-for-scale "Intro to architecting systems for scale")
* [Chinh phục phỏng vấn thiết kế hệ thống](http://www.puncsky.com/blog/2016-02-13-crack-the-system-design-interview "Crack the system design interview")
* [Kiến trúc hướng dịch vụ (SOA)](https://en.wikipedia.org/wiki/Service-oriented_architecture "Service oriented architecture")
* [Giới thiệu về Zookeeper](http://www.slideshare.net/sauravhaloi/introduction-to-apache-zookeeper "Introduction to Zookeeper")
* [Những điều bạn cần biết khi xây dựng microservices](https://cloudncode.wordpress.com/2016/07/22/msa-getting-started/ "Here's what you need to know about building microservices")

## Cơ sở dữ liệu (Database)

<p align="center">
  <img src="images/Xkm5CXz.png">
  <br/>
  <i><a href=https://www.youtube.com/watch?v=kKjm4ehYiMs title="Scaling up to your first 10 million users">Nguồn: Mở rộng tới 10 triệu người dùng đầu tiên</a></i>
</p>

### Hệ quản trị cơ sở dữ liệu quan hệ (Relational database management system - RDBMS)

Một cơ sở dữ liệu quan hệ như SQL là tập hợp các mục dữ liệu được tổ chức thành các bảng.

**ACID** là tập hợp các thuộc tính của [giao dịch (transaction)](https://en.wikipedia.org/wiki/Database_transaction) trong cơ sở dữ liệu quan hệ.

* **Tính nguyên tử (Atomicity)** - Mỗi giao dịch hoặc thực hiện toàn bộ, hoặc không thực hiện gì cả
* **Tính nhất quán (Consistency)** - Mọi giao dịch đều đưa cơ sở dữ liệu từ một trạng thái hợp lệ sang một trạng thái hợp lệ khác
* **Tính cô lập (Isolation)** - Thực thi các giao dịch đồng thời cho ra kết quả giống như khi các giao dịch được thực thi tuần tự
* **Tính bền vững (Durability)** - Một khi giao dịch đã được commit, nó sẽ được giữ nguyên như vậy

Có nhiều kỹ thuật để mở rộng một cơ sở dữ liệu quan hệ: **nhân bản master-slave**, **nhân bản master-master**, **liên kết (federation)**, **phân mảnh (sharding)**, **phi chuẩn hóa (denormalization)** và **tinh chỉnh SQL (SQL tuning)**.

#### Nhân bản master-slave (Master-slave replication)

Master phục vụ cả đọc và ghi, nhân bản các thao tác ghi sang một hoặc nhiều slave, và các slave chỉ phục vụ đọc. Các slave cũng có thể nhân bản tiếp sang các slave khác theo dạng cây. Nếu master ngừng hoạt động (offline), hệ thống có thể tiếp tục vận hành ở chế độ chỉ đọc (read-only) cho đến khi một slave được nâng cấp (promote) thành master hoặc một master mới được cấp phát.

<p align="center">
  <img src="images/C9ioGtn.png">
  <br/>
  <i><a href=http://www.slideshare.net/jboner/scalability-availability-stability-patterns/ title="Scalability, availability, stability, patterns">Nguồn: Khả năng mở rộng, tính sẵn sàng, tính ổn định và các mô hình</a></i>
</p>

##### Nhược điểm: nhân bản master-slave

* Cần thêm logic để nâng cấp một slave thành master.
* Xem [Nhược điểm: nhân bản](#nhược-điểm-nhân-bản) để biết những điểm liên quan đến **cả** master-slave và master-master.

#### Nhân bản master-master (Master-master replication)

Cả hai master đều phục vụ đọc và ghi, đồng thời phối hợp với nhau khi ghi. Nếu một trong hai master gặp sự cố, hệ thống vẫn có thể tiếp tục vận hành với cả đọc và ghi.

<p align="center">
  <img src="images/krAHLGg.png">
  <br/>
  <i><a href=http://www.slideshare.net/jboner/scalability-availability-stability-patterns/ title="Scalability, availability, stability, patterns">Nguồn: Khả năng mở rộng, tính sẵn sàng, tính ổn định và các mô hình</a></i>
</p>

##### Nhược điểm: nhân bản master-master

* Bạn sẽ cần một bộ cân bằng tải hoặc phải thay đổi logic ứng dụng để xác định nơi ghi dữ liệu.
* Hầu hết các hệ thống master-master hoặc chỉ nhất quán lỏng lẻo (vi phạm ACID), hoặc có độ trễ ghi tăng lên do phải đồng bộ hóa.
* Việc giải quyết xung đột (conflict resolution) càng trở nên quan trọng khi có thêm nhiều node ghi và khi độ trễ tăng lên.
* Xem [Nhược điểm: nhân bản](#nhược-điểm-nhân-bản) để biết những điểm liên quan đến **cả** master-slave và master-master.

##### Nhược điểm: nhân bản

* Có khả năng mất dữ liệu nếu master gặp sự cố trước khi dữ liệu mới ghi kịp được nhân bản sang các node khác.
* Các thao tác ghi được phát lại (replay) trên các bản sao đọc (read replica). Nếu có quá nhiều thao tác ghi, các bản sao đọc có thể bị quá tải vì phải phát lại thao tác ghi và không thể phục vụ nhiều thao tác đọc.
* Càng nhiều slave đọc thì càng phải nhân bản nhiều, dẫn đến độ trễ nhân bản (replication lag) lớn hơn.
* Trên một số hệ thống, việc ghi vào master có thể tạo nhiều luồng (thread) để ghi song song, trong khi các bản sao đọc chỉ hỗ trợ ghi tuần tự bằng một luồng duy nhất.
* Nhân bản đòi hỏi thêm phần cứng và làm tăng độ phức tạp.

##### Nguồn và đọc thêm: nhân bản

* [Khả năng mở rộng, tính sẵn sàng, tính ổn định và các mô hình](http://www.slideshare.net/jboner/scalability-availability-stability-patterns/ "Scalability, availability, stability, patterns")
* [Nhân bản đa master](https://en.wikipedia.org/wiki/Multi-master_replication "Multi-master replication")

#### Liên kết (Federation)

<p align="center">
  <img src="images/U3qV33e.png">
  <br/>
  <i><a href=https://www.youtube.com/watch?v=kKjm4ehYiMs title="Scaling up to your first 10 million users">Nguồn: Mở rộng tới 10 triệu người dùng đầu tiên</a></i>
</p>

Federation (hay phân vùng theo chức năng - functional partitioning) chia tách cơ sở dữ liệu theo chức năng. Ví dụ, thay vì một cơ sở dữ liệu nguyên khối duy nhất, bạn có thể có ba cơ sở dữ liệu: **forums**, **users** và **products**, giúp giảm lưu lượng đọc và ghi trên mỗi cơ sở dữ liệu và do đó giảm độ trễ nhân bản. Cơ sở dữ liệu nhỏ hơn đồng nghĩa với việc nhiều dữ liệu hơn có thể nằm vừa trong bộ nhớ, từ đó tăng tỷ lệ cache hit nhờ tính cục bộ của cache (cache locality) được cải thiện. Khi không còn một master trung tâm duy nhất phải tuần tự hóa các thao tác ghi, bạn có thể ghi song song, giúp tăng thông lượng.

##### Nhược điểm: federation

* Federation không hiệu quả nếu lược đồ (schema) của bạn đòi hỏi các hàm hoặc bảng khổng lồ.
* Bạn sẽ cần cập nhật logic ứng dụng để xác định cơ sở dữ liệu nào cần đọc và ghi.
* Kết hợp (join) dữ liệu từ hai cơ sở dữ liệu phức tạp hơn khi phải dùng [server link](http://stackoverflow.com/questions/5145637/querying-data-by-joining-two-tables-in-two-database-on-different-servers).
* Federation đòi hỏi thêm phần cứng và làm tăng độ phức tạp.

##### Nguồn và đọc thêm: federation

* [Mở rộng tới 10 triệu người dùng đầu tiên](https://www.youtube.com/watch?v=kKjm4ehYiMs "Scaling up to your first 10 million users")

#### Phân mảnh (Sharding)

<p align="center">
  <img src="images/wU8x5Id.png">
  <br/>
  <i><a href=http://www.slideshare.net/jboner/scalability-availability-stability-patterns/ title="Scalability, availability, stability, patterns">Nguồn: Khả năng mở rộng, tính sẵn sàng, tính ổn định và các mô hình</a></i>
</p>

Sharding phân phối dữ liệu trên nhiều cơ sở dữ liệu khác nhau sao cho mỗi cơ sở dữ liệu chỉ quản lý một tập con của dữ liệu. Lấy ví dụ một cơ sở dữ liệu người dùng: khi số lượng người dùng tăng lên, ta thêm nhiều shard hơn vào cụm (cluster).

Tương tự các ưu điểm của [federation](#liên-kết-federation), sharding giúp giảm lưu lượng đọc và ghi, giảm nhân bản và tăng cache hit. Kích thước chỉ mục (index) cũng giảm, nhìn chung giúp cải thiện hiệu năng nhờ truy vấn nhanh hơn. Nếu một shard gặp sự cố, các shard khác vẫn hoạt động, mặc dù bạn sẽ muốn bổ sung một hình thức nhân bản nào đó để tránh mất dữ liệu. Giống như federation, không có một master trung tâm duy nhất tuần tự hóa các thao tác ghi, cho phép bạn ghi song song với thông lượng cao hơn.

Các cách phổ biến để shard một bảng người dùng là theo chữ cái đầu của họ (last name) người dùng hoặc theo vị trí địa lý của người dùng.

##### Nhược điểm: sharding

* Bạn sẽ cần cập nhật logic ứng dụng để làm việc với các shard, điều này có thể dẫn đến các truy vấn SQL phức tạp.
* Phân bố dữ liệu có thể trở nên lệch giữa các shard. Ví dụ, một nhóm người dùng hoạt động mạnh (power user) nằm trên cùng một shard có thể khiến shard đó chịu tải cao hơn các shard khác.
    * Cân bằng lại (rebalancing) làm tăng thêm độ phức tạp. Một hàm sharding dựa trên [băm nhất quán (consistent hashing)](http://www.paperplanes.de/2011/12/9/the-magic-of-consistent-hashing.html) có thể giảm lượng dữ liệu phải di chuyển.
* Kết hợp (join) dữ liệu từ nhiều shard phức tạp hơn.
* Sharding đòi hỏi thêm phần cứng và làm tăng độ phức tạp.

##### Nguồn và đọc thêm: sharding

* [Sự xuất hiện của shard](http://highscalability.com/blog/2009/8/6/an-unorthodox-approach-to-database-design-the-coming-of-the.html "The coming of the shard")
* [Kiến trúc cơ sở dữ liệu phân mảnh](https://en.wikipedia.org/wiki/Shard_(database_architecture "Shard database architecture"))
* [Băm nhất quán](http://www.paperplanes.de/2011/12/9/the-magic-of-consistent-hashing.html "Consistent hashing")

#### Phi chuẩn hóa (Denormalization)

Phi chuẩn hóa (denormalization) cố gắng cải thiện hiệu năng đọc bằng cách hy sinh một phần hiệu năng ghi. Các bản sao dư thừa của dữ liệu được ghi vào nhiều bảng để tránh các phép join tốn kém. Một số RDBMS như [PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) và Oracle hỗ trợ [materialized view](https://en.wikipedia.org/wiki/Materialized_view), giúp đảm nhận việc lưu trữ thông tin dư thừa và giữ cho các bản sao dư thừa nhất quán.

Khi dữ liệu đã được phân tán bằng các kỹ thuật như [federation](#liên-kết-federation) và [sharding](#phân-mảnh-sharding), việc quản lý các phép join xuyên trung tâm dữ liệu càng làm tăng độ phức tạp. Phi chuẩn hóa có thể giúp tránh nhu cầu thực hiện những phép join phức tạp như vậy.

Trong hầu hết các hệ thống, số thao tác đọc có thể vượt xa số thao tác ghi với tỷ lệ 100:1 hoặc thậm chí 1000:1. Một thao tác đọc dẫn đến phép join phức tạp trong cơ sở dữ liệu có thể rất tốn kém, mất đáng kể thời gian cho các thao tác trên đĩa.

##### Nhược điểm: phi chuẩn hóa

* Dữ liệu bị trùng lặp.
* Các ràng buộc (constraint) có thể giúp các bản sao dư thừa của thông tin luôn đồng bộ, nhưng điều này làm tăng độ phức tạp của thiết kế cơ sở dữ liệu.
* Một cơ sở dữ liệu đã phi chuẩn hóa khi chịu tải ghi lớn có thể hoạt động kém hơn phiên bản đã chuẩn hóa tương ứng.

###### Nguồn và đọc thêm: phi chuẩn hóa

* [Phi chuẩn hóa](https://en.wikipedia.org/wiki/Denormalization "Denormalization")

#### Tinh chỉnh SQL (SQL tuning)

Tinh chỉnh SQL là một chủ đề rộng và đã có nhiều [cuốn sách](https://www.amazon.com/s/ref=nb_sb_noss_2?url=search-alias%3Daps&field-keywords=sql+tuning) được viết để làm tài liệu tham khảo.

Điều quan trọng là phải **đo hiệu năng (benchmark)** và **phân tích hiệu năng (profile)** để mô phỏng và phát hiện các điểm nghẽn.

* **Benchmark** - Mô phỏng các tình huống tải cao bằng các công cụ như [ab](http://httpd.apache.org/docs/2.2/programs/ab.html).
* **Profile** - Bật các công cụ như [slow query log](http://dev.mysql.com/doc/refman/5.7/en/slow-query-log.html) để giúp theo dõi các vấn đề hiệu năng.

Benchmark và profile có thể chỉ ra cho bạn các hướng tối ưu sau.

##### Thắt chặt lược đồ (schema)

* MySQL ghi xuống đĩa thành các khối liên tiếp để truy cập nhanh.
* Dùng `CHAR` thay vì `VARCHAR` cho các trường có độ dài cố định.
    * `CHAR` cho phép truy cập ngẫu nhiên nhanh một cách hiệu quả, trong khi với `VARCHAR`, bạn phải tìm điểm kết thúc của một chuỗi trước khi chuyển sang chuỗi tiếp theo.
* Dùng `TEXT` cho các khối văn bản lớn như bài blog. `TEXT` cũng cho phép tìm kiếm boolean. Sử dụng trường `TEXT` sẽ lưu một con trỏ trên đĩa, dùng để định vị khối văn bản.
* Dùng `INT` cho các số lớn đến 2^32 hay 4 tỷ.
* Dùng `DECIMAL` cho tiền tệ để tránh lỗi biểu diễn số thực dấu phẩy động (floating point).
* Tránh lưu các `BLOBS` lớn, thay vào đó hãy lưu vị trí để lấy đối tượng.
* `VARCHAR(255)` là số ký tự lớn nhất có thể đếm được bằng một số 8 bit, thường giúp tận dụng tối đa một byte trong một số RDBMS.
* Đặt ràng buộc `NOT NULL` ở những nơi phù hợp để [cải thiện hiệu năng tìm kiếm](http://stackoverflow.com/questions/1017239/how-do-null-values-affect-performance-in-a-database-search).

##### Sử dụng chỉ mục (index) tốt

* Các cột bạn truy vấn (`SELECT`, `GROUP BY`, `ORDER BY`, `JOIN`) có thể nhanh hơn khi có chỉ mục.
* Chỉ mục thường được biểu diễn dưới dạng [B-tree](https://en.wikipedia.org/wiki/B-tree) tự cân bằng, giúp giữ dữ liệu được sắp xếp và cho phép tìm kiếm, truy cập tuần tự, chèn và xóa trong thời gian logarit.
* Đặt chỉ mục có thể giữ dữ liệu trong bộ nhớ, đòi hỏi nhiều không gian hơn.
* Thao tác ghi cũng có thể chậm hơn vì chỉ mục cũng cần được cập nhật.
* Khi nạp một lượng lớn dữ liệu, có thể sẽ nhanh hơn nếu tắt chỉ mục, nạp dữ liệu, rồi xây dựng lại chỉ mục.

##### Tránh các phép join tốn kém

* [Phi chuẩn hóa](#phi-chuẩn-hóa-denormalization) ở những nơi yêu cầu hiệu năng đòi hỏi.

##### Phân vùng bảng (Partition tables)

* Chia nhỏ một bảng bằng cách đưa các điểm nóng (hot spot) vào một bảng riêng để giúp giữ nó trong bộ nhớ.

##### Tinh chỉnh query cache

* Trong một số trường hợp, [query cache](https://dev.mysql.com/doc/refman/5.7/en/query-cache.html) có thể dẫn đến [các vấn đề về hiệu năng](https://www.percona.com/blog/2016/10/12/mysql-5-7-performance-tuning-immediately-after-installation/).

##### Nguồn và đọc thêm: tinh chỉnh SQL

* [Mẹo tối ưu truy vấn MySQL](http://aiddroid.com/10-tips-optimizing-mysql-queries-dont-suck/ "Tips for optimizing MySQL queries")
* [Vì sao VARCHAR(255) được dùng nhiều đến vậy?](http://stackoverflow.com/questions/1217466/is-there-a-good-reason-i-see-varchar255-used-so-often-as-opposed-to-another-l "Is there a good reason i see VARCHAR(255) used so often?")
* [Giá trị NULL ảnh hưởng đến hiệu năng như thế nào?](http://stackoverflow.com/questions/1017239/how-do-null-values-affect-performance-in-a-database-search "How do null values affect performance?")
* [Nhật ký truy vấn chậm (slow query log)](http://dev.mysql.com/doc/refman/5.7/en/slow-query-log.html "Slow query log")

### NoSQL

NoSQL là tập hợp các mục dữ liệu được biểu diễn trong một **kho key-value (key-value store)**, **kho tài liệu (document store)**, **kho cột rộng (wide column store)** hoặc một **cơ sở dữ liệu đồ thị (graph database)**. Dữ liệu được phi chuẩn hóa, và các phép join thường được thực hiện trong mã ứng dụng. Hầu hết các kho NoSQL không có giao dịch ACID thực sự và ưu tiên [tính nhất quán cuối cùng](#nhất-quán-cuối-cùng-eventual-consistency).

**BASE** thường được dùng để mô tả các thuộc tính của cơ sở dữ liệu NoSQL. So với [định lý CAP](#định-lý-cap), BASE chọn tính sẵn sàng thay vì tính nhất quán.

* **Basically available (Về cơ bản luôn sẵn sàng)** - hệ thống đảm bảo tính sẵn sàng.
* **Soft state (Trạng thái mềm)** - trạng thái của hệ thống có thể thay đổi theo thời gian, ngay cả khi không có đầu vào.
* **Eventual consistency (Nhất quán cuối cùng)** - hệ thống sẽ trở nên nhất quán sau một khoảng thời gian, với điều kiện hệ thống không nhận thêm đầu vào trong khoảng thời gian đó.

Bên cạnh việc lựa chọn giữa [SQL hay NoSQL](#sql-hay-nosql), sẽ rất hữu ích nếu bạn hiểu loại cơ sở dữ liệu NoSQL nào phù hợp nhất với (các) trường hợp sử dụng của mình. Chúng ta sẽ xem xét **kho key-value**, **kho tài liệu**, **kho cột rộng** và **cơ sở dữ liệu đồ thị** trong phần tiếp theo.

#### Kho key-value (Key-value store)

> Mô hình trừu tượng: bảng băm (hash table)

Một kho key-value thường cho phép đọc và ghi với độ phức tạp O(1) và thường được lưu trên bộ nhớ (memory) hoặc SSD. Các kho dữ liệu có thể duy trì các key theo [thứ tự từ điển (lexicographic order)](https://en.wikipedia.org/wiki/Lexicographical_order), cho phép truy xuất hiệu quả các dải key. Kho key-value có thể cho phép lưu siêu dữ liệu (metadata) kèm theo một giá trị.

Kho key-value mang lại hiệu năng cao và thường được dùng cho các mô hình dữ liệu đơn giản hoặc dữ liệu thay đổi nhanh, chẳng hạn như một tầng cache trong bộ nhớ (in-memory). Vì chúng chỉ cung cấp một tập thao tác hạn chế, độ phức tạp sẽ được chuyển sang tầng ứng dụng nếu cần thêm các thao tác khác.

Kho key-value là nền tảng cho các hệ thống phức tạp hơn như kho tài liệu, và trong một số trường hợp, cơ sở dữ liệu đồ thị.

##### Nguồn và đọc thêm: kho key-value

* [Cơ sở dữ liệu key-value](https://en.wikipedia.org/wiki/Key-value_database "Key-value database")
* [Nhược điểm của kho key-value](http://stackoverflow.com/questions/4056093/what-are-the-disadvantages-of-using-a-key-value-table-over-nullable-columns-or "Disadvantages of key-value stores")
* [Kiến trúc Redis](http://qnimate.com/overview-of-redis-architecture/ "Redis architecture")
* [Kiến trúc Memcached](https://adayinthelifeof.nl/2011/02/06/memcache-internals/ "Memcached architecture")

#### Kho tài liệu (Document store)

> Mô hình trừu tượng: kho key-value với giá trị là các tài liệu (document)

Một kho tài liệu xoay quanh các tài liệu (XML, JSON, nhị phân, v.v.), trong đó mỗi tài liệu lưu toàn bộ thông tin của một đối tượng nhất định. Kho tài liệu cung cấp API hoặc ngôn ngữ truy vấn để truy vấn dựa trên cấu trúc bên trong của chính tài liệu. *Lưu ý, nhiều kho key-value có các tính năng làm việc với metadata của giá trị, khiến ranh giới giữa hai loại lưu trữ này trở nên mờ nhạt.*

Tùy theo cách triển khai bên dưới, các tài liệu được tổ chức theo collection, tag, metadata hoặc thư mục. Mặc dù các tài liệu có thể được tổ chức hoặc nhóm lại với nhau, chúng có thể có các trường hoàn toàn khác nhau.

Một số kho tài liệu như [MongoDB](https://www.mongodb.com/mongodb-architecture) và [CouchDB](https://blog.couchdb.org/2016/08/01/couchdb-2-0-architecture/) cũng cung cấp ngôn ngữ giống SQL để thực hiện các truy vấn phức tạp. [DynamoDB](http://www.read.seas.harvard.edu/~kohler/class/cs239-w08/decandia07dynamo.pdf) hỗ trợ cả key-value lẫn tài liệu.

Kho tài liệu mang lại tính linh hoạt cao và thường được dùng cho dữ liệu thỉnh thoảng mới thay đổi.

##### Nguồn và đọc thêm: kho tài liệu

* [Cơ sở dữ liệu hướng tài liệu](https://en.wikipedia.org/wiki/Document-oriented_database "Document-oriented database")
* [Kiến trúc MongoDB](https://www.mongodb.com/mongodb-architecture "MongoDB architecture")
* [Kiến trúc CouchDB](https://blog.couchdb.org/2016/08/01/couchdb-2-0-architecture/ "CouchDB architecture")
* [Kiến trúc Elasticsearch](https://www.elastic.co/blog/found-elasticsearch-from-the-bottom-up "Elasticsearch architecture")

#### Kho cột rộng (Wide column store)

<p align="center">
  <img src="images/n16iOGk.png">
  <br/>
  <i><a href=http://blog.grio.com/2015/11/sql-nosql-a-brief-history.html title="SQL & NoSQL, a brief history">Nguồn: SQL và NoSQL: lược sử</a></i>
</p>

> Mô hình trừu tượng: map lồng nhau `ColumnFamily<RowKey, Columns<ColKey, Value, Timestamp>>`

Đơn vị dữ liệu cơ bản của một kho cột rộng là một cột (cặp tên/giá trị). Các cột có thể được nhóm thành các họ cột (column family, tương tự một bảng SQL). Các siêu họ cột (super column family) lại nhóm các họ cột. Bạn có thể truy cập từng cột một cách độc lập bằng row key, và các cột có cùng row key tạo thành một hàng. Mỗi giá trị chứa một dấu thời gian (timestamp) phục vụ việc quản lý phiên bản và giải quyết xung đột.

Google giới thiệu [Bigtable](http://www.read.seas.harvard.edu/~kohler/class/cs239-w08/chang06bigtable.pdf) là kho cột rộng đầu tiên, có ảnh hưởng tới [HBase](https://www.edureka.co/blog/hbase-architecture/) mã nguồn mở thường được dùng trong hệ sinh thái Hadoop, và [Cassandra](http://docs.datastax.com/en/cassandra/3.0/cassandra/architecture/archIntro.html) của Facebook. Các kho như BigTable, HBase và Cassandra duy trì key theo thứ tự từ điển, cho phép truy xuất hiệu quả các dải key được chọn.

Kho cột rộng mang lại tính sẵn sàng cao và khả năng mở rộng cao. Chúng thường được dùng cho các tập dữ liệu rất lớn.

##### Nguồn và đọc thêm: kho cột rộng

* [SQL và NoSQL: lược sử](http://blog.grio.com/2015/11/sql-nosql-a-brief-history.html "SQL & NoSQL, a brief history")
* [Kiến trúc Bigtable](http://www.read.seas.harvard.edu/~kohler/class/cs239-w08/chang06bigtable.pdf "Bigtable architecture")
* [Kiến trúc HBase](https://www.edureka.co/blog/hbase-architecture/ "HBase architecture")
* [Kiến trúc Cassandra](http://docs.datastax.com/en/cassandra/3.0/cassandra/architecture/archIntro.html "Cassandra architecture")

#### Cơ sở dữ liệu đồ thị (Graph database)

<p align="center">
  <img src="images/fNcl65g.png">
  <br/>
  <i><a href=https://en.wikipedia.org/wiki/File:GraphDatabase_PropertyGraph.png title="Graph database">Nguồn: Cơ sở dữ liệu đồ thị</a></i>
</p>

> Mô hình trừu tượng: đồ thị (graph)

Trong một cơ sở dữ liệu đồ thị, mỗi node là một bản ghi và mỗi cung (arc) là một mối quan hệ giữa hai node. Cơ sở dữ liệu đồ thị được tối ưu để biểu diễn các mối quan hệ phức tạp với nhiều khóa ngoại (foreign key) hoặc các quan hệ nhiều-nhiều (many-to-many).

Cơ sở dữ liệu đồ thị mang lại hiệu năng cao cho các mô hình dữ liệu có quan hệ phức tạp, chẳng hạn như mạng xã hội. Chúng còn tương đối mới và chưa được sử dụng rộng rãi; có thể khó tìm công cụ phát triển và tài liệu hơn. Nhiều cơ sở dữ liệu đồ thị chỉ có thể được truy cập qua [REST API](#chuyển-giao-trạng-thái-đại-diện-representational-state-transfer---rest).

##### Nguồn và đọc thêm: đồ thị

* [Cơ sở dữ liệu đồ thị](https://en.wikipedia.org/wiki/Graph_database "Graph database")
* [Neo4j](https://neo4j.com/)
* [FlockDB](https://blog.twitter.com/2010/introducing-flockdb)

#### Nguồn và đọc thêm: NoSQL

* [Giải thích thuật ngữ BASE](http://stackoverflow.com/questions/3342497/explanation-of-base-terminology "Explanation of base terminology")
* [Cơ sở dữ liệu NoSQL: khảo sát và hướng dẫn lựa chọn](https://medium.com/baqend-blog/nosql-databases-a-survey-and-decision-guidance-ea7823a822d#.wskogqenq "NoSQL databases a survey and decision guidance")
* [Khả năng mở rộng (loạt bài Scalability for Dummies)](https://web.archive.org/web/20220602114024/https://www.lecloud.net/post/7994751381/scalability-for-dummies-part-2-database "Scalability")
* [Giới thiệu về NoSQL](https://www.youtube.com/watch?v=qI_g07C_Q5I "Introduction to NoSQL")
* [Các mô hình NoSQL](http://horicky.blogspot.com/2009/11/nosql-patterns.html "NoSQL patterns")

### SQL hay NoSQL

<p align="center">
  <img src="images/wXGqG5f.png">
  <br/>
  <i><a href=https://www.infoq.com/articles/Transition-RDBMS-NoSQL/ title="Transitioning from RDBMS to NoSQL">Nguồn: Chuyển đổi từ RDBMS sang NoSQL</a></i>
</p>

Lý do chọn **SQL**:

* Dữ liệu có cấu trúc
* Lược đồ (schema) chặt chẽ
* Dữ liệu quan hệ
* Cần các phép join phức tạp
* Giao dịch (transaction)
* Có các mô hình mở rộng rõ ràng
* Lâu đời và phổ biến hơn: lập trình viên, cộng đồng, mã nguồn, công cụ, v.v.
* Tra cứu theo chỉ mục rất nhanh

Lý do chọn **NoSQL**:

* Dữ liệu bán cấu trúc (semi-structured)
* Lược đồ động hoặc linh hoạt
* Dữ liệu phi quan hệ
* Không cần các phép join phức tạp
* Lưu trữ nhiều TB (hoặc PB) dữ liệu
* Khối lượng công việc rất nặng về dữ liệu (data intensive)
* Thông lượng IOPS rất cao

Dữ liệu mẫu rất phù hợp với NoSQL:

* Thu nạp nhanh dữ liệu clickstream và log
* Dữ liệu bảng xếp hạng hoặc tính điểm
* Dữ liệu tạm thời, chẳng hạn như giỏ hàng
* Các bảng được truy cập thường xuyên (bảng "nóng")
* Bảng metadata/bảng tra cứu (lookup table)

##### Nguồn và đọc thêm: SQL hay NoSQL

* [Mở rộng tới 10 triệu người dùng đầu tiên](https://www.youtube.com/watch?v=kKjm4ehYiMs "Scaling up to your first 10 million users")
* [Khác biệt giữa SQL và NoSQL](https://www.sitepoint.com/sql-vs-nosql-differences/ "SQL vs NoSQL differences")

## Bộ nhớ đệm (Cache)

<p align="center">
  <img src="images/Q6z24La.png">
  <br/>
  <i><a href=http://horicky.blogspot.com/2010/10/scalable-system-design-patterns.html title="Scalable system design patterns">Nguồn: Các mô hình thiết kế hệ thống có khả năng mở rộng</a></i>
</p>

Bộ nhớ đệm (caching) cải thiện thời gian tải trang và có thể giảm tải cho máy chủ và cơ sở dữ liệu của bạn. Trong mô hình này, bộ điều phối (dispatcher) trước tiên sẽ kiểm tra xem request đã từng được thực hiện trước đó chưa và cố gắng tìm kết quả trước đó để trả về, nhằm tiết kiệm việc thực thi thực tế.

Cơ sở dữ liệu thường hoạt động tốt hơn khi các thao tác đọc và ghi được phân bố đồng đều trên các phân vùng (partition) của nó. Các mục phổ biến có thể làm lệch sự phân bố này, gây ra điểm nghẽn. Đặt một bộ nhớ đệm phía trước cơ sở dữ liệu có thể giúp hấp thụ tải không đồng đều và các đợt tăng đột biến lưu lượng.

### Cache phía client (Client caching)

Bộ nhớ đệm có thể nằm ở phía client (hệ điều hành hoặc trình duyệt), [phía máy chủ](#reverse-proxy-máy-chủ-web), hoặc trong một tầng cache riêng biệt.

### Cache trên CDN (CDN caching)

[CDN](#mạng-phân-phối-nội-dung-content-delivery-network---cdn) được xem là một loại bộ nhớ đệm.

### Cache trên máy chủ web (Web server caching)

[Reverse proxy](#reverse-proxy-máy-chủ-web) và các bộ nhớ đệm như [Varnish](https://www.varnish-cache.org/) có thể phục vụ trực tiếp nội dung tĩnh và động. Máy chủ web cũng có thể cache các request, trả về phản hồi mà không cần liên hệ với máy chủ ứng dụng.

### Cache cơ sở dữ liệu (Database caching)

Cơ sở dữ liệu của bạn thường đã có sẵn một mức độ cache nào đó trong cấu hình mặc định, được tối ưu cho trường hợp sử dụng chung. Tinh chỉnh các thiết lập này cho các mẫu sử dụng cụ thể có thể tăng hiệu năng hơn nữa.

### Cache ứng dụng (Application caching)

Các bộ nhớ đệm trong bộ nhớ (in-memory cache) như Memcached và Redis là các kho key-value nằm giữa ứng dụng và kho lưu trữ dữ liệu của bạn. Vì dữ liệu được giữ trong RAM, chúng nhanh hơn nhiều so với các cơ sở dữ liệu thông thường lưu dữ liệu trên đĩa. RAM có dung lượng hạn chế hơn đĩa, vì vậy các thuật toán [vô hiệu hóa cache (cache invalidation)](https://en.wikipedia.org/wiki/Cache_algorithms) như [ít được dùng gần đây nhất (least recently used - LRU)](https://en.wikipedia.org/wiki/Cache_replacement_policies#Least_recently_used_(LRU)) có thể giúp loại bỏ các mục "lạnh" và giữ dữ liệu "nóng" trong RAM.

Redis có thêm các tính năng sau:

* Tùy chọn lưu trữ bền vững (persistence)
* Các cấu trúc dữ liệu tích hợp sẵn như sorted set và list

Có nhiều mức độ bạn có thể cache, được chia thành hai nhóm chính: **truy vấn cơ sở dữ liệu** và **đối tượng**:

* Mức hàng (row)
* Mức truy vấn (query)
* Các đối tượng hoàn chỉnh có thể tuần tự hóa (serializable)
* HTML đã được render hoàn chỉnh

Nhìn chung, bạn nên cố gắng tránh cache dựa trên file, vì nó khiến việc nhân bản máy chủ (cloning) và tự động mở rộng (auto-scaling) trở nên khó khăn hơn.

### Cache ở mức truy vấn cơ sở dữ liệu

Mỗi khi truy vấn cơ sở dữ liệu, hãy băm (hash) câu truy vấn thành một key và lưu kết quả vào cache. Cách tiếp cận này gặp phải các vấn đề về hết hạn (expiration):

* Khó xóa một kết quả đã cache khi truy vấn phức tạp
* Nếu một phần dữ liệu thay đổi, chẳng hạn một ô trong bảng, bạn cần xóa tất cả các truy vấn đã cache có thể chứa ô đã thay đổi đó

### Cache ở mức đối tượng

Hãy xem dữ liệu của bạn như một đối tượng, tương tự như cách bạn làm với mã ứng dụng. Để ứng dụng của bạn tập hợp tập dữ liệu từ cơ sở dữ liệu thành một instance của class hoặc (các) cấu trúc dữ liệu:

* Xóa đối tượng khỏi cache nếu dữ liệu nền tảng của nó đã thay đổi
* Cho phép xử lý bất đồng bộ: các worker tập hợp các đối tượng bằng cách sử dụng đối tượng mới nhất đã được cache

Gợi ý những thứ nên cache:

* Session người dùng
* Các trang web đã render hoàn chỉnh
* Luồng hoạt động (activity stream)
* Dữ liệu đồ thị người dùng (user graph)

### Khi nào cập nhật cache

Vì bạn chỉ có thể lưu một lượng dữ liệu hạn chế trong cache, bạn cần xác định chiến lược cập nhật cache nào phù hợp nhất với trường hợp sử dụng của mình.

#### Cache-aside

<p align="center">
  <img src="images/ONjORqk.png">
  <br/>
  <i><a href=http://www.slideshare.net/tmatyashovsky/from-cache-to-in-memory-data-grid-introduction-to-hazelcast title="From cache to in-memory data grid">Nguồn: Từ cache đến lưới dữ liệu trong bộ nhớ</a></i>
</p>

Ứng dụng chịu trách nhiệm đọc và ghi vào kho lưu trữ. Cache không tương tác trực tiếp với kho lưu trữ. Ứng dụng thực hiện các bước sau:

* Tìm mục dữ liệu trong cache, kết quả là cache miss (không tìm thấy)
* Nạp mục dữ liệu từ cơ sở dữ liệu
* Thêm mục dữ liệu vào cache
* Trả về mục dữ liệu

```python
def get_user(self, user_id):
    user = cache.get("user.{0}", user_id)
    if user is None:
        user = db.query("SELECT * FROM users WHERE user_id = {0}", user_id)
        if user is not None:
            key = "user.{0}".format(user_id)
            cache.set(key, json.dumps(user))
    return user
```

[Memcached](https://memcached.org/) thường được sử dụng theo cách này.

Các lần đọc tiếp theo đối với dữ liệu đã được thêm vào cache sẽ rất nhanh. Cache-aside còn được gọi là nạp lười (lazy loading). Chỉ những dữ liệu được yêu cầu mới được cache, tránh việc lấp đầy cache bằng dữ liệu không ai yêu cầu.

##### Nhược điểm: cache-aside

* Mỗi lần cache miss dẫn đến ba lượt truy cập, có thể gây ra độ trễ đáng kể.
* Dữ liệu có thể bị lỗi thời nếu được cập nhật trong cơ sở dữ liệu. Vấn đề này được giảm thiểu bằng cách đặt thời gian sống (TTL) để buộc cập nhật mục cache, hoặc bằng cách sử dụng write-through.
* Khi một node gặp sự cố, nó được thay thế bằng một node mới, trống, làm tăng độ trễ.

#### Write-through

<p align="center">
  <img src="images/0vBc0hN.png">
  <br/>
  <i><a href=http://www.slideshare.net/jboner/scalability-availability-stability-patterns/ title="Scalability, availability, stability, patterns">Nguồn: Khả năng mở rộng, tính sẵn sàng, tính ổn định và các mô hình</a></i>
</p>

Ứng dụng sử dụng cache làm kho dữ liệu chính, đọc và ghi dữ liệu vào đó, trong khi cache chịu trách nhiệm đọc và ghi vào cơ sở dữ liệu:

* Ứng dụng thêm/cập nhật mục dữ liệu trong cache
* Cache ghi đồng bộ mục dữ liệu vào kho dữ liệu
* Trả về

Mã ứng dụng:

```python
set_user(12345, {"foo":"bar"})
```

Mã cache:

```python
def set_user(user_id, values):
    user = db.query("UPDATE Users WHERE id = {0}", user_id, values)
    cache.set(user_id, user)
```

Write-through nhìn chung là một thao tác chậm do bước ghi, nhưng các lần đọc tiếp theo đối với dữ liệu vừa ghi sẽ nhanh. Người dùng thường chấp nhận độ trễ khi cập nhật dữ liệu dễ hơn so với khi đọc dữ liệu. Dữ liệu trong cache không bị lỗi thời.

##### Nhược điểm: write through

* Khi một node mới được tạo ra do sự cố hoặc do mở rộng, node mới sẽ không cache các mục dữ liệu cho đến khi mục đó được cập nhật trong cơ sở dữ liệu. Kết hợp cache-aside với write through có thể giảm thiểu vấn đề này.
* Phần lớn dữ liệu được ghi có thể sẽ không bao giờ được đọc, điều này có thể được giảm thiểu bằng TTL.

#### Write-behind (write-back)

<p align="center">
  <img src="images/rgSrvjG.png">
  <br/>
  <i><a href=http://www.slideshare.net/jboner/scalability-availability-stability-patterns/ title="Scalability, availability, stability, patterns">Nguồn: Khả năng mở rộng, tính sẵn sàng, tính ổn định và các mô hình</a></i>
</p>

Với write-behind, ứng dụng thực hiện các bước sau:

* Thêm/cập nhật mục dữ liệu trong cache
* Ghi bất đồng bộ mục dữ liệu vào kho dữ liệu, giúp cải thiện hiệu năng ghi

##### Nhược điểm: write-behind

* Có thể mất dữ liệu nếu cache gặp sự cố trước khi nội dung của nó kịp được ghi vào kho dữ liệu.
* Triển khai write-behind phức tạp hơn so với triển khai cache-aside hoặc write-through.

#### Refresh-ahead

<p align="center">
  <img src="images/kxtjqgE.png">
  <br/>
  <i><a href=http://www.slideshare.net/tmatyashovsky/from-cache-to-in-memory-data-grid-introduction-to-hazelcast title="From cache to in-memory data grid">Nguồn: Từ cache đến lưới dữ liệu trong bộ nhớ</a></i>
</p>

Bạn có thể cấu hình cache để tự động làm mới bất kỳ mục cache nào vừa được truy cập gần đây trước khi nó hết hạn.

Refresh-ahead có thể giúp giảm độ trễ so với read-through nếu cache có thể dự đoán chính xác những mục nào nhiều khả năng sẽ được cần đến trong tương lai.

##### Nhược điểm: refresh-ahead

* Nếu dự đoán không chính xác những mục nào sẽ cần đến trong tương lai, hiệu năng có thể còn kém hơn so với khi không dùng refresh-ahead.

### Nhược điểm: cache

* Cần duy trì tính nhất quán giữa cache và nguồn dữ liệu gốc (source of truth) như cơ sở dữ liệu thông qua [vô hiệu hóa cache (cache invalidation)](https://en.wikipedia.org/wiki/Cache_algorithms).
* Vô hiệu hóa cache là một bài toán khó, có thêm độ phức tạp liên quan đến việc khi nào cập nhật cache.
* Cần thay đổi ứng dụng, chẳng hạn như thêm Redis hoặc memcached.

### Nguồn và đọc thêm

* [Từ cache đến lưới dữ liệu trong bộ nhớ (in-memory data grid)](http://www.slideshare.net/tmatyashovsky/from-cache-to-in-memory-data-grid-introduction-to-hazelcast "From cache to in-memory data grid")
* [Các mô hình thiết kế hệ thống có khả năng mở rộng](http://horicky.blogspot.com/2010/10/scalable-system-design-patterns.html "Scalable system design patterns")
* [Nhập môn kiến trúc hệ thống quy mô lớn](http://lethain.com/introduction-to-architecting-systems-for-scale/ "Introduction to architecting systems for scale")
* [Khả năng mở rộng, tính sẵn sàng, tính ổn định và các mô hình](http://www.slideshare.net/jboner/scalability-availability-stability-patterns/ "Scalability, availability, stability, patterns")
* [Khả năng mở rộng (loạt bài Scalability for Dummies)](https://web.archive.org/web/20230126233752/https://www.lecloud.net/post/9246290032/scalability-for-dummies-part-3-cache "Scalability")
* [Các chiến lược cache với AWS ElastiCache](http://docs.aws.amazon.com/AmazonElastiCache/latest/UserGuide/Strategies.html "AWS ElastiCache strategies")
* [Wikipedia](https://en.wikipedia.org/wiki/Cache_(computing))

## Xử lý bất đồng bộ (Asynchronism)

<p align="center">
  <img src="images/54GYsSx.png">
  <br/>
  <i><a href=http://lethain.com/introduction-to-architecting-systems-for-scale/#platform_layer title="Intro to architecting systems for scale">Nguồn: Nhập môn kiến trúc hệ thống quy mô lớn</a></i>
</p>

Các luồng công việc bất đồng bộ giúp giảm thời gian xử lý request đối với những thao tác tốn kém mà nếu không thì sẽ phải thực hiện trực tiếp (in-line). Chúng cũng có thể giúp thực hiện trước các công việc tốn thời gian, chẳng hạn như tổng hợp dữ liệu định kỳ.

### Hàng đợi thông điệp (Message queues)

Hàng đợi thông điệp nhận, lưu giữ và chuyển phát các thông điệp. Nếu một thao tác quá chậm để thực hiện trực tiếp, bạn có thể dùng hàng đợi thông điệp với luồng công việc sau:

* Ứng dụng đẩy (publish) một công việc (job) vào hàng đợi, sau đó thông báo cho người dùng về trạng thái công việc
* Một worker lấy công việc từ hàng đợi, xử lý nó, rồi báo hiệu công việc đã hoàn thành

Người dùng không bị chặn (block) và công việc được xử lý ở chế độ nền. Trong thời gian này, client có thể tùy chọn thực hiện một chút xử lý để tạo cảm giác như tác vụ đã hoàn thành. Ví dụ, khi đăng một tweet, tweet có thể ngay lập tức xuất hiện trên dòng thời gian (timeline) của bạn, nhưng có thể phải mất một khoảng thời gian trước khi tweet thực sự được gửi tới tất cả người theo dõi của bạn.

**[Redis](https://redis.io/)** hữu ích như một message broker đơn giản nhưng thông điệp có thể bị mất.

**[RabbitMQ](https://www.rabbitmq.com/)** phổ biến nhưng đòi hỏi bạn phải thích nghi với giao thức "AMQP" và tự quản lý các node của mình.

**[Amazon SQS](https://aws.amazon.com/sqs/)** là dịch vụ được lưu trữ sẵn (hosted) nhưng có thể có độ trễ cao và có khả năng một thông điệp được chuyển phát hai lần.

### Hàng đợi tác vụ (Task queues)

Hàng đợi tác vụ nhận các tác vụ và dữ liệu liên quan, thực thi chúng, rồi trả về kết quả. Chúng có thể hỗ trợ lập lịch (scheduling) và có thể được dùng để chạy các công việc nặng về tính toán ở chế độ nền.

**[Celery](https://docs.celeryproject.org/en/stable/)** hỗ trợ lập lịch và chủ yếu hỗ trợ Python.

### Áp lực ngược (Back pressure)

Nếu hàng đợi bắt đầu tăng kích thước đáng kể, kích thước hàng đợi có thể vượt quá bộ nhớ, dẫn đến cache miss, đọc đĩa và hiệu năng thậm chí còn chậm hơn. [Áp lực ngược (back pressure)](http://mechanical-sympathy.blogspot.com/2012/05/apply-back-pressure-when-overloaded.html) có thể giúp ích bằng cách giới hạn kích thước hàng đợi, nhờ đó duy trì thông lượng cao và thời gian phản hồi tốt cho các công việc đã có trong hàng đợi. Khi hàng đợi đầy, client nhận được thông báo máy chủ bận hoặc mã trạng thái HTTP 503 để thử lại sau. Client có thể thử lại request vào một thời điểm sau đó, có thể kèm theo cơ chế [lùi theo cấp số nhân (exponential backoff)](https://en.wikipedia.org/wiki/Exponential_backoff).

### Nhược điểm: xử lý bất đồng bộ

* Các trường hợp sử dụng như tính toán không tốn kém và các luồng công việc thời gian thực có thể phù hợp hơn với thao tác đồng bộ, vì việc đưa hàng đợi vào có thể làm tăng độ trễ và độ phức tạp.

### Nguồn và đọc thêm

* [Tất cả là trò chơi của những con số](https://www.youtube.com/watch?v=1KRYH75wgy4 "It's all a numbers game")
* [Áp dụng áp lực ngược khi quá tải](http://mechanical-sympathy.blogspot.com/2012/05/apply-back-pressure-when-overloaded.html "Applying back pressure when overloaded")
* [Định luật Little](https://en.wikipedia.org/wiki/Little%27s_law "Little's law")
* [Hàng đợi thông điệp và hàng đợi tác vụ khác nhau thế nào?](https://www.quora.com/What-is-the-difference-between-a-message-queue-and-a-task-queue-Why-would-a-task-queue-require-a-message-broker-like-RabbitMQ-Redis-Celery-or-IronMQ-to-function "What is the difference between a message queue and a task queue?")

## Giao tiếp (Communication)

<p align="center">
  <img src="images/5KeocQs.jpg">
  <br/>
  <i><a href=http://www.escotal.com/osilayer.html title="OSI 7 layer model">Nguồn: Mô hình OSI 7 tầng</a></i>
</p>

*Chú thích hình (tiếng Việt): mô hình OSI 7 tầng — từ dưới lên: Vật lý (Physical), Liên kết dữ liệu (Data Link), Mạng (Network), Giao vận (Transport), Phiên (Session), Trình diễn (Presentation), Ứng dụng (Application).*

### Giao thức truyền tải siêu văn bản (Hypertext transfer protocol - HTTP)

HTTP là một phương thức để mã hóa và truyền tải dữ liệu giữa client và server. Đây là một giao thức request/response (yêu cầu/phản hồi): client gửi request và server trả về response chứa nội dung liên quan cùng thông tin trạng thái hoàn thành của request. HTTP là giao thức tự chứa (self-contained), cho phép request và response đi qua nhiều router và máy chủ trung gian thực hiện cân bằng tải, cache, mã hóa và nén.

Một request HTTP cơ bản gồm một động từ (verb, hay phương thức - method) và một tài nguyên (resource, hay endpoint). Dưới đây là các động từ HTTP phổ biến:

| Động từ | Mô tả | Idempotent* | An toàn (Safe) | Có thể cache |
|---|---|---|---|---|
| GET | Đọc một tài nguyên | Có | Có | Có |
| POST | Tạo một tài nguyên hoặc kích hoạt một tiến trình xử lý dữ liệu | Không | Không | Có, nếu response chứa thông tin về độ mới (freshness) |
| PUT | Tạo hoặc thay thế một tài nguyên | Có | Không | Không |
| PATCH | Cập nhật một phần tài nguyên | Không | Không | Có, nếu response chứa thông tin về độ mới (freshness) |
| DELETE | Xóa một tài nguyên | Có | Không | Không |

*Idempotent: có thể được gọi nhiều lần mà không cho ra kết quả khác nhau.

HTTP là một giao thức tầng ứng dụng, dựa trên các giao thức cấp thấp hơn như **TCP** và **UDP**.

#### Nguồn và đọc thêm: HTTP

* [HTTP là gì?](https://www.nginx.com/resources/glossary/http/ "What is HTTP?")
* [Khác biệt giữa HTTP và TCP](https://www.quora.com/What-is-the-difference-between-HTTP-protocol-and-TCP-protocol "Difference between HTTP and TCP")
* [Khác biệt giữa PUT và PATCH](https://laracasts.com/discuss/channels/general-discussion/whats-the-differences-between-put-and-patch?page=1 "Difference between PUT and PATCH")

### Giao thức điều khiển truyền vận (Transmission control protocol - TCP)

<p align="center">
  <img src="images/JdAsdvG.jpg">
  <br/>
  <i><a href=http://www.wildbunny.co.uk/blog/2012/10/09/how-to-make-a-multi-player-game-part-1/ title="How to make a multiplayer game">Nguồn: Cách làm một game nhiều người chơi</a></i>
</p>

TCP là một giao thức hướng kết nối (connection-oriented) chạy trên [mạng IP](https://en.wikipedia.org/wiki/Internet_Protocol). Kết nối được thiết lập và kết thúc bằng một quá trình [bắt tay (handshake)](https://en.wikipedia.org/wiki/Handshaking). Mọi gói tin được gửi đi đều được đảm bảo đến đích theo đúng thứ tự ban đầu và không bị hỏng, nhờ:

* Số thứ tự (sequence number) và [trường checksum](https://en.wikipedia.org/wiki/Transmission_Control_Protocol#Checksum_computation) cho mỗi gói tin
* Các gói tin [xác nhận (acknowledgement)](https://en.wikipedia.org/wiki/Acknowledgement_(data_networks)) và cơ chế tự động truyền lại

Nếu bên gửi không nhận được phản hồi đúng, nó sẽ gửi lại các gói tin. Nếu hết thời gian chờ (timeout) nhiều lần, kết nối sẽ bị hủy. TCP cũng triển khai [điều khiển luồng (flow control)](https://en.wikipedia.org/wiki/Flow_control_(data)) và [kiểm soát tắc nghẽn (congestion control)](https://en.wikipedia.org/wiki/Network_congestion#Congestion_control). Những đảm bảo này gây ra độ trễ và nhìn chung khiến việc truyền tải kém hiệu quả hơn so với UDP.

Để đảm bảo thông lượng cao, máy chủ web có thể giữ một số lượng lớn kết nối TCP ở trạng thái mở, dẫn đến sử dụng nhiều bộ nhớ. Việc duy trì một số lượng lớn kết nối mở giữa các luồng của máy chủ web và, chẳng hạn, một máy chủ [memcached](https://memcached.org/) có thể rất tốn kém. [Connection pooling (nhóm kết nối)](https://en.wikipedia.org/wiki/Connection_pool) có thể giúp ích, bên cạnh việc chuyển sang UDP ở những nơi phù hợp.

TCP hữu ích cho các ứng dụng đòi hỏi độ tin cậy cao nhưng ít khắt khe về thời gian. Một số ví dụ gồm máy chủ web, thông tin cơ sở dữ liệu, SMTP, FTP và SSH.

Dùng TCP thay vì UDP khi:

* Bạn cần toàn bộ dữ liệu đến nơi nguyên vẹn
* Bạn muốn tự động tận dụng tốt nhất thông lượng mạng

### Giao thức gói dữ liệu người dùng (User datagram protocol - UDP)

<p align="center">
  <img src="images/yzDrJtA.jpg">
  <br/>
  <i><a href=http://www.wildbunny.co.uk/blog/2012/10/09/how-to-make-a-multi-player-game-part-1/ title="How to make a multiplayer game">Nguồn: Cách làm một game nhiều người chơi</a></i>
</p>

UDP là giao thức không kết nối (connectionless). Các datagram (tương tự gói tin) chỉ được đảm bảo ở cấp độ datagram. Datagram có thể đến đích không theo thứ tự hoặc hoàn toàn không đến. UDP không hỗ trợ kiểm soát tắc nghẽn. Không có những đảm bảo như TCP, UDP nhìn chung hiệu quả hơn.

UDP có thể phát quảng bá (broadcast), gửi datagram tới tất cả các thiết bị trong mạng con (subnet). Điều này hữu ích với [DHCP](https://en.wikipedia.org/wiki/Dynamic_Host_Configuration_Protocol) vì client chưa nhận được địa chỉ IP, do đó TCP không có cách nào truyền dữ liệu khi chưa có địa chỉ IP.

UDP kém tin cậy hơn nhưng hoạt động tốt trong các trường hợp sử dụng thời gian thực như VoIP, gọi video, streaming và game nhiều người chơi thời gian thực.

Dùng UDP thay vì TCP khi:

* Bạn cần độ trễ thấp nhất
* Dữ liệu đến muộn còn tệ hơn mất dữ liệu
* Bạn muốn tự triển khai cơ chế sửa lỗi của riêng mình

#### Nguồn và đọc thêm: TCP và UDP

* [Lập trình mạng cho game](https://gafferongames.com/post/udp_vs_tcp/ "Networking for game programming")
* [Những khác biệt chính giữa giao thức TCP và UDP](http://www.cyberciti.biz/faq/key-differences-between-tcp-and-udp-protocols/ "Key differences between TCP and UDP protocols")
* [Khác biệt giữa TCP và UDP](http://stackoverflow.com/questions/5970383/difference-between-tcp-and-udp "Difference between TCP and UDP")
* [Giao thức điều khiển truyền vận (TCP)](https://en.wikipedia.org/wiki/Transmission_Control_Protocol "Transmission control protocol")
* [Giao thức gói dữ liệu người dùng (UDP)](https://en.wikipedia.org/wiki/User_Datagram_Protocol "User datagram protocol")
* [Mở rộng memcache tại Facebook](http://www.cs.bu.edu/~jappavoo/jappavoo.github.com/451/papers/memcache-fb.pdf "Scaling memcache at Facebook")

### Gọi thủ tục từ xa (Remote procedure call - RPC)

<p align="center">
  <img src="images/iF4Mkb5.png">
  <br/>
  <i><a href=http://www.puncsky.com/blog/2016-02-13-crack-the-system-design-interview title="Crack the system design interview">Nguồn: Chinh phục phỏng vấn thiết kế hệ thống</a></i>
</p>

Trong RPC, client khiến một thủ tục (procedure) được thực thi trên một không gian địa chỉ khác, thường là một máy chủ từ xa. Thủ tục được viết như thể đó là một lời gọi thủ tục cục bộ, giúp trừu tượng hóa các chi tiết về cách giao tiếp với máy chủ khỏi chương trình client. Các lời gọi từ xa thường chậm hơn và kém tin cậy hơn lời gọi cục bộ, vì vậy việc phân biệt lời gọi RPC với lời gọi cục bộ là hữu ích. Các framework RPC phổ biến gồm [Protobuf](https://developers.google.com/protocol-buffers/), [Thrift](https://thrift.apache.org/) và [Avro](https://avro.apache.org/docs/current/).

RPC là một giao thức request-response:

* **Chương trình client (Client program)** - Gọi thủ tục client stub. Các tham số được đẩy vào stack giống như một lời gọi thủ tục cục bộ.
* **Thủ tục client stub (Client stub procedure)** - Đóng gói (marshal) id thủ tục và các đối số vào một thông điệp request.
* **Mô-đun giao tiếp phía client (Client communication module)** - Hệ điều hành gửi thông điệp từ client tới server.
* **Mô-đun giao tiếp phía server (Server communication module)** - Hệ điều hành chuyển các gói tin đến cho thủ tục server stub.
* **Thủ tục server stub (Server stub procedure)** - Giải nén (unmarshal) kết quả, gọi thủ tục phía server khớp với id thủ tục và truyền các đối số đã cho.
* Phản hồi của server lặp lại các bước trên theo thứ tự ngược lại.

Ví dụ các lời gọi RPC:

```
GET /someoperation?data=anId

POST /anotheroperation
{
  "data":"anId";
  "anotherdata": "another value"
}
```

RPC tập trung vào việc phơi bày (expose) các hành vi. RPC thường được dùng vì lý do hiệu năng trong giao tiếp nội bộ, vì bạn có thể tự thiết kế các lời gọi gốc (native call) để phù hợp hơn với các trường hợp sử dụng của mình.

Chọn một thư viện gốc (native library, hay SDK) khi:

* Bạn biết rõ nền tảng đích của mình.
* Bạn muốn kiểm soát cách "logic" của mình được truy cập.
* Bạn muốn kiểm soát cách xử lý lỗi diễn ra bên ngoài thư viện của mình.
* Hiệu năng và trải nghiệm người dùng cuối là mối quan tâm hàng đầu của bạn.

Các HTTP API tuân theo **REST** có xu hướng được dùng nhiều hơn cho các API công khai.

#### Nhược điểm: RPC

* Client RPC trở nên gắn chặt (tightly coupled) với phần triển khai của dịch vụ.
* Phải định nghĩa một API mới cho mỗi thao tác hoặc trường hợp sử dụng mới.
* Có thể khó gỡ lỗi (debug) RPC.
* Bạn có thể không tận dụng được ngay các công nghệ có sẵn. Ví dụ, có thể cần thêm công sức để đảm bảo [các lời gọi RPC được cache đúng cách](https://web.archive.org/web/20170608193645/http://etherealbits.com/2012/12/debunking-the-myths-of-rpc-rest/) trên các máy chủ cache như [Squid](http://www.squid-cache.org/).

### Chuyển giao trạng thái đại diện (Representational state transfer - REST)

REST là một phong cách kiến trúc áp đặt mô hình client/server, trong đó client thao tác trên một tập tài nguyên do server quản lý. Server cung cấp một biểu diễn (representation) của tài nguyên và các hành động có thể thao tác hoặc lấy về một biểu diễn mới của tài nguyên. Mọi giao tiếp phải là phi trạng thái (stateless) và có thể cache được.

Một giao diện RESTful có bốn đặc tính:

* **Định danh tài nguyên (URI trong HTTP)** - dùng cùng một URI bất kể thao tác nào.
* **Thay đổi thông qua biểu diễn (Động từ trong HTTP)** - dùng động từ (verb), header và body.
* **Thông điệp lỗi tự mô tả (mã trạng thái phản hồi trong HTTP)** - Dùng mã trạng thái (status code), đừng phát minh lại bánh xe.
* **[HATEOAS](http://restcookbook.com/Basics/hateoas/) (giao diện HTML cho HTTP)** - dịch vụ web của bạn nên có thể truy cập đầy đủ từ trình duyệt.

Ví dụ các lời gọi REST:

```
GET /someresources/anId

PUT /someresources/anId
{"anotherdata": "another value"}
```

REST tập trung vào việc phơi bày dữ liệu. Nó giảm thiểu sự phụ thuộc (coupling) giữa client/server và thường được dùng cho các HTTP API công khai. REST sử dụng một phương thức tổng quát và thống nhất hơn để phơi bày tài nguyên thông qua URI, [biểu diễn thông qua header](https://github.com/for-GET/know-your-http-well/blob/master/headers.md), và hành động thông qua các động từ như GET, POST, PUT, DELETE và PATCH. Nhờ tính phi trạng thái, REST rất phù hợp cho việc mở rộng theo chiều ngang và phân vùng.

#### Nhược điểm: REST

* Vì REST tập trung vào việc phơi bày dữ liệu, nó có thể không phù hợp nếu tài nguyên không được tổ chức hoặc truy cập tự nhiên theo một cấu trúc phân cấp đơn giản. Ví dụ, việc trả về tất cả các bản ghi được cập nhật trong giờ qua khớp với một tập sự kiện cụ thể không dễ biểu diễn dưới dạng một đường dẫn (path). Với REST, việc này nhiều khả năng sẽ được triển khai bằng sự kết hợp giữa đường dẫn URI, tham số truy vấn (query parameter) và có thể cả body của request.
* REST thường dựa vào một vài động từ (GET, POST, PUT, DELETE và PATCH), đôi khi không phù hợp với trường hợp sử dụng của bạn. Ví dụ, việc chuyển các tài liệu đã hết hạn vào thư mục lưu trữ có thể không khớp gọn gàng với các động từ này.
* Lấy các tài nguyên phức tạp có cấu trúc phân cấp lồng nhau đòi hỏi nhiều lượt khứ hồi (round trip) giữa client và server để render một view duy nhất, ví dụ lấy nội dung một bài blog và các bình luận của bài đó. Với các ứng dụng di động hoạt động trong điều kiện mạng thay đổi, việc phải thực hiện nhiều lượt khứ hồi như vậy là rất không mong muốn.
* Theo thời gian, nhiều trường hơn có thể được thêm vào response của API và các client cũ sẽ nhận tất cả các trường dữ liệu mới, kể cả những trường chúng không cần; kết quả là kích thước payload bị phình to và dẫn đến độ trễ lớn hơn.

### So sánh lời gọi RPC và REST

| Thao tác | RPC | REST |
|---|---|---|
| Đăng ký (Signup)    | **POST** /signup | **POST** /persons |
| Hủy tài khoản (Resign)    | **POST** /resign<br/>{<br/>"personid": "1234"<br/>} | **DELETE** /persons/1234 |
| Đọc thông tin một người | **GET** /readPerson?personid=1234 | **GET** /persons/1234 |
| Đọc danh sách item của một người | **GET** /readUsersItemsList?personid=1234 | **GET** /persons/1234/items |
| Thêm một item vào danh sách item của một người | **POST** /addItemToUsersItemsList<br/>{<br/>"personid": "1234";<br/>"itemid": "456"<br/>} | **POST** /persons/1234/items<br/>{<br/>"itemid": "456"<br/>} |
| Cập nhật một item    | **POST** /modifyItem<br/>{<br/>"itemid": "456";<br/>"key": "value"<br/>} | **PUT** /items/456<br/>{<br/>"key": "value"<br/>} |
| Xóa một item | **POST** /removeItem<br/>{<br/>"itemid": "456"<br/>} | **DELETE** /items/456 |

<p align="center">
  <i><a href=https://apihandyman.io/do-you-really-know-why-you-prefer-rest-over-rpc/ title="Do you really know why you prefer REST over RPC">Nguồn: Bạn có thực sự biết vì sao mình chọn REST thay vì RPC?</a></i>
</p>

#### Nguồn và đọc thêm: REST và RPC

* [Bạn có thực sự biết vì sao mình chọn REST thay vì RPC?](https://apihandyman.io/do-you-really-know-why-you-prefer-rest-over-rpc/ "Do you really know why you prefer REST over RPC")
* [Khi nào cách tiếp cận kiểu RPC phù hợp hơn REST?](http://programmers.stackexchange.com/a/181186 "When are RPC-ish approaches more appropriate than REST?")
* [REST và JSON-RPC](http://stackoverflow.com/questions/15056878/rest-vs-json-rpc "REST vs JSON-RPC")
* [Phá bỏ những lầm tưởng về RPC và REST](https://web.archive.org/web/20170608193645/http://etherealbits.com/2012/12/debunking-the-myths-of-rpc-rest/ "Debunking the myths of RPC and REST")
* [Nhược điểm khi dùng REST là gì](https://www.quora.com/What-are-the-drawbacks-of-using-RESTful-APIs "What are the drawbacks of using REST")
* [Chinh phục phỏng vấn thiết kế hệ thống](http://www.puncsky.com/blog/2016-02-13-crack-the-system-design-interview "Crack the system design interview")
* [Thrift](https://code.facebook.com/posts/1468950976659943/)
* [Vì sao dùng REST thay vì RPC cho giao tiếp nội bộ](http://arstechnica.com/civis/viewtopic.php?t=1190508 "Why REST for internal use and not RPC")

## Bảo mật (Security)

Phần này có thể cần được cập nhật thêm. Hãy cân nhắc [đóng góp](#đóng-góp)!

Bảo mật là một chủ đề rộng. Trừ khi bạn có kinh nghiệm đáng kể, có nền tảng về bảo mật, hoặc đang ứng tuyển vào vị trí đòi hỏi kiến thức bảo mật, có lẽ bạn sẽ không cần biết nhiều hơn những điều cơ bản sau:

* Mã hóa dữ liệu khi truyền (in transit) và khi lưu trữ (at rest).
* Làm sạch (sanitize) mọi đầu vào của người dùng hoặc mọi tham số đầu vào được phơi bày cho người dùng để ngăn chặn [XSS](https://en.wikipedia.org/wiki/Cross-site_scripting) và [SQL injection](https://en.wikipedia.org/wiki/SQL_injection).
* Sử dụng truy vấn tham số hóa (parameterized query) để ngăn chặn SQL injection.
* Áp dụng nguyên tắc [đặc quyền tối thiểu (least privilege)](https://en.wikipedia.org/wiki/Principle_of_least_privilege).

### Nguồn và đọc thêm

* [Danh sách kiểm tra bảo mật API](https://github.com/shieldfy/API-Security-Checklist "API security checklist")
* [Hướng dẫn bảo mật cho lập trình viên](https://github.com/FallibleInc/security-guide-for-developers "Security guide for developers")
* [OWASP Top 10](https://www.owasp.org/index.php/OWASP_Top_Ten_Cheat_Sheet "OWASP top ten")

## Phụ lục (Appendix)

Đôi khi bạn sẽ được yêu cầu thực hiện các phép ước lượng nhanh ("back-of-the-envelope"). Ví dụ, bạn có thể cần xác định mất bao lâu để tạo 100 ảnh thu nhỏ (thumbnail) từ đĩa, hoặc một cấu trúc dữ liệu sẽ chiếm bao nhiêu bộ nhớ. **Bảng lũy thừa của 2** và **Các con số về độ trễ mà mọi lập trình viên nên biết** là những tài liệu tham khảo tiện lợi.

### Bảng lũy thừa của 2 (Powers of two table)

```
Lũy thừa       Giá trị chính xác   Giá trị xấp xỉ      Bytes
---------------------------------------------------------------
7                             128
8                             256
10                           1024   1 nghìn              1 KB
16                         65,536                       64 KB
20                      1,048,576   1 triệu              1 MB
30                  1,073,741,824   1 tỷ                 1 GB
32                  4,294,967,296                        4 GB
40              1,099,511,627,776   1 nghìn tỷ           1 TB
```

#### Nguồn và đọc thêm

* [Lũy thừa của 2](https://en.wikipedia.org/wiki/Power_of_two "Powers of two")

### Các con số về độ trễ mà mọi lập trình viên nên biết

```
Bảng so sánh độ trễ (Latency Comparison Numbers)
-----------------------------------------------
Truy cập cache L1                                   0.5 ns
Dự đoán rẽ nhánh sai                                5   ns
Truy cập cache L2                                   7   ns                      gấp 14 lần cache L1
Khóa/mở khóa mutex                                 25   ns
Truy cập bộ nhớ chính                             100   ns                      gấp 20 lần cache L2, 200 lần cache L1
Nén 1K byte bằng Zippy                         10,000   ns       10 us
Gửi 1 KB qua mạng 1 Gbps                       10,000   ns       10 us
Đọc ngẫu nhiên 4 KB từ SSD*                   150,000   ns      150 us          SSD ~1GB/giây
Đọc tuần tự 1 MB từ bộ nhớ                    250,000   ns      250 us
Khứ hồi trong cùng trung tâm dữ liệu          500,000   ns      500 us
Đọc tuần tự 1 MB từ SSD*                    1,000,000   ns    1,000 us    1 ms  SSD ~1GB/giây, gấp 4 lần bộ nhớ
Tìm kiếm (seek) trên HDD                   10,000,000   ns   10,000 us   10 ms  gấp 20 lần khứ hồi trong trung tâm dữ liệu
Đọc tuần tự 1 MB qua mạng 1 Gbps           10,000,000   ns   10,000 us   10 ms  gấp 40 lần bộ nhớ, 10 lần SSD
Đọc tuần tự 1 MB từ HDD                    30,000,000   ns   30,000 us   30 ms  gấp 120 lần bộ nhớ, 30 lần SSD
Gửi gói tin CA->Hà Lan->CA                150,000,000   ns  150,000 us  150 ms

Ghi chú
-------
1 ns = 10^-9 giây
1 us = 10^-6 giây = 1,000 ns
1 ms = 10^-3 giây = 1,000 us = 1,000,000 ns
CA = California
```

Các chỉ số tiện dụng rút ra từ những con số trên:

* Đọc tuần tự từ HDD với tốc độ 30 MB/s
* Đọc tuần tự từ Ethernet 1 Gbps với tốc độ 100 MB/s
* Đọc tuần tự từ SSD với tốc độ 1 GB/s
* Đọc tuần tự từ bộ nhớ chính với tốc độ 4 GB/s
* 6-7 lượt khứ hồi vòng quanh thế giới mỗi giây
* 2.000 lượt khứ hồi mỗi giây trong một trung tâm dữ liệu

#### Trực quan hóa các con số về độ trễ

![](https://camo.githubusercontent.com/77f72259e1eb58596b564d1ad823af1853bc60a3/687474703a2f2f692e696d6775722e636f6d2f6b307431652e706e67)

#### Nguồn và đọc thêm

* [Các con số về độ trễ mà mọi lập trình viên nên biết - 1](https://gist.github.com/jboner/2841832 "Latency numbers every programmer should know - 1")
* [Các con số về độ trễ mà mọi lập trình viên nên biết - 2](https://gist.github.com/hellerbarde/2843375 "Latency numbers every programmer should know - 2")
* [Thiết kế, bài học và lời khuyên từ việc xây dựng hệ thống phân tán lớn](http://www.cs.cornell.edu/projects/ladis2009/talks/dean-keynote-ladis2009.pdf "Designs, lessons, and advice from building large distributed systems")
* [Lời khuyên kỹ thuật phần mềm từ việc xây dựng hệ thống phân tán quy mô lớn](https://static.googleusercontent.com/media/research.google.com/en//people/jeff/stanford-295-talk.pdf "Software Engineering Advice from Building Large-Scale Distributed Systems")

### Các câu hỏi phỏng vấn thiết kế hệ thống bổ sung

> Các câu hỏi phỏng vấn thiết kế hệ thống phổ biến, kèm liên kết tới tài liệu hướng dẫn cách giải từng câu.

| Câu hỏi | Tài liệu tham khảo |
|---|---|
| Thiết kế một dịch vụ đồng bộ file như Dropbox | [youtube.com](https://www.youtube.com/watch?v=PE4gwstWhmc) |
| Thiết kế một công cụ tìm kiếm như Google | [queue.acm.org](http://queue.acm.org/detail.cfm?id=988407)<br/>[stackexchange.com](http://programmers.stackexchange.com/questions/38324/interview-question-how-would-you-implement-google-search)<br/>[ardendertat.com](http://www.ardendertat.com/2012/01/11/implementing-search-engines/)<br/>[stanford.edu](http://infolab.stanford.edu/~backrub/google.html) |
| Thiết kế một web crawler có khả năng mở rộng như Google | [quora.com](https://www.quora.com/How-can-I-build-a-web-crawler-from-scratch) |
| Thiết kế Google Docs | [code.google.com](https://code.google.com/p/google-mobwrite/)<br/>[neil.fraser.name](https://neil.fraser.name/writing/sync/) |
| Thiết kế một kho key-value như Redis | [codecapsule.com](http://codecapsule.com/2012/11/07/ikvs-implementing-a-key-value-store-table-of-contents/)<br/>[allthingsdistributed.com](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) |
| Thiết kế một hệ thống cache như Memcached | [slideshare.net](http://www.slideshare.net/oemebamo/introduction-to-memcached) |
| Thiết kế một hệ thống gợi ý (recommendation) như của Amazon | [hulu.com](https://web.archive.org/web/20170406065247/http://tech.hulu.com/blog/2011/09/19/recommendation-system.html)<br/>[ijcai13.org](http://ijcai13.org/files/tutorial_slides/td3.pdf) |
| Thiết kế một hệ thống rút gọn URL (tinyurl) như Bitly | [n00tc0d3r.blogspot.com](http://n00tc0d3r.blogspot.com/) |
| Thiết kế một ứng dụng chat như WhatsApp | [highscalability.com](http://highscalability.com/blog/2014/2/26/the-whatsapp-architecture-facebook-bought-for-19-billion.html)
| Thiết kế một hệ thống chia sẻ ảnh như Instagram | [highscalability.com](http://highscalability.com/flickr-architecture)<br/>[highscalability.com](http://highscalability.com/blog/2011/12/6/instagram-architecture-14-million-users-terabytes-of-photos.html) |
| Thiết kế chức năng news feed của Facebook | [quora.com](http://www.quora.com/What-are-best-practices-for-building-something-like-a-News-Feed)<br/>[quora.com](http://www.quora.com/Activity-Streams/What-are-the-scaling-issues-to-keep-in-mind-while-developing-a-social-network-feed)<br/>[slideshare.net](http://www.slideshare.net/danmckinley/etsy-activity-feeds-architecture) |
| Thiết kế chức năng timeline của Facebook | [facebook.com](https://www.facebook.com/note.php?note_id=10150468255628920)<br/>[highscalability.com](http://highscalability.com/blog/2012/1/23/facebook-timeline-brought-to-you-by-the-power-of-denormaliza.html) |
| Thiết kế chức năng chat của Facebook | [erlang-factory.com](http://www.erlang-factory.com/upload/presentations/31/EugeneLetuchy-ErlangatFacebook.pdf)<br/>[facebook.com](https://www.facebook.com/note.php?note_id=14218138919&id=9445547199&index=0) |
| Thiết kế chức năng tìm kiếm đồ thị (graph search) như của Facebook | [facebook.com](https://www.facebook.com/notes/facebook-engineering/under-the-hood-building-out-the-infrastructure-for-graph-search/10151347573598920)<br/>[facebook.com](https://www.facebook.com/notes/facebook-engineering/under-the-hood-indexing-and-ranking-in-graph-search/10151361720763920)<br/>[facebook.com](https://www.facebook.com/notes/facebook-engineering/under-the-hood-the-natural-language-interface-of-graph-search/10151432733048920) |
| Thiết kế một mạng phân phối nội dung như CloudFlare | [figshare.com](https://figshare.com/articles/Globally_distributed_content_delivery/6605972) |
| Thiết kế một hệ thống chủ đề thịnh hành (trending topic) như của Twitter | [michael-noll.com](http://www.michael-noll.com/blog/2013/01/18/implementing-real-time-trending-topics-in-storm/)<br/>[snikolov .wordpress.com](http://snikolov.wordpress.com/2012/11/14/early-detection-of-twitter-trends/) |
| Thiết kế một hệ thống sinh ID ngẫu nhiên | [blog.twitter.com](https://blog.twitter.com/2010/announcing-snowflake)<br/>[github.com](https://github.com/twitter/snowflake/) |
| Trả về top k request trong một khoảng thời gian | [cs.ucsb.edu](https://www.cs.ucsb.edu/sites/default/files/documents/2005-23.pdf)<br/>[wpi.edu](http://davis.wpi.edu/xmdv/docs/EDBT11-diyang.pdf) |
| Thiết kế một hệ thống phục vụ dữ liệu từ nhiều trung tâm dữ liệu | [highscalability.com](http://highscalability.com/blog/2009/8/24/how-google-serves-data-from-multiple-datacenters.html) |
| Thiết kế một game bài trực tuyến nhiều người chơi | [indieflashblog.com](https://web.archive.org/web/20180929181117/http://www.indieflashblog.com/how-to-create-an-asynchronous-multiplayer-game.html)<br/>[buildnewgames.com](http://buildnewgames.com/real-time-multiplayer/) |
| Thiết kế một hệ thống thu gom rác (garbage collection) | [stuffwithstuff.com](http://journal.stuffwithstuff.com/2013/12/08/babys-first-garbage-collector/)<br/>[washington.edu](http://courses.cs.washington.edu/courses/csep521/07wi/prj/rick.pdf) |
| Thiết kế một bộ giới hạn tần suất gọi API (API rate limiter) | [https://stripe.com/blog/](https://stripe.com/blog/rate-limiters) |
| Thiết kế một sàn giao dịch chứng khoán (như NASDAQ hoặc Binance) | [Jane Street](https://youtu.be/b1e4t2k2KJY)<br/>[Triển khai bằng Golang](https://around25.com/blog/building-a-trading-engine-for-a-crypto-exchange/ "Golang Implementation")<br/>[Triển khai bằng Go](http://bhomnick.net/building-a-simple-limit-order-in-go/ "Go Implementation") |
| Thêm một câu hỏi thiết kế hệ thống | [Đóng góp](#đóng-góp) |

### Kiến trúc thực tế (Real world architectures)

> Các bài viết về cách các hệ thống trong thực tế được thiết kế.

<p align="center">
  <img src="images/TcUo2fw.png">
  <br/>
  <i><a href=https://www.infoq.com/presentations/Twitter-Timeline-Scalability title="Twitter timelines at scale">Nguồn: Timeline của Twitter ở quy mô lớn</a></i>
</p>

**Đừng tập trung vào những chi tiết vụn vặt trong các bài viết sau, thay vào đó:**

* Xác định các nguyên lý chung, các công nghệ và mô hình phổ biến trong những bài viết này
* Tìm hiểu mỗi thành phần giải quyết vấn đề gì, nó hoạt động tốt ở đâu và không phù hợp ở đâu
* Xem lại các bài học kinh nghiệm

|Loại | Hệ thống | Tài liệu tham khảo |
|---|---|---|
| Xử lý dữ liệu | **MapReduce** - Xử lý dữ liệu phân tán của Google | [research.google.com](http://static.googleusercontent.com/media/research.google.com/zh-CN/us/archive/mapreduce-osdi04.pdf) |
| Xử lý dữ liệu | **Spark** - Xử lý dữ liệu phân tán của Databricks | [slideshare.net](http://www.slideshare.net/AGrishchenko/apache-spark-architecture) |
| Xử lý dữ liệu | **Storm** - Xử lý dữ liệu phân tán của Twitter | [slideshare.net](http://www.slideshare.net/previa/storm-16094009) |
| | | |
| Kho dữ liệu | **Bigtable** - Cơ sở dữ liệu hướng cột phân tán của Google | [harvard.edu](http://www.read.seas.harvard.edu/~kohler/class/cs239-w08/chang06bigtable.pdf) |
| Kho dữ liệu | **HBase** - Bản triển khai mã nguồn mở của Bigtable | [slideshare.net](http://www.slideshare.net/alexbaranau/intro-to-hbase) |
| Kho dữ liệu | **Cassandra** - Cơ sở dữ liệu hướng cột phân tán của Facebook | [slideshare.net](http://www.slideshare.net/planetcassandra/cassandra-introduction-features-30103666)
| Kho dữ liệu | **DynamoDB** - Cơ sở dữ liệu hướng tài liệu của Amazon | [harvard.edu](http://www.read.seas.harvard.edu/~kohler/class/cs239-w08/decandia07dynamo.pdf) |
| Kho dữ liệu | **MongoDB** - Cơ sở dữ liệu hướng tài liệu | [slideshare.net](http://www.slideshare.net/mdirolf/introduction-to-mongodb) |
| Kho dữ liệu | **Spanner** - Cơ sở dữ liệu phân tán toàn cầu của Google | [research.google.com](http://research.google.com/archive/spanner-osdi2012.pdf) |
| Kho dữ liệu | **Memcached** - Hệ thống cache bộ nhớ phân tán | [slideshare.net](http://www.slideshare.net/oemebamo/introduction-to-memcached) |
| Kho dữ liệu | **Redis** - Hệ thống cache bộ nhớ phân tán có hỗ trợ lưu trữ bền vững và nhiều kiểu giá trị | [slideshare.net](http://www.slideshare.net/dvirsky/introduction-to-redis) |
| | | |
| Hệ thống file | **Google File System (GFS)** - Hệ thống file phân tán | [research.google.com](http://static.googleusercontent.com/media/research.google.com/zh-CN/us/archive/gfs-sosp2003.pdf) |
| Hệ thống file | **Hadoop File System (HDFS)** - Bản triển khai mã nguồn mở của GFS | [apache.org](http://hadoop.apache.org/docs/stable/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html) |
| | | |
| Khác | **Chubby** - Dịch vụ khóa (lock service) cho các hệ thống phân tán liên kết lỏng của Google | [research.google.com](http://static.googleusercontent.com/external_content/untrusted_dlcp/research.google.com/en/us/archive/chubby-osdi06.pdf) |
| Khác | **Dapper** - Hạ tầng truy vết (tracing) cho các hệ thống phân tán | [research.google.com](http://static.googleusercontent.com/media/research.google.com/en//pubs/archive/36356.pdf)
| Khác | **Kafka** - Hàng đợi thông điệp pub/sub của LinkedIn | [slideshare.net](http://www.slideshare.net/mumrah/kafka-talk-tri-hug) |
| Khác | **Zookeeper** - Hạ tầng và dịch vụ tập trung hỗ trợ đồng bộ hóa | [slideshare.net](http://www.slideshare.net/sauravhaloi/introduction-to-apache-zookeeper) |
| | Thêm một kiến trúc | [Đóng góp](#đóng-góp) |

### Kiến trúc của các công ty (Company architectures)

*Tên bài viết đã được dịch sang tiếng Việt; tiêu đề gốc tiếng Anh xuất hiện khi rê chuột lên liên kết.*

| Công ty | Tài liệu tham khảo |
|---|---|
| Amazon | [Kiến trúc Amazon](http://highscalability.com/amazon-architecture "Amazon architecture") |
| Cinchcast | [Sản xuất 1.500 giờ âm thanh mỗi ngày](http://highscalability.com/blog/2012/7/16/cinchcast-architecture-producing-1500-hours-of-audio-every-d.html "Producing 1,500 hours of audio every day") |
| DataSift | [Khai phá dữ liệu thời gian thực ở mức 120.000 tweet mỗi giây](http://highscalability.com/blog/2011/11/29/datasift-architecture-realtime-datamining-at-120000-tweets-p.html "Realtime datamining At 120,000 tweets per second") |
| Dropbox | [Chúng tôi đã mở rộng Dropbox như thế nào](https://www.youtube.com/watch?v=PE4gwstWhmc "How we've scaled Dropbox") |
| ESPN | [Vận hành ở mức 100.000 "duh nuh nuh" mỗi giây](http://highscalability.com/blog/2013/11/4/espns-architecture-at-scale-operating-at-100000-duh-nuh-nuhs.html "Operating At 100,000 duh nuh nuhs per second") |
| Google | [Kiến trúc Google](http://highscalability.com/google-architecture "Google architecture") |
| Instagram | [14 triệu người dùng, hàng terabyte ảnh](http://highscalability.com/blog/2011/12/6/instagram-architecture-14-million-users-terabytes-of-photos.html "14 million users, terabytes of photos")<br/>[Điều gì vận hành Instagram](http://instagram-engineering.tumblr.com/post/13649370142/what-powers-instagram-hundreds-of-instances "What powers Instagram") |
| Justin.tv | [Kiến trúc phát video trực tiếp của Justin.tv](http://highscalability.com/blog/2010/3/16/justintvs-live-video-broadcasting-architecture.html "Justin.Tv's live video broadcasting architecture") |
| Facebook | [Mở rộng memcached tại Facebook](https://cs.uwaterloo.ca/~brecht/courses/854-Emerging-2014/readings/key-value/fb-memcached-nsdi-2013.pdf "Scaling memcached at Facebook")<br/>[TAO: kho dữ liệu phân tán cho đồ thị xã hội của Facebook](https://cs.uwaterloo.ca/~brecht/courses/854-Emerging-2014/readings/data-store/tao-facebook-distributed-datastore-atc-2013.pdf "TAO: Facebook’s distributed data store for the social graph")<br/>[Hệ thống lưu trữ ảnh của Facebook](https://www.usenix.org/legacy/event/osdi10/tech/full_papers/Beaver.pdf "Facebook’s photo storage")<br/>[Cách Facebook phát trực tiếp tới 800.000 người xem đồng thời](http://highscalability.com/blog/2016/6/27/how-facebook-live-streams-to-800000-simultaneous-viewers.html "How Facebook Live Streams To 800,000 Simultaneous Viewers") |
| Flickr | [Kiến trúc Flickr](http://highscalability.com/flickr-architecture "Flickr architecture") |
| Mailbox | [Từ 0 đến một triệu người dùng trong 6 tuần](http://highscalability.com/blog/2013/6/18/scaling-mailbox-from-0-to-one-million-users-in-6-weeks-and-1.html "From 0 to one million users in 6 weeks") |
| Netflix | [Góc nhìn 360 độ về toàn bộ stack của Netflix](http://highscalability.com/blog/2015/11/9/a-360-degree-view-of-the-entire-netflix-stack.html "A 360 Degree View Of The Entire Netflix Stack")<br/>[Netflix: Điều gì xảy ra khi bạn nhấn Play?](http://highscalability.com/blog/2017/12/11/netflix-what-happens-when-you-press-play.html "Netflix: What Happens When You Press Play?") |
| Pinterest | [Từ 0 đến hàng chục tỷ lượt xem trang mỗi tháng](http://highscalability.com/blog/2013/4/15/scaling-pinterest-from-0-to-10s-of-billions-of-page-views-a.html "From 0 To 10s of billions of page views a month")<br/>[18 triệu khách truy cập, tăng trưởng 10 lần, 12 nhân viên](http://highscalability.com/blog/2012/5/21/pinterest-architecture-update-18-million-visitors-10x-growth.html "18 million visitors, 10x growth, 12 employees") |
| Playfish | [50 triệu người dùng hàng tháng và vẫn đang tăng](http://highscalability.com/blog/2010/9/21/playfishs-social-gaming-architecture-50-million-monthly-user.html "50 million monthly users and growing") |
| PlentyOfFish | [Kiến trúc PlentyOfFish](http://highscalability.com/plentyoffish-architecture "PlentyOfFish architecture") |
| Salesforce | [Cách họ xử lý 1,3 tỷ giao dịch mỗi ngày](http://highscalability.com/blog/2013/9/23/salesforce-architecture-how-they-handle-13-billion-transacti.html "How they handle 1.3 billion transactions a day") |
| Stack Overflow | [Kiến trúc Stack Overflow](http://highscalability.com/blog/2009/8/5/stack-overflow-architecture.html "Stack Overflow architecture") |
| TripAdvisor | [40 triệu khách truy cập, 200 triệu lượt xem trang động, 30 TB dữ liệu](http://highscalability.com/blog/2011/6/27/tripadvisor-architecture-40m-visitors-200m-dynamic-page-view.html "40M visitors, 200M dynamic page views, 30TB data") |
| Tumblr | [15 tỷ lượt xem trang mỗi tháng](http://highscalability.com/blog/2012/2/13/tumblr-architecture-15-billion-page-views-a-month-and-harder.html "15 billion page views a month") |
| Twitter | [Làm Twitter nhanh hơn 10.000%](http://highscalability.com/scaling-twitter-making-twitter-10000-percent-faster "Making Twitter 10000 percent faster")<br/>[Lưu 250 triệu tweet mỗi ngày bằng MySQL](http://highscalability.com/blog/2011/12/19/how-twitter-stores-250-million-tweets-a-day-using-mysql.html "Storing 250 million tweets a day using MySQL")<br/>[150 triệu người dùng hoạt động, 300 nghìn QPS, luồng firehose 22 MB/s](http://highscalability.com/blog/2013/7/8/the-architecture-twitter-uses-to-deal-with-150m-active-users.html "150M active users, 300K QPS, a 22 MB/S firehose")<br/>[Timeline ở quy mô lớn](https://www.infoq.com/presentations/Twitter-Timeline-Scalability "Timelines at scale")<br/>[Dữ liệu lớn và nhỏ tại Twitter](https://www.youtube.com/watch?v=5cKTP36HVgI "Big and small data at Twitter")<br/>[Vận hành tại Twitter: mở rộng vượt 100 triệu người dùng](https://www.youtube.com/watch?v=z8LU0Cj6BOU "Operations at Twitter: scaling beyond 100 million users")<br/>[Cách Twitter xử lý 3.000 ảnh mỗi giây](http://highscalability.com/blog/2016/4/20/how-twitter-handles-3000-images-per-second.html "How Twitter Handles 3,000 Images Per Second") |
| Uber | [Cách Uber mở rộng nền tảng thị trường thời gian thực](http://highscalability.com/blog/2015/9/14/how-uber-scales-their-real-time-market-platform.html "How Uber scales their real-time market platform")<br/>[Bài học khi mở rộng Uber lên 2000 kỹ sư, 1000 dịch vụ và 8000 Git repository](http://highscalability.com/blog/2016/10/12/lessons-learned-from-scaling-uber-to-2000-engineers-1000-ser.html "Lessons Learned From Scaling Uber To 2000 Engineers, 1000 Services, And 8000 Git Repositories") |
| WhatsApp | [Kiến trúc WhatsApp mà Facebook mua với giá 19 tỷ USD](http://highscalability.com/blog/2014/2/26/the-whatsapp-architecture-facebook-bought-for-19-billion.html "The WhatsApp architecture Facebook bought for $19 billion") |
| YouTube | [Khả năng mở rộng của YouTube](https://www.youtube.com/watch?v=w5WVu624fY8 "YouTube scalability")<br/>[Kiến trúc YouTube](http://highscalability.com/youtube-architecture "YouTube architecture") |

### Blog kỹ thuật của các công ty (Company engineering blogs)

> Kiến trúc của các công ty mà bạn sắp phỏng vấn.
>
> Các câu hỏi bạn gặp có thể thuộc cùng lĩnh vực.

* [Blog kỹ thuật Airbnb](http://nerds.airbnb.com/ "Airbnb Engineering")
* [Blog lập trình viên Atlassian](https://developer.atlassian.com/blog/ "Atlassian Developers")
* [Blog AWS](https://aws.amazon.com/blogs/aws/ "AWS Blog")
* [Blog kỹ thuật Bitly](http://word.bitly.com/ "Bitly Engineering Blog")
* [Blog Box](https://blog.box.com/blog/category/engineering "Box Blogs")
* [Blog lập trình viên Cloudera](http://blog.cloudera.com/ "Cloudera Developer Blog")
* [Blog công nghệ Dropbox](https://tech.dropbox.com/ "Dropbox Tech Blog")
* [Kỹ thuật tại Quora](https://www.quora.com/q/quoraengineering "Engineering at Quora")
* [Blog công nghệ eBay](http://www.ebaytechblog.com/ "Ebay Tech Blog")
* [Blog công nghệ Evernote](https://blog.evernote.com/tech/ "Evernote Tech Blog")
* [Etsy Code as Craft (blog kỹ thuật Etsy)](http://codeascraft.com/ "Etsy Code as Craft")
* [Blog kỹ thuật Facebook](https://www.facebook.com/Engineering "Facebook Engineering")
* [Flickr Code (blog kỹ thuật Flickr)](http://code.flickr.net/ "Flickr Code")
* [Blog kỹ thuật Foursquare](http://engineering.foursquare.com/ "Foursquare Engineering Blog")
* [Blog kỹ thuật GitHub](https://github.blog/category/engineering "GitHub Engineering Blog")
* [Blog nghiên cứu Google](http://googleresearch.blogspot.com/ "Google Research Blog")
* [Blog kỹ thuật Groupon](https://engineering.groupon.com/ "Groupon Engineering Blog")
* [Blog kỹ thuật Heroku](https://engineering.heroku.com/ "Heroku Engineering Blog")
* [Blog kỹ thuật HubSpot](http://product.hubspot.com/blog/topic/engineering "Hubspot Engineering Blog")
* [High Scalability (blog về khả năng mở rộng)](http://highscalability.com/ "High Scalability")
* [Blog kỹ thuật Instagram](http://instagram-engineering.tumblr.com/ "Instagram Engineering")
* [Blog phần mềm Intel](https://software.intel.com/en-us/blogs/ "Intel Software Blog")
* [Blog công nghệ Jane Street](https://blogs.janestreet.com/category/ocaml/ "Jane Street Tech Blog")
* [Blog kỹ thuật LinkedIn](http://engineering.linkedin.com/blog "LinkedIn Engineering")
* [Blog kỹ thuật Microsoft](https://engineering.microsoft.com/ "Microsoft Engineering")
* [Blog kỹ thuật Python của Microsoft](https://blogs.msdn.microsoft.com/pythonengineering/ "Microsoft Python Engineering")
* [Blog công nghệ Netflix](http://techblog.netflix.com/ "Netflix Tech Blog")
* [Blog lập trình viên PayPal](https://developer.paypal.com/community/blog/ "Paypal Developer Blog")
* [Blog kỹ thuật Pinterest](https://medium.com/@Pinterest_Engineering "Pinterest Engineering Blog")
* [Blog Reddit](http://www.redditblog.com/ "Reddit Blog")
* [Blog kỹ thuật Salesforce](https://developer.salesforce.com/blogs/engineering/ "Salesforce Engineering Blog")
* [Blog kỹ thuật Slack](https://slack.engineering/ "Slack Engineering Blog")
* [Spotify Labs (blog kỹ thuật Spotify)](https://labs.spotify.com/ "Spotify Labs")
* [Blog kỹ thuật Stripe](https://stripe.com/blog/engineering "Stripe Engineering Blog")
* [Blog kỹ thuật Twilio](http://www.twilio.com/engineering "Twilio Engineering Blog")
* [Blog kỹ thuật Twitter](https://blog.twitter.com/engineering/ "Twitter Engineering")
* [Blog kỹ thuật Uber](http://eng.uber.com/ "Uber Engineering Blog")
* [Blog kỹ thuật Yahoo](http://yahooeng.tumblr.com/ "Yahoo Engineering Blog")
* [Blog kỹ thuật Yelp](http://engineeringblog.yelp.com/ "Yelp Engineering Blog")
* [Blog kỹ thuật Zynga](https://www.zynga.com/blogs/engineering "Zynga Engineering Blog")

#### Nguồn và đọc thêm

Bạn muốn thêm một blog? Để tránh trùng lặp công sức, hãy cân nhắc thêm blog của công ty bạn vào repo sau:

* [kilimchoi/engineering-blogs](https://github.com/kilimchoi/engineering-blogs)

## Đang phát triển (Under development)

Bạn muốn thêm một phần mới hoặc giúp hoàn thiện một phần đang dang dở? [Hãy đóng góp](#đóng-góp)!

* Tính toán phân tán với MapReduce
* Băm nhất quán (Consistent hashing)
* Scatter gather (phân tán - thu thập)
* [Đóng góp](#đóng-góp)

## Ghi công (Credits)

Ghi công và nguồn tham khảo được cung cấp xuyên suốt repo này.

Xin đặc biệt cảm ơn:

* [Hired in tech (quy trình thiết kế hệ thống)](http://www.hiredintech.com/system-design/the-system-design-process/ "Hired in tech")
* [Cracking the Coding Interview (sách luyện phỏng vấn lập trình)](https://www.amazon.com/dp/0984782850/ "Cracking the coding interview")
* [High Scalability (blog về khả năng mở rộng)](http://highscalability.com/ "High scalability")
* [checkcheckzz/system-design-interview](https://github.com/checkcheckzz/system-design-interview)
* [shashank88/system_design](https://github.com/shashank88/system_design)
* [mmcgrana/services-engineering](https://github.com/mmcgrana/services-engineering)
* [Tóm tắt nhanh (cheat sheet) về thiết kế hệ thống](https://gist.github.com/vasanthk/485d1c25737e8e72759f "System design cheat sheet")
* [Danh sách tài liệu đọc về hệ thống phân tán](http://dancres.github.io/Pages/ "A distributed systems reading list")
* [Chinh phục phỏng vấn thiết kế hệ thống](http://www.puncsky.com/blog/2016-02-13-crack-the-system-design-interview "Cracking the system design interview")

## Thông tin liên hệ (Contact info)

*Phần này là lời của tác giả gốc, Donne Martin:*

Bạn cứ thoải mái liên hệ với tôi để thảo luận về bất kỳ vấn đề, câu hỏi hoặc ý kiến nào.

Thông tin liên hệ của tôi có trên [trang GitHub](https://github.com/donnemartin) của tôi.

*Lưu ý của bản dịch: các vấn đề liên quan riêng đến bản dịch tiếng Việt nên được gửi tới người duy trì bản dịch, không phải tác giả gốc.*

## Giấy phép (License)

*I am providing code and resources in this repository to you under an open source license.  Because this is my personal repository, the license you receive to my code and resources is from me and not my employer (Facebook).*

*(Bản dịch: Tôi cung cấp mã nguồn và tài liệu trong repository này cho bạn theo một giấy phép mã nguồn mở. Vì đây là repository cá nhân của tôi, giấy phép bạn nhận được đối với mã nguồn và tài liệu của tôi là từ tôi chứ không phải từ chủ lao động của tôi (Facebook).)*

    Copyright 2017 Donne Martin

    Creative Commons Attribution 4.0 International License (CC BY 4.0)

    http://creativecommons.org/licenses/by/4.0/

*Ghi chú về bản dịch: Bản dịch tiếng Việt này là một tác phẩm phái sinh (adaptation) của System Design Primer, được phân phối theo cùng giấy phép CC BY 4.0. Bản quyền nội dung gốc thuộc về Donne Martin. Bản dịch có thể chứa sai sót; trong trường hợp có khác biệt, [bản gốc tiếng Anh](https://github.com/donnemartin/system-design-primer) là nguồn tham chiếu chính xác. Văn bản pháp lý đầy đủ của giấy phép: [LICENSE.txt](LICENSE.txt).*
