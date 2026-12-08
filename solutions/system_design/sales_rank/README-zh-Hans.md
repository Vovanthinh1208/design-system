# Thiết kế tính năng xếp hạng doanh số theo danh mục của Amazon

> **Ghi chú về file này:** `README-zh-Hans.md` vốn là bản dịch tiếng Trung giản thể của lời giải này. Trong fork này, file đã được Việt hóa và có nội dung giống [README.md](README.md), dựa trên phiên bản tiếng Anh mới nhất. Bản tiếng Trung gốc: [README-zh-Hans.md trên repository gốc](https://github.com/donnemartin/system-design-primer/blob/master/system_design/sales_rank/README-zh-Hans.md).

*Lưu ý: Tài liệu này liên kết trực tiếp tới các phần liên quan trong [các chủ đề thiết kế hệ thống](../../../README.md#mục-lục-các-chủ-đề-thiết-kế-hệ-thống) để tránh trùng lặp. Hãy tham khảo nội dung được liên kết để biết các điểm thảo luận chung, các sự đánh đổi và các phương án thay thế.*

## Bước 1: Phác thảo các trường hợp sử dụng và ràng buộc

> Thu thập yêu cầu và xác định phạm vi bài toán.
> Đặt câu hỏi để làm rõ các trường hợp sử dụng và ràng buộc.
> Thảo luận về các giả định.

Vì không có người phỏng vấn để trả lời các câu hỏi làm rõ, chúng ta sẽ tự định nghĩa một số trường hợp sử dụng và ràng buộc.

### Các trường hợp sử dụng (Use cases)

#### Chúng ta sẽ giới hạn bài toán, chỉ xử lý các trường hợp sử dụng sau

* **Dịch vụ** tính toán các sản phẩm phổ biến nhất trong tuần qua theo danh mục
* **Người dùng** xem các sản phẩm phổ biến nhất trong tuần qua theo danh mục
* **Dịch vụ** có tính sẵn sàng cao

#### Ngoài phạm vi

* Trang thương mại điện tử nói chung
    * Chỉ thiết kế các thành phần phục vụ việc tính xếp hạng doanh số

### Ràng buộc và giả định

#### Nêu các giả định

* Lưu lượng không phân bố đồng đều
* Một mặt hàng có thể thuộc nhiều danh mục
* Mặt hàng không thể thay đổi danh mục
* Không có danh mục con, tức là `foo/bar/baz`
* Kết quả phải được cập nhật hàng giờ
    * Các sản phẩm phổ biến hơn có thể cần được cập nhật thường xuyên hơn
* 10 triệu sản phẩm
* 1000 danh mục
* 1 tỷ giao dịch mỗi tháng
* 100 tỷ request đọc mỗi tháng
* Tỷ lệ đọc/ghi là 100:1

#### Tính toán mức sử dụng

**Hãy hỏi rõ người phỏng vấn xem bạn có nên thực hiện các phép tính ước lượng nhanh (back-of-the-envelope) về mức sử dụng hay không.**

* Kích thước mỗi giao dịch:
    * `created_at` - 5 byte
    * `product_id` - 8 byte
    * `category_id` - 4 byte
    * `seller_id` - 8 byte
    * `buyer_id` - 8 byte
    * `quantity` - 4 byte
    * `total_price` - 5 byte
    * Tổng: ~40 byte
* 40 GB nội dung giao dịch mới mỗi tháng
    * 40 byte mỗi giao dịch * 1 tỷ giao dịch mỗi tháng
    * 1,44 TB nội dung giao dịch mới trong 3 năm
    * Giả định phần lớn là giao dịch mới thay vì cập nhật giao dịch đã có
* Trung bình 400 giao dịch mỗi giây
* Trung bình 40.000 request đọc mỗi giây

Bảng quy đổi tiện dụng:

* 2,5 triệu giây mỗi tháng
* 1 request mỗi giây = 2,5 triệu request mỗi tháng
* 40 request mỗi giây = 100 triệu request mỗi tháng
* 400 request mỗi giây = 1 tỷ request mỗi tháng

## Bước 2: Tạo thiết kế tổng quan

> Phác thảo một thiết kế tổng quan với tất cả các thành phần quan trọng.

![Imgur](http://i.imgur.com/vwMa1Qu.png)

## Bước 3: Thiết kế các thành phần cốt lõi

> Đi sâu vào chi tiết của từng thành phần cốt lõi.

### Trường hợp sử dụng: Dịch vụ tính toán các sản phẩm phổ biến nhất trong tuần qua theo danh mục

Chúng ta có thể lưu các file log thô của máy chủ **Sales API** trên một **Object Store** được quản lý sẵn như Amazon S3, thay vì tự quản lý một hệ thống file phân tán.

**Hãy hỏi rõ người phỏng vấn xem bạn được kỳ vọng viết bao nhiêu code**.

Giả định đây là một mục log mẫu, phân tách bằng tab:

```
timestamp   product_id  category_id    qty     total_price   seller_id    buyer_id
t1          product1    category1      2       20.00         1            1
t2          product1    category2      2       20.00         2            2
t2          product1    category2      1       10.00         2            3
t3          product2    category1      3        7.00         3            4
t4          product3    category2      7        2.00         4            5
t5          product4    category1      1        5.00         5            6
...
```

**Sales Rank Service** có thể dùng **MapReduce**, lấy các file log của máy chủ **Sales API** làm đầu vào và ghi kết quả vào một bảng tổng hợp `sales_rank` trong **SQL Database**. Chúng ta nên thảo luận về [các trường hợp sử dụng và sự đánh đổi giữa việc chọn SQL hay NoSQL](../../../README.md#sql-hay-nosql).

Chúng ta sẽ dùng **MapReduce** nhiều bước:

* **Bước 1** - Biến đổi dữ liệu thành `(category, product_id), sum(quantity)`
* **Bước 2** - Thực hiện sắp xếp phân tán (distributed sort)

```python
class SalesRanker(MRJob):

    def within_past_week(self, timestamp):
        """Trả về True nếu timestamp nằm trong tuần qua, ngược lại trả về False."""
        ...

    def mapper(self, _ line):
        """Phân tích từng dòng log, trích xuất và biến đổi các dòng liên quan.

        Phát ra các cặp key-value có dạng:

        (category1, product1), 2
        (category2, product1), 2
        (category2, product1), 1
        (category1, product2), 3
        (category2, product3), 7
        (category1, product4), 1
        """
        timestamp, product_id, category_id, quantity, total_price, seller_id, \
            buyer_id = line.split('\t')
        if self.within_past_week(timestamp):
            yield (category_id, product_id), quantity

    def reducer(self, key, value):
        """Cộng tổng các giá trị của mỗi key.

        (category1, product1), 2
        (category2, product1), 3
        (category1, product2), 3
        (category2, product3), 7
        (category1, product4), 1
        """
        yield key, sum(values)

    def mapper_sort(self, key, value):
        """Xây dựng key để đảm bảo sắp xếp đúng.

        Biến đổi key và value thành dạng:

        (category1, 2), product1
        (category2, 3), product1
        (category1, 3), product2
        (category2, 7), product3
        (category1, 1), product4

        Sau đó, bước shuffle/sort của MapReduce sẽ
        sắp xếp phân tán theo key, cho kết quả:

        (category1, 1), product4
        (category1, 2), product1
        (category1, 3), product2
        (category2, 3), product1
        (category2, 7), product3
        """
        category_id, product_id = key
        quantity = value
        yield (category_id, quantity), product_id

    def reducer_identity(self, key, value):
        yield key, value

    def steps(self):
        """Chạy các bước map và reduce."""
        return [
            self.mr(mapper=self.mapper,
                    reducer=self.reducer),
            self.mr(mapper=self.mapper_sort,
                    reducer=self.reducer_identity),
        ]
```

Kết quả sẽ là danh sách đã sắp xếp sau đây, mà chúng ta có thể chèn vào bảng `sales_rank`:

```
(category1, 1), product4
(category1, 2), product1
(category1, 3), product2
(category2, 3), product1
(category2, 7), product3
```

Bảng `sales_rank` có thể có cấu trúc như sau:

```
id int NOT NULL AUTO_INCREMENT
category_id int NOT NULL
total_sold int NOT NULL
product_id int NOT NULL
PRIMARY KEY(id)
FOREIGN KEY(category_id) REFERENCES Categories(id)
FOREIGN KEY(product_id) REFERENCES Products(id)
```

Chúng ta sẽ tạo [chỉ mục (index)](../../../README.md#sử-dụng-chỉ-mục-index-tốt) trên `id `, `category_id` và `product_id` để tăng tốc tra cứu (thời gian logarit thay vì quét toàn bộ bảng) và để giữ dữ liệu trong bộ nhớ. Đọc tuần tự 1 MB từ bộ nhớ mất khoảng 250 micro giây, trong khi đọc từ SSD mất gấp 4 lần và từ đĩa mất gấp 80 lần.<sup><a href=../../../README.md#các-con-số-về-độ-trễ-mà-mọi-lập-trình-viên-nên-biết>1</a></sup>

### Trường hợp sử dụng: Người dùng xem các sản phẩm phổ biến nhất trong tuần qua theo danh mục

* **Client** gửi một request tới **Web Server**, đang chạy như một [reverse proxy](../../../README.md#reverse-proxy-máy-chủ-web)
* **Web Server** chuyển tiếp request tới máy chủ **Read API**
* Máy chủ **Read API** đọc từ bảng `sales_rank` trong **SQL Database**

Chúng ta sẽ dùng một [**REST API**](../../../README.md#chuyển-giao-trạng-thái-đại-diện-representational-state-transfer---rest) công khai:

```
$ curl https://amazon.com/api/v1/popular?category_id=1234
```

Phản hồi (Response):

```
{
    "id": "100",
    "category_id": "1234",
    "total_sold": "100000",
    "product_id": "50",
},
{
    "id": "53",
    "category_id": "1234",
    "total_sold": "90000",
    "product_id": "200",
},
{
    "id": "75",
    "category_id": "1234",
    "total_sold": "80000",
    "product_id": "3",
},
```

Với giao tiếp nội bộ, chúng ta có thể dùng [gọi thủ tục từ xa (Remote Procedure Call)](../../../README.md#gọi-thủ-tục-từ-xa-remote-procedure-call---rpc).

## Bước 4: Mở rộng thiết kế

> Xác định và xử lý các điểm nghẽn dựa trên các ràng buộc.

![Imgur](http://i.imgur.com/MzExP06.png)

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

**Analytics Database** (cơ sở dữ liệu phân tích) có thể dùng một giải pháp kho dữ liệu (data warehousing) như Amazon Redshift hoặc Google BigQuery.

Có thể chúng ta chỉ muốn lưu dữ liệu của một khoảng thời gian giới hạn trong cơ sở dữ liệu, phần còn lại lưu trong kho dữ liệu (data warehouse) hoặc trong một **Object Store**. Một **Object Store** như Amazon S3 có thể dễ dàng đáp ứng ràng buộc 40 GB nội dung mới mỗi tháng.

Để xử lý 40.000 request đọc mỗi giây *trung bình* (cao hơn vào giờ cao điểm), lưu lượng cho nội dung phổ biến (và xếp hạng doanh số của chúng) nên được xử lý bởi **Memory Cache** thay vì cơ sở dữ liệu. **Memory Cache** cũng hữu ích để xử lý lưu lượng phân bố không đồng đều và các đợt tăng đột biến. Với khối lượng đọc lớn, các **SQL Read Replicas** có thể không xử lý nổi các trường hợp cache miss. Có lẽ chúng ta sẽ cần áp dụng thêm các mô hình mở rộng SQL.

400 lượt ghi mỗi giây *trung bình* (cao hơn vào giờ cao điểm) có thể là quá sức đối với một **SQL Write Master-Slave** duy nhất, điều này cũng cho thấy nhu cầu về các kỹ thuật mở rộng bổ sung.

Các mô hình mở rộng SQL gồm:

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
