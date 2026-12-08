# Thiết kế một trình thu thập dữ liệu web (web crawler)

> **Ghi chú về file này:** `README-zh-Hans.md` vốn là bản dịch tiếng Trung giản thể của lời giải này. Trong fork này, file đã được Việt hóa và có nội dung giống [README.md](README.md), dựa trên phiên bản tiếng Anh mới nhất. Bản tiếng Trung gốc: [README-zh-Hans.md trên repository gốc](https://github.com/donnemartin/system-design-primer/blob/master/system_design/web_crawler/README-zh-Hans.md).

*Lưu ý: Tài liệu này liên kết trực tiếp tới các phần liên quan trong [các chủ đề thiết kế hệ thống](../../../README.md#mục-lục-các-chủ-đề-thiết-kế-hệ-thống) để tránh trùng lặp. Hãy tham khảo nội dung được liên kết để biết các điểm thảo luận chung, các sự đánh đổi và các phương án thay thế.*

## Bước 1: Phác thảo các trường hợp sử dụng và ràng buộc

> Thu thập yêu cầu và xác định phạm vi bài toán.
> Đặt câu hỏi để làm rõ các trường hợp sử dụng và ràng buộc.
> Thảo luận về các giả định.

Vì không có người phỏng vấn để trả lời các câu hỏi làm rõ, chúng ta sẽ tự định nghĩa một số trường hợp sử dụng và ràng buộc.

### Các trường hợp sử dụng (Use cases)

#### Chúng ta sẽ giới hạn bài toán, chỉ xử lý các trường hợp sử dụng sau

* **Dịch vụ** thu thập (crawl) một danh sách URL:
    * Tạo chỉ mục ngược (reverse index) từ các từ tới các trang chứa từ khóa tìm kiếm
    * Tạo tiêu đề và đoạn trích (snippet) cho các trang
        * Tiêu đề và đoạn trích là tĩnh, chúng không thay đổi theo câu truy vấn tìm kiếm
* **Người dùng** nhập một từ khóa tìm kiếm và thấy danh sách các trang liên quan kèm tiêu đề và đoạn trích do crawler tạo ra
    * Với trường hợp sử dụng này, chỉ cần phác thảo các thành phần và tương tác ở mức tổng quan, không cần đi sâu
* **Dịch vụ** có tính sẵn sàng cao

#### Ngoài phạm vi

* Phân tích số liệu tìm kiếm (search analytics)
* Kết quả tìm kiếm được cá nhân hóa
* Page rank (xếp hạng trang)

### Ràng buộc và giả định

#### Nêu các giả định

* Lưu lượng không phân bố đồng đều
    * Một số lượt tìm kiếm rất phổ biến, trong khi số khác chỉ được thực hiện một lần
* Chỉ hỗ trợ người dùng ẩn danh
* Việc tạo kết quả tìm kiếm phải nhanh
* Web crawler không được rơi vào vòng lặp vô hạn
    * Chúng ta sẽ rơi vào vòng lặp vô hạn nếu đồ thị chứa chu trình
* 1 tỷ liên kết cần thu thập
    * Các trang cần được thu thập định kỳ để đảm bảo độ mới
    * Tần suất làm mới trung bình khoảng một lần mỗi tuần, thường xuyên hơn với các trang web phổ biến
        * 4 tỷ liên kết được thu thập mỗi tháng
    * Kích thước lưu trữ trung bình của mỗi trang web: 500 KB
        * Để đơn giản, tính các thay đổi như trang mới
* 100 tỷ lượt tìm kiếm mỗi tháng

Hãy luyện tập sử dụng các hệ thống truyền thống hơn - đừng dùng các hệ thống có sẵn như [solr](http://lucene.apache.org/solr/) hoặc [nutch](http://nutch.apache.org/).

#### Tính toán mức sử dụng

**Hãy hỏi rõ người phỏng vấn xem bạn có nên thực hiện các phép tính ước lượng nhanh (back-of-the-envelope) về mức sử dụng hay không.**

* 2 PB nội dung trang được lưu trữ mỗi tháng
    * 500 KB mỗi trang * 4 tỷ liên kết được thu thập mỗi tháng
    * 72 PB nội dung trang được lưu trữ trong 3 năm
* 1.600 request ghi mỗi giây
* 40.000 request tìm kiếm mỗi giây

Bảng quy đổi tiện dụng:

* 2,5 triệu giây mỗi tháng
* 1 request mỗi giây = 2,5 triệu request mỗi tháng
* 40 request mỗi giây = 100 triệu request mỗi tháng
* 400 request mỗi giây = 1 tỷ request mỗi tháng

## Bước 2: Tạo thiết kế tổng quan

> Phác thảo một thiết kế tổng quan với tất cả các thành phần quan trọng.

![Imgur](http://i.imgur.com/xjdAAUv.png)

## Bước 3: Thiết kế các thành phần cốt lõi

> Đi sâu vào chi tiết của từng thành phần cốt lõi.

### Trường hợp sử dụng: Dịch vụ thu thập một danh sách URL

Chúng ta giả định đã có một danh sách ban đầu `links_to_crawl` được xếp hạng ban đầu dựa trên mức độ phổ biến chung của trang web. Nếu giả định này không hợp lý, chúng ta có thể khởi tạo (seed) crawler bằng các trang web phổ biến có liên kết tới nội dung bên ngoài như [Yahoo](https://www.yahoo.com/), [DMOZ](http://www.dmoz.org/), v.v.

Chúng ta sẽ dùng một bảng `crawled_links` để lưu các liên kết đã xử lý cùng chữ ký trang (page signature) của chúng.

Chúng ta có thể lưu `links_to_crawl` và `crawled_links` trong một **NoSQL Database** dạng key-value. Với các liên kết đã xếp hạng trong `links_to_crawl`, chúng ta có thể dùng [Redis](https://redis.io/) với sorted set để duy trì thứ hạng của các liên kết trang. Chúng ta nên thảo luận về [các trường hợp sử dụng và sự đánh đổi giữa việc chọn SQL hay NoSQL](../../../README.md#sql-hay-nosql).

* **Crawler Service** xử lý từng liên kết trang bằng cách thực hiện lặp lại các bước sau:
    * Lấy liên kết trang có thứ hạng cao nhất để thu thập
        * Kiểm tra `crawled_links` trong **NoSQL Database** xem có bản ghi nào có chữ ký trang tương tự không
            * Nếu đã có trang tương tự, giảm độ ưu tiên của liên kết trang đó
                * Điều này ngăn chúng ta rơi vào chu trình
                * Tiếp tục
            * Ngược lại, thu thập liên kết
                * Thêm một công việc vào hàng đợi của **Reverse Index Service** để tạo [chỉ mục ngược](https://en.wikipedia.org/wiki/Search_engine_indexing)
                * Thêm một công việc vào hàng đợi của **Document Service** để tạo tiêu đề và đoạn trích tĩnh
                * Tạo chữ ký trang
                * Xóa liên kết khỏi `links_to_crawl` trong **NoSQL Database**
                * Chèn liên kết trang và chữ ký vào `crawled_links` trong **NoSQL Database**

**Hãy hỏi rõ người phỏng vấn xem bạn được kỳ vọng viết bao nhiêu code**.

`PagesDataStore` là một lớp trừu tượng trong **Crawler Service**, sử dụng **NoSQL Database**:

```python
class PagesDataStore(object):

    def __init__(self, db);
        self.db = db
        ...

    def add_link_to_crawl(self, url):
        """Thêm liên kết đã cho vào `links_to_crawl`."""
        ...

    def remove_link_to_crawl(self, url):
        """Xóa liên kết đã cho khỏi `links_to_crawl`."""
        ...

    def reduce_priority_link_to_crawl(self, url)
        """Giảm độ ưu tiên của một liên kết trong `links_to_crawl` để tránh chu trình."""
        ...

    def extract_max_priority_page(self):
        """Trả về liên kết có độ ưu tiên cao nhất trong `links_to_crawl`."""
        ...

    def insert_crawled_link(self, url, signature):
        """Thêm liên kết đã cho vào `crawled_links`."""
        ...

    def crawled_similar(self, signature):
        """Xác định xem đã thu thập trang nào khớp với chữ ký đã cho hay chưa"""
        ...
```

`Page` là một lớp trừu tượng trong **Crawler Service**, đóng gói một trang, nội dung, các URL con và chữ ký của nó:

```python
class Page(object):

    def __init__(self, url, contents, child_urls, signature):
        self.url = url
        self.contents = contents
        self.child_urls = child_urls
        self.signature = signature
```

`Crawler` là class chính trong **Crawler Service**, được cấu thành từ `Page` và `PagesDataStore`.

```python
class Crawler(object):

    def __init__(self, data_store, reverse_index_queue, doc_index_queue):
        self.data_store = data_store
        self.reverse_index_queue = reverse_index_queue
        self.doc_index_queue = doc_index_queue

    def create_signature(self, page):
        """Tạo chữ ký dựa trên URL và nội dung."""
        ...

    def crawl_page(self, page):
        for url in page.child_urls:
            self.data_store.add_link_to_crawl(url)
        page.signature = self.create_signature(page)
        self.data_store.remove_link_to_crawl(page.url)
        self.data_store.insert_crawled_link(page.url, page.signature)

    def crawl(self):
        while True:
            page = self.data_store.extract_max_priority_page()
            if page is None:
                break
            if self.data_store.crawled_similar(page.signature):
                self.data_store.reduce_priority_link_to_crawl(page.url)
            else:
                self.crawl_page(page)
```

### Xử lý trùng lặp

Chúng ta cần cẩn thận để web crawler không bị rơi vào vòng lặp vô hạn, điều xảy ra khi đồ thị chứa chu trình.

**Hãy hỏi rõ người phỏng vấn xem bạn được kỳ vọng viết bao nhiêu code**.

Chúng ta sẽ muốn loại bỏ các URL trùng lặp:

* Với các danh sách nhỏ, chúng ta có thể dùng thứ gì đó như `sort | unique`
* Với 1 tỷ liên kết cần thu thập, chúng ta có thể dùng **MapReduce** để chỉ xuất ra những mục có tần suất bằng 1

```python
class RemoveDuplicateUrls(MRJob):

    def mapper(self, _, line):
        yield line, 1

    def reducer(self, key, values):
        total = sum(values)
        if total == 1:
            yield key, total
```

Phát hiện nội dung trùng lặp phức tạp hơn. Chúng ta có thể tạo một chữ ký dựa trên nội dung của trang và so sánh hai chữ ký để đánh giá mức độ tương đồng. Một số thuật toán tiềm năng là [chỉ số Jaccard (Jaccard index)](https://en.wikipedia.org/wiki/Jaccard_index) và [độ tương đồng cosine (cosine similarity)](https://en.wikipedia.org/wiki/Cosine_similarity).

### Xác định khi nào cập nhật kết quả thu thập

Các trang cần được thu thập định kỳ để đảm bảo độ mới. Kết quả thu thập có thể có một trường `timestamp` cho biết lần cuối cùng trang được thu thập. Sau một khoảng thời gian mặc định, chẳng hạn một tuần, tất cả các trang nên được làm mới. Các trang web được cập nhật thường xuyên hoặc phổ biến hơn có thể được làm mới với chu kỳ ngắn hơn.

Mặc dù chúng ta sẽ không đi sâu vào chi tiết phân tích số liệu, chúng ta có thể khai phá dữ liệu (data mining) để xác định thời gian trung bình trước khi một trang cụ thể được cập nhật, và dùng thống kê đó để quyết định tần suất thu thập lại trang.

Chúng ta cũng có thể chọn hỗ trợ file `Robots.txt`, cho phép quản trị viên web (webmaster) kiểm soát tần suất thu thập.

### Trường hợp sử dụng: Người dùng nhập một từ khóa tìm kiếm và thấy danh sách các trang liên quan kèm tiêu đề và đoạn trích

* **Client** gửi một request tới **Web Server**, đang chạy như một [reverse proxy](../../../README.md#reverse-proxy-máy-chủ-web)
* **Web Server** chuyển tiếp request tới máy chủ **Query API**
* Máy chủ **Query API** thực hiện các bước sau:
    * Phân tích câu truy vấn
        * Loại bỏ markup
        * Tách văn bản thành các thuật ngữ (term)
        * Sửa lỗi chính tả
        * Chuẩn hóa chữ hoa/chữ thường
        * Chuyển đổi câu truy vấn để dùng các phép toán boolean
    * Dùng **Reverse Index Service** để tìm các tài liệu khớp với câu truy vấn
        * **Reverse Index Service** xếp hạng các kết quả khớp và trả về những kết quả đứng đầu
    * Dùng **Document Service** để trả về tiêu đề và đoạn trích

Chúng ta sẽ dùng một [**REST API**](../../../README.md#chuyển-giao-trạng-thái-đại-diện-representational-state-transfer---rest) công khai:

```
$ curl https://search.com/api/v1/search?query=hello+world
```

Phản hồi (Response):

```
{
    "title": "foo's title",
    "snippet": "foo's snippet",
    "link": "https://foo.com",
},
{
    "title": "bar's title",
    "snippet": "bar's snippet",
    "link": "https://bar.com",
},
{
    "title": "baz's title",
    "snippet": "baz's snippet",
    "link": "https://baz.com",
},
```

Với giao tiếp nội bộ, chúng ta có thể dùng [gọi thủ tục từ xa (Remote Procedure Call)](../../../README.md#gọi-thủ-tục-từ-xa-remote-procedure-call---rpc).

## Bước 4: Mở rộng thiết kế

> Xác định và xử lý các điểm nghẽn dựa trên các ràng buộc.

![Imgur](http://i.imgur.com/bWxPtQA.png)

**Quan trọng: Đừng nhảy thẳng từ thiết kế ban đầu sang thiết kế cuối cùng!**

Hãy nói rõ rằng bạn sẽ 1) **Đo hiệu năng/Kiểm thử tải (Benchmark/Load Test)**, 2) **Phân tích hiệu năng (Profile)** để tìm điểm nghẽn, 3) xử lý các điểm nghẽn đồng thời đánh giá các phương án thay thế và sự đánh đổi, và 4) lặp lại. Xem [Thiết kế một hệ thống mở rộng đến hàng triệu người dùng trên AWS](../scaling_aws/README.md) để có ví dụ về cách mở rộng dần thiết kế ban đầu.

Điều quan trọng là thảo luận về những điểm nghẽn bạn có thể gặp phải với thiết kế ban đầu và cách bạn xử lý từng điểm nghẽn. Ví dụ, những vấn đề nào được giải quyết khi thêm một **Load Balancer** với nhiều **Web Server**? **CDN**? **Master-Slave Replicas**? Đâu là các phương án thay thế và **sự đánh đổi (Trade-Offs)** của từng phương án?

Chúng ta sẽ bổ sung một số thành phần để hoàn thiện thiết kế và giải quyết các vấn đề về khả năng mở rộng. Các bộ cân bằng tải nội bộ không được thể hiện để sơ đồ đỡ rối.

*Để tránh lặp lại các phần thảo luận*, hãy tham khảo các [chủ đề thiết kế hệ thống](../../../README.md#mục-lục-các-chủ-đề-thiết-kế-hệ-thống) sau để biết các điểm thảo luận chính, các sự đánh đổi và các phương án thay thế:

* [DNS](../../../README.md#hệ-thống-tên-miền-domain-name-system---dns)
* [Bộ cân bằng tải (Load balancer)](../../../README.md#bộ-cân-bằng-tải-load-balancer)
* [Mở rộng theo chiều ngang (Horizontal scaling)](../../../README.md#mở-rộng-theo-chiều-ngang-horizontal-scaling)
* [Máy chủ web (reverse proxy)](../../../README.md#reverse-proxy-máy-chủ-web)
* [Máy chủ API (tầng ứng dụng)](../../../README.md#tầng-ứng-dụng-application-layer)
* [Bộ nhớ đệm (Cache)](../../../README.md#bộ-nhớ-đệm-cache)
* [NoSQL](../../../README.md#nosql)
* [Các mô hình nhất quán](../../../README.md#các-mô-hình-nhất-quán-consistency-patterns)
* [Các mô hình đảm bảo tính sẵn sàng](../../../README.md#các-mô-hình-đảm-bảo-tính-sẵn-sàng-availability-patterns)

Một số lượt tìm kiếm rất phổ biến, trong khi số khác chỉ được thực hiện một lần. Các truy vấn phổ biến có thể được phục vụ từ một **Memory Cache** như Redis hoặc Memcached để giảm thời gian phản hồi và tránh làm quá tải **Reverse Index Service** và **Document Service**. **Memory Cache** cũng hữu ích để xử lý lưu lượng phân bố không đồng đều và các đợt tăng đột biến. Đọc tuần tự 1 MB từ bộ nhớ mất khoảng 250 micro giây, trong khi đọc từ SSD mất gấp 4 lần và từ đĩa mất gấp 80 lần.<sup><a href=../../../README.md#các-con-số-về-độ-trễ-mà-mọi-lập-trình-viên-nên-biết>1</a></sup>

Dưới đây là một số tối ưu khác cho **Crawling Service**:

* Để xử lý kích thước dữ liệu và tải request, **Reverse Index Service** và **Document Service** nhiều khả năng sẽ cần sử dụng nhiều sharding và federation.
* Tra cứu DNS có thể là một điểm nghẽn, **Crawler Service** có thể tự duy trì bộ tra cứu DNS riêng được làm mới định kỳ
* **Crawler Service** có thể cải thiện hiệu năng và giảm sử dụng bộ nhớ bằng cách giữ nhiều kết nối mở cùng lúc, kỹ thuật này được gọi là [connection pooling (nhóm kết nối)](https://en.wikipedia.org/wiki/Connection_pool)
    * Chuyển sang [UDP](../../../README.md#giao-thức-gói-dữ-liệu-người-dùng-user-datagram-protocol---udp) cũng có thể tăng hiệu năng
* Thu thập dữ liệu web tiêu tốn nhiều băng thông, hãy đảm bảo có đủ băng thông để duy trì thông lượng cao

## Các điểm thảo luận bổ sung

> Các chủ đề bổ sung để đi sâu, tùy thuộc vào phạm vi bài toán và thời gian còn lại.

### Các mô hình mở rộng SQL

* [Bản sao đọc (Read replicas)](../../../README.md#nhân-bản-master-slave-master-slave-replication)
* [Liên kết (Federation)](../../../README.md#liên-kết-federation)
* [Phân mảnh (Sharding)](../../../README.md#phân-mảnh-sharding)
* [Phi chuẩn hóa (Denormalization)](../../../README.md#phi-chuẩn-hóa-denormalization)
* [Tinh chỉnh SQL (SQL Tuning)](../../../README.md#tinh-chỉnh-sql-sql-tuning)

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
