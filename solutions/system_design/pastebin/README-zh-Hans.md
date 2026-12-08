# Thiết kế Pastebin.com (hoặc Bit.ly)

> **Ghi chú về file này:** `README-zh-Hans.md` vốn là bản dịch tiếng Trung giản thể của lời giải này. Trong fork này, file đã được Việt hóa và có nội dung giống [README.md](README.md), dựa trên phiên bản tiếng Anh mới nhất. Bản tiếng Trung gốc: [README-zh-Hans.md trên repository gốc](https://github.com/donnemartin/system-design-primer/blob/master/system_design/pastebin/README-zh-Hans.md).

*Lưu ý: Tài liệu này liên kết trực tiếp tới các phần liên quan trong [các chủ đề thiết kế hệ thống](../../../README.md#mục-lục-các-chủ-đề-thiết-kế-hệ-thống) để tránh trùng lặp. Hãy tham khảo nội dung được liên kết để biết các điểm thảo luận chung, các sự đánh đổi và các phương án thay thế.*

**Thiết kế Bit.ly** - là một câu hỏi tương tự, chỉ khác ở chỗ pastebin cần lưu nội dung đoạn paste thay vì URL gốc chưa rút gọn.

## Bước 1: Phác thảo các trường hợp sử dụng và ràng buộc

> Thu thập yêu cầu và xác định phạm vi bài toán.
> Đặt câu hỏi để làm rõ các trường hợp sử dụng và ràng buộc.
> Thảo luận về các giả định.

Vì không có người phỏng vấn để trả lời các câu hỏi làm rõ, chúng ta sẽ tự định nghĩa một số trường hợp sử dụng và ràng buộc.

### Các trường hợp sử dụng (Use cases)

#### Chúng ta sẽ giới hạn bài toán, chỉ xử lý các trường hợp sử dụng sau

* **Người dùng** nhập một đoạn văn bản và nhận được một liên kết được sinh ngẫu nhiên
    * Thời hạn hết hạn
        * Thiết lập mặc định là không hết hạn
        * Có thể tùy chọn đặt thời gian hết hạn
* **Người dùng** nhập URL của một paste và xem nội dung
* **Người dùng** là ẩn danh
* **Dịch vụ** theo dõi số liệu phân tích (analytics) của các trang
    * Thống kê lượt truy cập hàng tháng
* **Dịch vụ** xóa các paste đã hết hạn
* **Dịch vụ** có tính sẵn sàng cao

#### Ngoài phạm vi

* **Người dùng** đăng ký tài khoản
    * **Người dùng** xác minh email
* **Người dùng** đăng nhập vào tài khoản đã đăng ký
    * **Người dùng** chỉnh sửa tài liệu
* **Người dùng** có thể thiết lập chế độ hiển thị (visibility)
* **Người dùng** có thể tự đặt liên kết rút gọn (shortlink)

### Ràng buộc và giả định

#### Nêu các giả định

* Lưu lượng không phân bố đồng đều
* Việc truy cập theo một liên kết rút gọn phải nhanh
* Paste chỉ chứa văn bản
* Số liệu phân tích lượt xem trang không cần theo thời gian thực
* 10 triệu người dùng
* 10 triệu lượt ghi paste mỗi tháng
* 100 triệu lượt đọc paste mỗi tháng
* Tỷ lệ đọc/ghi là 10:1

#### Tính toán mức sử dụng

**Hãy hỏi rõ người phỏng vấn xem bạn có nên thực hiện các phép tính ước lượng nhanh (back-of-the-envelope) về mức sử dụng hay không.**

* Kích thước mỗi paste
    * 1 KB nội dung mỗi paste
    * `shortlink` - 7 byte
    * `expiration_length_in_minutes` - 4 byte
    * `created_at` - 5 byte
    * `paste_path` - 255 byte
    * tổng = ~1,27 KB
* 12,7 GB nội dung paste mới mỗi tháng
    * 1,27 KB mỗi paste * 10 triệu paste mỗi tháng
    * ~450 GB nội dung paste mới trong 3 năm
    * 360 triệu shortlink trong 3 năm
    * Giả định phần lớn là paste mới thay vì cập nhật paste đã có
* Trung bình 4 lượt ghi paste mỗi giây
* Trung bình 40 request đọc mỗi giây

Bảng quy đổi tiện dụng:

* 2,5 triệu giây mỗi tháng
* 1 request mỗi giây = 2,5 triệu request mỗi tháng
* 40 request mỗi giây = 100 triệu request mỗi tháng
* 400 request mỗi giây = 1 tỷ request mỗi tháng

## Bước 2: Tạo thiết kế tổng quan

> Phác thảo một thiết kế tổng quan với tất cả các thành phần quan trọng.

![Imgur](http://i.imgur.com/BKsBnmG.png)

## Bước 3: Thiết kế các thành phần cốt lõi

> Đi sâu vào chi tiết của từng thành phần cốt lõi.

### Trường hợp sử dụng: Người dùng nhập một đoạn văn bản và nhận được một liên kết được sinh ngẫu nhiên

Chúng ta có thể dùng một [cơ sở dữ liệu quan hệ](../../../README.md#hệ-quản-trị-cơ-sở-dữ-liệu-quan-hệ-relational-database-management-system---rdbms) như một bảng băm lớn, ánh xạ URL được sinh ra tới một máy chủ file và đường dẫn chứa file paste.

Thay vì tự quản lý một máy chủ file, chúng ta có thể dùng một **Object Store** (kho lưu trữ đối tượng) được quản lý sẵn như Amazon S3 hoặc một [kho tài liệu NoSQL](../../../README.md#kho-tài-liệu-document-store).

Một phương án thay thế cho việc dùng cơ sở dữ liệu quan hệ như một bảng băm lớn là dùng một [kho key-value NoSQL](../../../README.md#kho-key-value-key-value-store). Chúng ta nên thảo luận về [các sự đánh đổi giữa việc chọn SQL hay NoSQL](../../../README.md#sql-hay-nosql). Phần thảo luận dưới đây sử dụng cách tiếp cận cơ sở dữ liệu quan hệ.

* **Client** gửi một request tạo paste tới **Web Server**, đang chạy như một [reverse proxy](../../../README.md#reverse-proxy-máy-chủ-web)
* **Web Server** chuyển tiếp request tới máy chủ **Write API**
* Máy chủ **Write API** thực hiện các bước sau:
    * Sinh một URL duy nhất
        * Kiểm tra xem URL có duy nhất không bằng cách tìm bản trùng trong **SQL Database**
        * Nếu URL không duy nhất, sinh một URL khác
        * Nếu hỗ trợ URL tùy chỉnh, chúng ta có thể dùng URL do người dùng cung cấp (cũng cần kiểm tra trùng lặp)
    * Lưu vào bảng `pastes` của **SQL Database**
    * Lưu dữ liệu paste vào **Object Store**
    * Trả về URL

**Hãy hỏi rõ người phỏng vấn xem bạn được kỳ vọng viết bao nhiêu code**.

Bảng `pastes` có thể có cấu trúc như sau:

```
shortlink char(7) NOT NULL
expiration_length_in_minutes int NOT NULL
created_at datetime NOT NULL
paste_path varchar(255) NOT NULL
PRIMARY KEY(shortlink)
```

Đặt khóa chính (primary key) dựa trên cột `shortlink` sẽ tạo ra một [chỉ mục (index)](../../../README.md#sử-dụng-chỉ-mục-index-tốt) mà cơ sở dữ liệu dùng để đảm bảo tính duy nhất. Chúng ta sẽ tạo thêm một chỉ mục trên `created_at` để tăng tốc tra cứu (thời gian logarit thay vì quét toàn bộ bảng) và để giữ dữ liệu trong bộ nhớ. Đọc tuần tự 1 MB từ bộ nhớ mất khoảng 250 micro giây, trong khi đọc từ SSD mất gấp 4 lần và từ đĩa mất gấp 80 lần.<sup><a href=../../../README.md#các-con-số-về-độ-trễ-mà-mọi-lập-trình-viên-nên-biết>1</a></sup>

Để sinh URL duy nhất, chúng ta có thể:

* Lấy mã băm [**MD5**](https://en.wikipedia.org/wiki/MD5) của ip_address + timestamp của người dùng
    * MD5 là hàm băm được sử dụng rộng rãi, tạo ra giá trị băm 128 bit
    * MD5 có phân bố đồng đều
    * Ngoài ra, chúng ta cũng có thể lấy mã băm MD5 của dữ liệu được sinh ngẫu nhiên
* Mã hóa [**Base 62**](https://www.kerstner.at/2012/07/shortening-strings-using-base-62-encoding/) mã băm MD5
    * Base 62 mã hóa thành `[a-zA-Z0-9]`, rất phù hợp với URL, loại bỏ nhu cầu escape các ký tự đặc biệt
    * Chỉ có một kết quả băm cho đầu vào ban đầu và Base 62 là tất định (deterministic - không có yếu tố ngẫu nhiên)
    * Base 64 là một cách mã hóa phổ biến khác nhưng gây ra vấn đề với URL vì có thêm các ký tự `+` và `/`
    * [Mã giả Base 62](http://stackoverflow.com/questions/742013/how-to-code-a-url-shortener) sau đây chạy trong thời gian O(k), với k là số chữ số = 7:

```python
def base_encode(num, base=62):
    digits = []
    while num > 0
      remainder = modulo(num, base)
      digits.push(remainder)
      num = divide(num, base)
    digits = digits.reverse
```

* Lấy 7 ký tự đầu tiên của kết quả, cho ra 62^7 giá trị khả dĩ, đủ để đáp ứng ràng buộc 360 triệu shortlink trong 3 năm:

```python
url = base_encode(md5(ip_address+timestamp))[:URL_LENGTH]
```

Chúng ta sẽ dùng một [**REST API**](../../../README.md#chuyển-giao-trạng-thái-đại-diện-representational-state-transfer---rest) công khai:

```
$ curl -X POST --data '{ "expiration_length_in_minutes": "60", \
    "paste_contents": "Hello World!" }' https://pastebin.com/api/v1/paste
```

Phản hồi (Response):

```
{
    "shortlink": "foobar"
}
```

Với giao tiếp nội bộ, chúng ta có thể dùng [gọi thủ tục từ xa (Remote Procedure Call)](../../../README.md#gọi-thủ-tục-từ-xa-remote-procedure-call---rpc).

### Trường hợp sử dụng: Người dùng nhập URL của một paste và xem nội dung

* **Client** gửi một request lấy paste tới **Web Server**
* **Web Server** chuyển tiếp request tới máy chủ **Read API**
* Máy chủ **Read API** thực hiện các bước sau:
    * Kiểm tra URL được sinh ra trong **SQL Database**
        * Nếu URL có trong **SQL Database**, lấy nội dung paste từ **Object Store**
        * Ngược lại, trả về thông báo lỗi cho người dùng

REST API:

```
$ curl https://pastebin.com/api/v1/paste?shortlink=foobar
```

Phản hồi (Response):

```
{
    "paste_contents": "Hello World"
    "created_at": "YYYY-MM-DD HH:MM:SS"
    "expiration_length_in_minutes": "60"
}
```

### Trường hợp sử dụng: Dịch vụ theo dõi số liệu phân tích của các trang

Vì phân tích thời gian thực không phải là yêu cầu, chúng ta có thể đơn giản chạy **MapReduce** trên log của **Web Server** để tạo ra số lượt truy cập (hit count).

**Hãy hỏi rõ người phỏng vấn xem bạn được kỳ vọng viết bao nhiêu code**.

```python
class HitCounts(MRJob):

    def extract_url(self, line):
        """Trích URL đã được sinh ra từ dòng log."""
        ...

    def extract_year_month(self, line):
        """Trả về phần năm và tháng của timestamp."""
        ...

    def mapper(self, _, line):
        """Phân tích từng dòng log, trích xuất và biến đổi các dòng liên quan.

        Phát ra các cặp key-value có dạng:

        (2016-01, url0), 1
        (2016-01, url0), 1
        (2016-01, url1), 1
        """
        url = self.extract_url(line)
        period = self.extract_year_month(line)
        yield (period, url), 1

    def reducer(self, key, values):
        """Cộng tổng các giá trị của mỗi key.

        (2016-01, url0), 2
        (2016-01, url1), 1
        """
        yield key, sum(values)
```

### Trường hợp sử dụng: Dịch vụ xóa các paste đã hết hạn

Để xóa các paste đã hết hạn, chúng ta chỉ cần quét **SQL Database** để tìm tất cả các bản ghi có timestamp hết hạn cũ hơn timestamp hiện tại. Tất cả các bản ghi đã hết hạn sau đó sẽ bị xóa (hoặc được đánh dấu là đã hết hạn) khỏi bảng.

## Bước 4: Mở rộng thiết kế

> Xác định và xử lý các điểm nghẽn dựa trên các ràng buộc.

![Imgur](http://i.imgur.com/4edXG0T.png)

**Quan trọng: Đừng nhảy thẳng từ thiết kế ban đầu sang thiết kế cuối cùng!**

Hãy nói rõ rằng bạn sẽ làm việc này theo cách lặp lại: 1) **Đo hiệu năng/Kiểm thử tải (Benchmark/Load Test)**, 2) **Phân tích hiệu năng (Profile)** để tìm điểm nghẽn, 3) xử lý các điểm nghẽn đồng thời đánh giá các phương án thay thế và sự đánh đổi, và 4) lặp lại. Xem [Thiết kế một hệ thống mở rộng đến hàng triệu người dùng trên AWS](../scaling_aws/README.md) để có ví dụ về cách mở rộng dần thiết kế ban đầu.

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

**Analytics Database** (cơ sở dữ liệu phân tích) có thể dùng một giải pháp kho dữ liệu (data warehousing) như Amazon Redshift hoặc Google BigQuery.

Một **Object Store** như Amazon S3 có thể dễ dàng đáp ứng ràng buộc 12,7 GB nội dung mới mỗi tháng.

Để xử lý 40 request đọc mỗi giây *trung bình* (cao hơn vào giờ cao điểm), lưu lượng cho nội dung phổ biến nên được xử lý bởi **Memory Cache** thay vì cơ sở dữ liệu. **Memory Cache** cũng hữu ích để xử lý lưu lượng phân bố không đồng đều và các đợt tăng đột biến. Các **SQL Read Replicas** sẽ có thể xử lý các trường hợp cache miss, miễn là các replica không bị quá tải vì phải nhân bản các thao tác ghi.

4 lượt ghi paste mỗi giây *trung bình* (cao hơn vào giờ cao điểm) là khả thi với một **SQL Write Master-Slave** duy nhất. Nếu không, chúng ta sẽ cần áp dụng thêm các mô hình mở rộng SQL:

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
