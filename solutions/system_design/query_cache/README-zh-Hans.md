# Thiết kế một bộ nhớ đệm key-value để lưu kết quả của các truy vấn gần đây nhất tới máy chủ web

> **Ghi chú về file này:** `README-zh-Hans.md` vốn là bản dịch tiếng Trung giản thể của lời giải này. Trong fork này, file đã được Việt hóa và có nội dung giống [README.md](README.md), dựa trên phiên bản tiếng Anh mới nhất. Bản tiếng Trung gốc: [README-zh-Hans.md trên repository gốc](https://github.com/donnemartin/system-design-primer/blob/master/system_design/query_cache/README-zh-Hans.md).

*Lưu ý: Tài liệu này liên kết trực tiếp tới các phần liên quan trong [các chủ đề thiết kế hệ thống](../../../README.md#mục-lục-các-chủ-đề-thiết-kế-hệ-thống) để tránh trùng lặp. Hãy tham khảo nội dung được liên kết để biết các điểm thảo luận chung, các sự đánh đổi và các phương án thay thế.*

*Lưu ý của bản dịch: trong mục lục của README, bài này có tên "Thiết kế một kho key-value cho công cụ tìm kiếm".*

## Bước 1: Phác thảo các trường hợp sử dụng và ràng buộc

> Thu thập yêu cầu và xác định phạm vi bài toán.
> Đặt câu hỏi để làm rõ các trường hợp sử dụng và ràng buộc.
> Thảo luận về các giả định.

Vì không có người phỏng vấn để trả lời các câu hỏi làm rõ, chúng ta sẽ tự định nghĩa một số trường hợp sử dụng và ràng buộc.

### Các trường hợp sử dụng (Use cases)

#### Chúng ta sẽ giới hạn bài toán, chỉ xử lý các trường hợp sử dụng sau

* **Người dùng** gửi một request tìm kiếm dẫn đến cache hit (tìm thấy trong cache)
* **Người dùng** gửi một request tìm kiếm dẫn đến cache miss (không tìm thấy trong cache)
* **Dịch vụ** có tính sẵn sàng cao

### Ràng buộc và giả định

#### Nêu các giả định

* Lưu lượng không phân bố đồng đều
    * Các truy vấn phổ biến hầu như luôn phải có trong cache
    * Cần xác định cách làm hết hạn/làm mới
* Phục vụ từ cache đòi hỏi tra cứu nhanh
* Độ trễ giữa các máy thấp
* Bộ nhớ của cache có hạn
    * Cần xác định giữ lại/loại bỏ những gì
    * Cần cache hàng triệu truy vấn
* 10 triệu người dùng
* 10 tỷ truy vấn mỗi tháng

#### Tính toán mức sử dụng

**Hãy hỏi rõ người phỏng vấn xem bạn có nên thực hiện các phép tính ước lượng nhanh (back-of-the-envelope) về mức sử dụng hay không.**

* Cache lưu một danh sách có thứ tự với key: truy vấn, value: kết quả
    * `query` - 50 byte
    * `title` - 20 byte
    * `snippet` - 200 byte
    * Tổng: 270 byte
* 2,7 TB dữ liệu cache mỗi tháng nếu cả 10 tỷ truy vấn đều là duy nhất và đều được lưu
    * 270 byte mỗi lượt tìm kiếm * 10 tỷ lượt tìm kiếm mỗi tháng
    * Các giả định cho biết bộ nhớ có hạn, cần xác định cách làm hết hạn nội dung
* 4.000 request mỗi giây

Bảng quy đổi tiện dụng:

* 2,5 triệu giây mỗi tháng
* 1 request mỗi giây = 2,5 triệu request mỗi tháng
* 40 request mỗi giây = 100 triệu request mỗi tháng
* 400 request mỗi giây = 1 tỷ request mỗi tháng

## Bước 2: Tạo thiết kế tổng quan

> Phác thảo một thiết kế tổng quan với tất cả các thành phần quan trọng.

![Imgur](http://i.imgur.com/KqZ3dSx.png)

## Bước 3: Thiết kế các thành phần cốt lõi

> Đi sâu vào chi tiết của từng thành phần cốt lõi.

### Trường hợp sử dụng: Người dùng gửi một request dẫn đến cache hit

Các truy vấn phổ biến có thể được phục vụ từ một **Memory Cache** như Redis hoặc Memcached để giảm độ trễ đọc và tránh làm quá tải **Reverse Index Service** và **Document Service**. Đọc tuần tự 1 MB từ bộ nhớ mất khoảng 250 micro giây, trong khi đọc từ SSD mất gấp 4 lần và từ đĩa mất gấp 80 lần.<sup><a href=../../../README.md#các-con-số-về-độ-trễ-mà-mọi-lập-trình-viên-nên-biết>1</a></sup>

Vì cache có dung lượng hạn chế, chúng ta sẽ dùng cách tiếp cận ít được dùng gần đây nhất (least recently used - LRU) để làm hết hạn các mục cũ hơn.

* **Client** gửi một request tới **Web Server**, đang chạy như một [reverse proxy](../../../README.md#reverse-proxy-máy-chủ-web)
* **Web Server** chuyển tiếp request tới máy chủ **Query API**
* Máy chủ **Query API** thực hiện các bước sau:
    * Phân tích câu truy vấn
        * Loại bỏ markup
        * Tách văn bản thành các thuật ngữ (term)
        * Sửa lỗi chính tả
        * Chuẩn hóa chữ hoa/chữ thường
        * Chuyển đổi câu truy vấn để dùng các phép toán boolean
    * Kiểm tra **Memory Cache** để tìm nội dung khớp với câu truy vấn
        * Nếu có cache hit trong **Memory Cache**, **Memory Cache** thực hiện các bước sau:
            * Cập nhật vị trí của mục đã cache lên đầu danh sách LRU
            * Trả về nội dung đã cache
        * Ngược lại, **Query API** thực hiện các bước sau:
            * Dùng **Reverse Index Service** để tìm các tài liệu khớp với câu truy vấn
                * **Reverse Index Service** xếp hạng các kết quả khớp và trả về những kết quả đứng đầu
            * Dùng **Document Service** để trả về tiêu đề và đoạn trích
            * Cập nhật **Memory Cache** với nội dung đó, đặt mục mới ở đầu danh sách LRU

#### Triển khai cache

Cache có thể dùng một danh sách liên kết đôi (doubly-linked list): các mục mới sẽ được thêm vào đầu (head), còn các mục cần làm hết hạn sẽ bị xóa khỏi cuối (tail). Chúng ta sẽ dùng một bảng băm (hash table) để tra cứu nhanh tới từng node của danh sách liên kết.

**Hãy hỏi rõ người phỏng vấn xem bạn được kỳ vọng viết bao nhiêu code**.

Triển khai **Query API Server**:

```python
class QueryApi(object):

    def __init__(self, memory_cache, reverse_index_service):
        self.memory_cache = memory_cache
        self.reverse_index_service = reverse_index_service

    def parse_query(self, query):
        """Loại bỏ markup, tách văn bản thành các thuật ngữ, xử lý lỗi chính tả,
        chuẩn hóa chữ hoa/thường, chuyển sang dùng các phép toán boolean.
        """
        ...

    def process_query(self, query):
        query = self.parse_query(query)
        results = self.memory_cache.get(query)
        if results is None:
            results = self.reverse_index_service.process_search(query)
            self.memory_cache.set(query, results)
        return results
```

Triển khai **Node**:

```python
class Node(object):

    def __init__(self, query, results):
        self.query = query
        self.results = results
```

Triển khai **LinkedList**:

```python
class LinkedList(object):

    def __init__(self):
        self.head = None
        self.tail = None

    def move_to_front(self, node):
        ...

    def append_to_front(self, node):
        ...

    def remove_from_tail(self):
        ...
```

Triển khai **Cache**:

```python
class Cache(object):

    def __init__(self, MAX_SIZE):
        self.MAX_SIZE = MAX_SIZE
        self.size = 0
        self.lookup = {}  # khóa: query, giá trị: node
        self.linked_list = LinkedList()

    def get(self, query)
        """Lấy kết quả truy vấn đã lưu từ cache.

        Truy cập một node sẽ đưa nó lên đầu danh sách LRU.
        """
        node = self.lookup[query]
        if node is None:
            return None
        self.linked_list.move_to_front(node)
        return node.results

    def set(self, results, query):
        """Đặt kết quả cho key truy vấn đã cho trong cache.

        Khi cập nhật một mục, đưa mục đó lên đầu danh sách LRU.
        Nếu mục là mới và cache đã đầy, xóa mục cũ nhất
        trước khi thêm mục mới.
        """
        node = self.lookup[query]
        if node is not None:
            # Key đã có trong cache, cập nhật giá trị
            node.results = results
            self.linked_list.move_to_front(node)
        else:
            # Key chưa có trong cache
            if self.size == self.MAX_SIZE:
                # Xóa mục cũ nhất khỏi danh sách liên kết và bảng tra cứu
                self.lookup.pop(self.linked_list.tail.query, None)
                self.linked_list.remove_from_tail()
            else:
                self.size += 1
            # Thêm key và value mới
            new_node = Node(query, results)
            self.linked_list.append_to_front(new_node)
            self.lookup[query] = new_node
```

#### Khi nào cập nhật cache

Cache nên được cập nhật khi:

* Nội dung trang thay đổi
* Trang bị xóa hoặc có trang mới được thêm vào
* Page rank (thứ hạng trang) thay đổi

Cách đơn giản nhất để xử lý các trường hợp này là đặt một khoảng thời gian tối đa mà một mục có thể nằm trong cache trước khi được cập nhật, thường được gọi là thời gian sống (time to live - TTL).

Tham khảo [Khi nào cập nhật cache](../../../README.md#khi-nào-cập-nhật-cache) để biết các sự đánh đổi và phương án thay thế. Cách tiếp cận trên mô tả [cache-aside](../../../README.md#cache-aside).

## Bước 4: Mở rộng thiết kế

> Xác định và xử lý các điểm nghẽn dựa trên các ràng buộc.

![Imgur](http://i.imgur.com/4j99mhe.png)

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
* [Các mô hình nhất quán](../../../README.md#các-mô-hình-nhất-quán-consistency-patterns)
* [Các mô hình đảm bảo tính sẵn sàng](../../../README.md#các-mô-hình-đảm-bảo-tính-sẵn-sàng-availability-patterns)

### Mở rộng Memory Cache ra nhiều máy

Để xử lý tải request lớn và lượng bộ nhớ lớn cần thiết, chúng ta sẽ mở rộng theo chiều ngang. Có ba lựa chọn chính về cách lưu dữ liệu trên cụm **Memory Cache**:

* **Mỗi máy trong cụm cache có cache riêng của nó** - Đơn giản, nhưng nhiều khả năng sẽ dẫn đến tỷ lệ cache hit thấp.
* **Mỗi máy trong cụm cache có một bản sao của cache** - Đơn giản, nhưng sử dụng bộ nhớ không hiệu quả.
* **Cache được [phân mảnh (shard)](../../../README.md#phân-mảnh-sharding) trên tất cả các máy trong cụm cache** - Phức tạp hơn, nhưng nhiều khả năng là lựa chọn tốt nhất. Chúng ta có thể dùng hàm băm để xác định máy nào có thể chứa kết quả đã cache của một truy vấn bằng `machine = hash(query)`. Nhiều khả năng chúng ta sẽ muốn dùng [băm nhất quán (consistent hashing)](../../../README.md#đang-phát-triển-under-development).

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
