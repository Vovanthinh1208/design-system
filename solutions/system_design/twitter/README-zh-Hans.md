# Thiết kế dòng thời gian (timeline) và tìm kiếm của Twitter

> **Ghi chú về file này:** `README-zh-Hans.md` vốn là bản dịch tiếng Trung giản thể của lời giải này. Trong fork này, file đã được Việt hóa và có nội dung giống [README.md](README.md), dựa trên phiên bản tiếng Anh mới nhất. Bản tiếng Trung gốc: [README-zh-Hans.md trên repository gốc](https://github.com/donnemartin/system-design-primer/blob/master/system_design/twitter/README-zh-Hans.md).

*Lưu ý: Tài liệu này liên kết trực tiếp tới các phần liên quan trong [các chủ đề thiết kế hệ thống](../../../README.md#mục-lục-các-chủ-đề-thiết-kế-hệ-thống) để tránh trùng lặp. Hãy tham khảo nội dung được liên kết để biết các điểm thảo luận chung, các sự đánh đổi và các phương án thay thế.*

**Thiết kế news feed của Facebook** và **Thiết kế tìm kiếm của Facebook** là các câu hỏi tương tự.

## Bước 1: Phác thảo các trường hợp sử dụng và ràng buộc

> Thu thập yêu cầu và xác định phạm vi bài toán.
> Đặt câu hỏi để làm rõ các trường hợp sử dụng và ràng buộc.
> Thảo luận về các giả định.

Vì không có người phỏng vấn để trả lời các câu hỏi làm rõ, chúng ta sẽ tự định nghĩa một số trường hợp sử dụng và ràng buộc.

### Các trường hợp sử dụng (Use cases)

#### Chúng ta sẽ giới hạn bài toán, chỉ xử lý các trường hợp sử dụng sau

* **Người dùng** đăng một tweet
    * **Dịch vụ** đẩy tweet tới những người theo dõi (follower), gửi thông báo đẩy (push notification) và email
* **Người dùng** xem user timeline (hoạt động của chính người dùng đó)
* **Người dùng** xem home timeline (hoạt động của những người mà người dùng đang theo dõi)
* **Người dùng** tìm kiếm theo từ khóa
* **Dịch vụ** có tính sẵn sàng cao

#### Ngoài phạm vi

* **Dịch vụ** đẩy tweet tới Twitter Firehose và các luồng (stream) khác
* **Dịch vụ** lọc bỏ tweet dựa trên thiết lập hiển thị của người dùng
    * Ẩn @reply nếu người dùng không đồng thời theo dõi người được trả lời
    * Tôn trọng thiết lập "ẩn retweet"
* Phân tích số liệu (Analytics)

### Ràng buộc và giả định

#### Nêu các giả định

Tổng quát

* Lưu lượng không phân bố đồng đều
* Đăng một tweet phải nhanh
    * Việc phân phối (fan out) một tweet tới tất cả người theo dõi của bạn phải nhanh, trừ khi bạn có hàng triệu người theo dõi
* 100 triệu người dùng hoạt động
* 500 triệu tweet mỗi ngày hay 15 tỷ tweet mỗi tháng
    * Trung bình mỗi tweet được fan out tới 10 nơi nhận
    * Tổng cộng 5 tỷ tweet được chuyển phát qua fan out mỗi ngày
    * 150 tỷ tweet được chuyển phát qua fan out mỗi tháng
* 250 tỷ request đọc mỗi tháng
* 10 tỷ lượt tìm kiếm mỗi tháng

Timeline

* Xem timeline phải nhanh
* Twitter thiên về đọc nhiều hơn ghi
    * Tối ưu cho việc đọc tweet nhanh
* Việc thu nạp (ingest) tweet thiên về ghi

Tìm kiếm

* Tìm kiếm phải nhanh
* Tìm kiếm thiên về đọc

#### Tính toán mức sử dụng

**Hãy hỏi rõ người phỏng vấn xem bạn có nên thực hiện các phép tính ước lượng nhanh (back-of-the-envelope) về mức sử dụng hay không.**

* Kích thước mỗi tweet:
    * `tweet_id` - 8 byte
    * `user_id` - 32 byte
    * `text` - 140 byte
    * `media` - trung bình 10 KB
    * Tổng: ~10 KB
* 150 TB nội dung tweet mới mỗi tháng
    * 10 KB mỗi tweet * 500 triệu tweet mỗi ngày * 30 ngày mỗi tháng
    * 5,4 PB nội dung tweet mới trong 3 năm
* 100 nghìn request đọc mỗi giây
    * 250 tỷ request đọc mỗi tháng * (400 request mỗi giây / 1 tỷ request mỗi tháng)
* 6.000 tweet mỗi giây
    * 15 tỷ tweet mỗi tháng * (400 request mỗi giây / 1 tỷ request mỗi tháng)
* 60 nghìn tweet được chuyển phát qua fan out mỗi giây
    * 150 tỷ tweet được chuyển phát qua fan out mỗi tháng * (400 request mỗi giây / 1 tỷ request mỗi tháng)
* 4.000 request tìm kiếm mỗi giây
    * 10 tỷ lượt tìm kiếm mỗi tháng * (400 request mỗi giây / 1 tỷ request mỗi tháng)

Bảng quy đổi tiện dụng:

* 2,5 triệu giây mỗi tháng
* 1 request mỗi giây = 2,5 triệu request mỗi tháng
* 40 request mỗi giây = 100 triệu request mỗi tháng
* 400 request mỗi giây = 1 tỷ request mỗi tháng

## Bước 2: Tạo thiết kế tổng quan

> Phác thảo một thiết kế tổng quan với tất cả các thành phần quan trọng.

![Imgur](http://i.imgur.com/48tEA2j.png)

## Bước 3: Thiết kế các thành phần cốt lõi

> Đi sâu vào chi tiết của từng thành phần cốt lõi.

### Trường hợp sử dụng: Người dùng đăng một tweet

Chúng ta có thể lưu các tweet của chính người dùng để tạo user timeline (hoạt động của người dùng) trong một [cơ sở dữ liệu quan hệ](../../../README.md#hệ-quản-trị-cơ-sở-dữ-liệu-quan-hệ-relational-database-management-system---rdbms). Chúng ta nên thảo luận về [các trường hợp sử dụng và sự đánh đổi giữa việc chọn SQL hay NoSQL](../../../README.md#sql-hay-nosql).

Việc chuyển phát tweet và xây dựng home timeline (hoạt động của những người mà người dùng đang theo dõi) phức tạp hơn. Fan out tweet tới tất cả người theo dõi (60 nghìn tweet được chuyển phát qua fan out mỗi giây) sẽ làm quá tải một [cơ sở dữ liệu quan hệ](../../../README.md#hệ-quản-trị-cơ-sở-dữ-liệu-quan-hệ-relational-database-management-system---rdbms) truyền thống. Có lẽ chúng ta sẽ muốn chọn một kho dữ liệu ghi nhanh như **NoSQL database** hoặc **Memory Cache**. Đọc tuần tự 1 MB từ bộ nhớ mất khoảng 250 micro giây, trong khi đọc từ SSD mất gấp 4 lần và từ đĩa mất gấp 80 lần.<sup><a href=../../../README.md#các-con-số-về-độ-trễ-mà-mọi-lập-trình-viên-nên-biết>1</a></sup>

Chúng ta có thể lưu các media như ảnh hoặc video trên một **Object Store**.

* **Client** đăng một tweet lên **Web Server**, đang chạy như một [reverse proxy](../../../README.md#reverse-proxy-máy-chủ-web)
* **Web Server** chuyển tiếp request tới máy chủ **Write API**
* **Write API** lưu tweet vào user timeline của người dùng trong một **SQL database**
* **Write API** liên hệ với **Fan Out Service**, dịch vụ này thực hiện các bước sau:
    * Truy vấn **User Graph Service** để tìm những người theo dõi của người dùng được lưu trong **Memory Cache**
    * Lưu tweet vào *home timeline của những người theo dõi người dùng* trong một **Memory Cache**
        * Thao tác O(n): 1.000 người theo dõi = 1.000 lượt tra cứu và chèn
    * Lưu tweet vào **Search Index Service** để hỗ trợ tìm kiếm nhanh
    * Lưu media vào **Object Store**
    * Dùng **Notification Service** để gửi thông báo đẩy tới những người theo dõi:
        * Dùng một **Queue** (hàng đợi, không có trong hình) để gửi thông báo một cách bất đồng bộ

**Hãy hỏi rõ người phỏng vấn xem bạn được kỳ vọng viết bao nhiêu code**.

Nếu **Memory Cache** của chúng ta là Redis, chúng ta có thể dùng một Redis list gốc với cấu trúc như sau:

```
           tweet n+2                   tweet n+1                   tweet n
| 8 bytes   8 bytes  1 byte | 8 bytes   8 bytes  1 byte | 8 bytes   8 bytes  1 byte |
| tweet_id  user_id  meta   | tweet_id  user_id  meta   | tweet_id  user_id  meta   |
```

Tweet mới sẽ được đặt vào **Memory Cache**, nơi tạo nên home timeline của người dùng (hoạt động của những người mà người dùng đang theo dõi).

Chúng ta sẽ dùng một [**REST API**](../../../README.md#chuyển-giao-trạng-thái-đại-diện-representational-state-transfer---rest) công khai:

```
$ curl -X POST --data '{ "user_id": "123", "auth_token": "ABC123", \
    "status": "hello world!", "media_ids": "ABC987" }' \
    https://twitter.com/api/v1/tweet
```

Phản hồi (Response):

```
{
    "created_at": "Wed Sep 05 00:37:15 +0000 2012",
    "status": "hello world!",
    "tweet_id": "987",
    "user_id": "123",
    ...
}
```

Với giao tiếp nội bộ, chúng ta có thể dùng [gọi thủ tục từ xa (Remote Procedure Call)](../../../README.md#gọi-thủ-tục-từ-xa-remote-procedure-call---rpc).

### Trường hợp sử dụng: Người dùng xem home timeline

* **Client** gửi một request home timeline tới **Web Server**
* **Web Server** chuyển tiếp request tới máy chủ **Read API**
* Máy chủ **Read API** liên hệ với **Timeline Service**, dịch vụ này thực hiện các bước sau:
    * Lấy dữ liệu timeline được lưu trong **Memory Cache**, chứa các tweet id và user id - O(1)
    * Truy vấn **Tweet Info Service** bằng một lệnh [multiget](http://redis.io/commands/mget) để lấy thêm thông tin về các tweet id - O(n)
    * Truy vấn **User Info Service** bằng một lệnh multiget để lấy thêm thông tin về các user id - O(n)

REST API:

```
$ curl https://twitter.com/api/v1/home_timeline?user_id=123
```

Phản hồi (Response):

```
{
    "user_id": "456",
    "tweet_id": "123",
    "status": "foo"
},
{
    "user_id": "789",
    "tweet_id": "456",
    "status": "bar"
},
{
    "user_id": "789",
    "tweet_id": "579",
    "status": "baz"
},
```

### Trường hợp sử dụng: Người dùng xem user timeline

* **Client** gửi một request user timeline tới **Web Server**
* **Web Server** chuyển tiếp request tới máy chủ **Read API**
* **Read API** lấy user timeline từ **SQL Database**

REST API sẽ tương tự như với home timeline, chỉ khác là tất cả các tweet đều đến từ chính người dùng thay vì từ những người mà người dùng đang theo dõi.

### Trường hợp sử dụng: Người dùng tìm kiếm theo từ khóa

* **Client** gửi một request tìm kiếm tới **Web Server**
* **Web Server** chuyển tiếp request tới máy chủ **Search API**
* **Search API** liên hệ với **Search Service**, dịch vụ này thực hiện các bước sau:
    * Phân tích cú pháp/tách token (tokenize) câu truy vấn đầu vào, xác định những gì cần tìm kiếm
        * Loại bỏ markup
        * Tách văn bản thành các thuật ngữ (term)
        * Sửa lỗi chính tả
        * Chuẩn hóa chữ hoa/chữ thường
        * Chuyển đổi câu truy vấn để dùng các phép toán boolean
    * Truy vấn **Search Cluster** (tức là [Lucene](https://lucene.apache.org/)) để lấy kết quả:
        * [Scatter gather](../../../README.md#đang-phát-triển-under-development) (phân tán - thu thập) tới từng máy chủ trong cụm để xác định xem có kết quả nào cho câu truy vấn không
        * Hợp nhất, xếp hạng, sắp xếp và trả về kết quả

REST API:

```
$ curl https://twitter.com/api/v1/search?query=hello+world
```

Phản hồi sẽ tương tự như với home timeline, chỉ khác là gồm các tweet khớp với câu truy vấn đã cho.

## Bước 4: Mở rộng thiết kế

> Xác định và xử lý các điểm nghẽn dựa trên các ràng buộc.

![Imgur](http://i.imgur.com/jrUBAF7.png)

**Quan trọng: Đừng nhảy thẳng từ thiết kế ban đầu sang thiết kế cuối cùng!**

Hãy nói rõ rằng bạn sẽ 1) **Đo hiệu năng/Kiểm thử tải (Benchmark/Load Test)**, 2) **Phân tích hiệu năng (Profile)** để tìm điểm nghẽn, 3) xử lý các điểm nghẽn đồng thời đánh giá các phương án thay thế và sự đánh đổi, và 4) lặp lại. Xem [Thiết kế một hệ thống mở rộng đến hàng triệu người dùng trên AWS](../scaling_aws/README.md) để có ví dụ về cách mở rộng dần thiết kế ban đầu.

Điều quan trọng là thảo luận về những điểm nghẽn bạn có thể gặp phải với thiết kế ban đầu và cách bạn xử lý từng điểm nghẽn. Ví dụ, những vấn đề nào được giải quyết khi thêm một **Load Balancer** với nhiều **Web Server**? **CDN**? **Master-Slave Replicas**? Đâu là các phương án thay thế và **sự đánh đổi (Trade-Offs)** của từng phương án?

Chúng ta sẽ bổ sung một số thành phần để hoàn thiện thiết kế và giải quyết các vấn đề về khả năng mở rộng. Các bộ cân bằng tải nội bộ không được thể hiện để sơ đồ đỡ rối.

*Để tránh lặp lại các phần thảo luận*, hãy tham khảo các [chủ đề thiết kế hệ thống](../../../README.md#mục-lục-các-chủ-đề-thiết-kế-hệ-thống) sau để biết các điểm thảo luận chính, các sự đánh đổi và các phương án thay thế:

* [DNS](../../../README.md#hệ-thống-tên-miền-domain-name-system---dns)
* [CDN](../../../README.md#mạng-phân-phối-nội-dung-content-delivery-network---cdn)
* [Bộ cân bằng tải (Load balancer)](../../../README.md#bộ-cân-bằng-tải-load-balancer)
* [Mở rộng theo chiều ngang (Horizontal scaling)](../../../README.md#mở-rộng-theo-chiều-ngang-horizontal-scaling)
* [Máy chủ web (reverse proxy)](../../../README.md#reverse-proxy-máy-chủ-web)
* [Máy chủ API (tầng ứng dụng)](../../../README.md#tầng-ứng-dụng-application-layer)
* [Bộ nhớ đệm (Cache)](../../../README.md#bộ-nhớ-đệm-cache)
* [Hệ quản trị cơ sở dữ liệu quan hệ (RDBMS)](../../../README.md#hệ-quản-trị-cơ-sở-dữ-liệu-quan-hệ-relational-database-management-system---rdbms)
* [Failover master-slave cho SQL write](../../../README.md#chuyển-đổi-dự-phòng-fail-over)
* [Nhân bản master-slave](../../../README.md#nhân-bản-master-slave-master-slave-replication)
* [Các mô hình nhất quán](../../../README.md#các-mô-hình-nhất-quán-consistency-patterns)
* [Các mô hình đảm bảo tính sẵn sàng](../../../README.md#các-mô-hình-đảm-bảo-tính-sẵn-sàng-availability-patterns)

**Fanout Service** là một điểm nghẽn tiềm năng. Với những người dùng Twitter có hàng triệu người theo dõi, có thể mất vài phút để tweet của họ đi qua hết quá trình fan out. Điều này có thể dẫn đến tình trạng tranh chấp (race condition) với các @reply cho tweet đó, và chúng ta có thể giảm thiểu bằng cách sắp xếp lại các tweet tại thời điểm phục vụ (serve time).

Chúng ta cũng có thể tránh fan out tweet từ những người dùng có rất nhiều người theo dõi. Thay vào đó, chúng ta có thể tìm kiếm các tweet của những người dùng này, hợp nhất kết quả tìm kiếm với kết quả home timeline của người dùng, rồi sắp xếp lại các tweet tại thời điểm phục vụ.

Các tối ưu bổ sung gồm:

* Chỉ giữ vài trăm tweet cho mỗi home timeline trong **Memory Cache**
* Chỉ giữ thông tin home timeline của những người dùng đang hoạt động trong **Memory Cache**
    * Nếu một người dùng không hoạt động trong 30 ngày qua, chúng ta có thể xây dựng lại timeline từ **SQL Database**
        * Truy vấn **User Graph Service** để xác định người dùng đang theo dõi những ai
        * Lấy các tweet từ **SQL Database** và thêm chúng vào **Memory Cache**
* Chỉ lưu tweet của một tháng trong **Tweet Info Service**
* Chỉ lưu những người dùng đang hoạt động trong **User Info Service**
* **Search Cluster** có lẽ sẽ cần giữ các tweet trong bộ nhớ để duy trì độ trễ thấp

Chúng ta cũng sẽ muốn xử lý điểm nghẽn ở **SQL Database**.

Mặc dù **Memory Cache** sẽ giảm tải cho cơ sở dữ liệu, nhưng khó có khả năng chỉ riêng các **SQL Read Replicas** là đủ để xử lý các trường hợp cache miss. Có lẽ chúng ta sẽ cần áp dụng thêm các mô hình mở rộng SQL.

Khối lượng ghi lớn sẽ làm quá tải một **SQL Write Master-Slave** duy nhất, điều này cũng cho thấy nhu cầu về các kỹ thuật mở rộng bổ sung.

* [Liên kết (Federation)](../../../README.md#liên-kết-federation)
* [Phân mảnh (Sharding)](../../../README.md#phân-mảnh-sharding)
* [Phi chuẩn hóa (Denormalization)](../../../README.md#phi-chuẩn-hóa-denormalization)
* [Tinh chỉnh SQL (SQL Tuning)](../../../README.md#tinh-chỉnh-sql-sql-tuning)

Chúng ta cũng nên cân nhắc chuyển một phần dữ liệu sang một **NoSQL Database**.

## Các điểm thảo luận bổ sung

> Các chủ đề bổ sung để đi sâu, tùy thuộc vào phạm vi bài toán và thời gian còn lại.

#### NoSQL

* [Kho key-value (Key-value store)](../../../README.md#kho-key-value-key-value-store)
* [Kho tài liệu (Document store)](../../../README.md#kho-tài-liệu-document-store)
* [Kho cột rộng (Wide column store)](../../../README.md#kho-cột-rộng-wide-column-store)
* [Cơ sở dữ liệu đồ thị (Graph database)](../../../README.md#cơ-sở-dữ-liệu-đồ-thị-graph-database)
* [SQL và NoSQL](../../../README.md#sql-hay-nosql)

### Bộ nhớ đệm (Caching)

* Cache ở đâu
    * [Cache phía client](../../../README.md#cache-phía-client-client-caching)
    * [Cache trên CDN](../../../README.md#cache-trên-cdn-cdn-caching)
    * [Cache trên máy chủ web](../../../README.md#cache-trên-máy-chủ-web-web-server-caching)
    * [Cache cơ sở dữ liệu](../../../README.md#cache-cơ-sở-dữ-liệu-database-caching)
    * [Cache ứng dụng](../../../README.md#cache-ứng-dụng-application-caching)
* Cache cái gì
    * [Cache ở mức truy vấn cơ sở dữ liệu](../../../README.md#cache-ở-mức-truy-vấn-cơ-sở-dữ-liệu)
    * [Cache ở mức đối tượng](../../../README.md#cache-ở-mức-đối-tượng)
* Khi nào cập nhật cache
    * [Cache-aside](../../../README.md#cache-aside)
    * [Write-through](../../../README.md#write-through)
    * [Write-behind (write-back)](../../../README.md#write-behind-write-back)
    * [Refresh ahead](../../../README.md#refresh-ahead)

### Xử lý bất đồng bộ và microservices

* [Hàng đợi thông điệp (Message queues)](../../../README.md#hàng-đợi-thông-điệp-message-queues)
* [Hàng đợi tác vụ (Task queues)](../../../README.md#hàng-đợi-tác-vụ-task-queues)
* [Áp lực ngược (Back pressure)](../../../README.md#áp-lực-ngược-back-pressure)
* [Microservices](../../../README.md#microservices)

### Giao tiếp

* Thảo luận các sự đánh đổi:
    * Giao tiếp bên ngoài với client - [HTTP API tuân theo REST](../../../README.md#chuyển-giao-trạng-thái-đại-diện-representational-state-transfer---rest)
    * Giao tiếp nội bộ - [RPC](../../../README.md#gọi-thủ-tục-từ-xa-remote-procedure-call---rpc)
* [Khám phá dịch vụ (Service discovery)](../../../README.md#khám-phá-dịch-vụ-service-discovery)

### Bảo mật

Tham khảo [phần bảo mật](../../../README.md#bảo-mật-security).

### Các con số về độ trễ

Xem [Các con số về độ trễ mà mọi lập trình viên nên biết](../../../README.md#các-con-số-về-độ-trễ-mà-mọi-lập-trình-viên-nên-biết).

### Công việc tiếp diễn

* Tiếp tục đo hiệu năng (benchmark) và giám sát hệ thống để xử lý các điểm nghẽn khi chúng xuất hiện
* Mở rộng hệ thống là một quá trình lặp đi lặp lại
