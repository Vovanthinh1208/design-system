# Thiết kế cấu trúc dữ liệu cho một mạng xã hội

> **Ghi chú về file này:** `README-zh-Hans.md` vốn là bản dịch tiếng Trung giản thể của lời giải này. Trong fork này, file đã được Việt hóa và có nội dung giống [README.md](README.md), dựa trên phiên bản tiếng Anh mới nhất. Bản tiếng Trung gốc: [README-zh-Hans.md trên repository gốc](https://github.com/donnemartin/system-design-primer/blob/master/system_design/social_graph/README-zh-Hans.md).

*Lưu ý: Tài liệu này liên kết trực tiếp tới các phần liên quan trong [các chủ đề thiết kế hệ thống](../../../README.md#mục-lục-các-chủ-đề-thiết-kế-hệ-thống) để tránh trùng lặp. Hãy tham khảo nội dung được liên kết để biết các điểm thảo luận chung, các sự đánh đổi và các phương án thay thế.*

## Bước 1: Phác thảo các trường hợp sử dụng và ràng buộc

> Thu thập yêu cầu và xác định phạm vi bài toán.
> Đặt câu hỏi để làm rõ các trường hợp sử dụng và ràng buộc.
> Thảo luận về các giả định.

Vì không có người phỏng vấn để trả lời các câu hỏi làm rõ, chúng ta sẽ tự định nghĩa một số trường hợp sử dụng và ràng buộc.

### Các trường hợp sử dụng (Use cases)

#### Chúng ta sẽ giới hạn bài toán, chỉ xử lý các trường hợp sử dụng sau

* **Người dùng** tìm kiếm một người nào đó và thấy đường đi ngắn nhất tới người được tìm
* **Dịch vụ** có tính sẵn sàng cao

### Ràng buộc và giả định

#### Nêu các giả định

* Lưu lượng không phân bố đồng đều
    * Một số lượt tìm kiếm phổ biến hơn những lượt khác, trong khi số khác chỉ được thực hiện một lần
* Dữ liệu đồ thị không thể chứa vừa trên một máy duy nhất
* Các cạnh của đồ thị không có trọng số
* 100 triệu người dùng
* Trung bình 50 bạn bè mỗi người dùng
* 1 tỷ lượt tìm kiếm bạn bè mỗi tháng

Hãy luyện tập sử dụng các hệ thống truyền thống hơn - đừng dùng các giải pháp chuyên cho đồ thị như [GraphQL](http://graphql.org/) hoặc một cơ sở dữ liệu đồ thị như [Neo4j](https://neo4j.com/)

#### Tính toán mức sử dụng

**Hãy hỏi rõ người phỏng vấn xem bạn có nên thực hiện các phép tính ước lượng nhanh (back-of-the-envelope) về mức sử dụng hay không.**

* 5 tỷ mối quan hệ bạn bè
    * 100 triệu người dùng * trung bình 50 bạn bè mỗi người dùng
* 400 request tìm kiếm mỗi giây

Bảng quy đổi tiện dụng:

* 2,5 triệu giây mỗi tháng
* 1 request mỗi giây = 2,5 triệu request mỗi tháng
* 40 request mỗi giây = 100 triệu request mỗi tháng
* 400 request mỗi giây = 1 tỷ request mỗi tháng

## Bước 2: Tạo thiết kế tổng quan

> Phác thảo một thiết kế tổng quan với tất cả các thành phần quan trọng.

![Imgur](http://i.imgur.com/wxXyq2J.png)

## Bước 3: Thiết kế các thành phần cốt lõi

> Đi sâu vào chi tiết của từng thành phần cốt lõi.

### Trường hợp sử dụng: Người dùng tìm kiếm một người nào đó và thấy đường đi ngắn nhất tới người được tìm

**Hãy hỏi rõ người phỏng vấn xem bạn được kỳ vọng viết bao nhiêu code**.

Nếu không có ràng buộc về hàng triệu người dùng (đỉnh - vertex) và hàng tỷ mối quan hệ bạn bè (cạnh - edge), chúng ta có thể giải bài toán đường đi ngắn nhất không trọng số này bằng cách tiếp cận BFS (tìm kiếm theo chiều rộng) thông thường:

```python
class Graph(Graph):

    def shortest_path(self, source, dest):
        if source is None or dest is None:
            return None
        if source is dest:
            return [source.key]
        prev_node_keys = self._shortest_path(source, dest)
        if prev_node_keys is None:
            return None
        else:
            path_ids = [dest.key]
            prev_node_key = prev_node_keys[dest.key]
            while prev_node_key is not None:
                path_ids.append(prev_node_key)
                prev_node_key = prev_node_keys[prev_node_key]
            return path_ids[::-1]

    def _shortest_path(self, source, dest):
        queue = deque()
        queue.append(source)
        prev_node_keys = {source.key: None}
        source.visit_state = State.visited
        while queue:
            node = queue.popleft()
            if node is dest:
                return prev_node_keys
            prev_node = node
            for adj_node in node.adj_nodes.values():
                if adj_node.visit_state == State.unvisited:
                    queue.append(adj_node)
                    prev_node_keys[adj_node.key] = prev_node.key
                    adj_node.visit_state = State.visited
        return None
```

Chúng ta sẽ không thể chứa tất cả người dùng trên cùng một máy, nên sẽ cần [phân mảnh (shard)](../../../README.md#phân-mảnh-sharding) người dùng trên nhiều **Person Server** và truy cập chúng thông qua một **Lookup Service**.

* **Client** gửi một request tới **Web Server**, đang chạy như một [reverse proxy](../../../README.md#reverse-proxy-máy-chủ-web)
* **Web Server** chuyển tiếp request tới máy chủ **Search API**
* Máy chủ **Search API** chuyển tiếp request tới **User Graph Service**
* **User Graph Service** thực hiện các bước sau:
    * Dùng **Lookup Service** để tìm **Person Server** đang lưu thông tin của người dùng hiện tại
    * Tìm **Person Server** phù hợp để lấy danh sách `friend_ids` của người dùng hiện tại
    * Chạy tìm kiếm BFS với người dùng hiện tại làm `source` và `friend_ids` của người dùng hiện tại làm id cho mỗi `adjacent_node`
    * Để lấy `adjacent_node` từ một id cho trước:
        * **User Graph Service** sẽ *lại* phải giao tiếp với **Lookup Service** để xác định **Person Server** nào đang lưu `adjacent_node` khớp với id đã cho (có tiềm năng tối ưu)

**Hãy hỏi rõ người phỏng vấn xem bạn nên viết bao nhiêu code**.

**Lưu ý**: Phần xử lý lỗi được lược bỏ dưới đây cho đơn giản. Hãy hỏi xem bạn có nên viết code xử lý lỗi đầy đủ hay không.

Triển khai **Lookup Service**:

```python
class LookupService(object):

    def __init__(self):
        self.lookup = self._init_lookup()  # khóa: person_id, giá trị: person_server

    def _init_lookup(self):
        ...

    def lookup_person_server(self, person_id):
        return self.lookup[person_id]
```

Triển khai **Person Server**:

```python
class PersonServer(object):

    def __init__(self):
        self.people = {}  # khóa: person_id, giá trị: person

    def add_person(self, person):
        ...

    def people(self, ids):
        results = []
        for id in ids:
            if id in self.people:
                results.append(self.people[id])
        return results
```

Triển khai **Person**:

```python
class Person(object):

    def __init__(self, id, name, friend_ids):
        self.id = id
        self.name = name
        self.friend_ids = friend_ids
```

Triển khai **User Graph Service**:

```python
class UserGraphService(object):

    def __init__(self, lookup_service):
        self.lookup_service = lookup_service

    def person(self, person_id):
        person_server = self.lookup_service.lookup_person_server(person_id)
        return person_server.people([person_id])

    def shortest_path(self, source_key, dest_key):
        if source_key is None or dest_key is None:
            return None
        if source_key is dest_key:
            return [source_key]
        prev_node_keys = self._shortest_path(source_key, dest_key)
        if prev_node_keys is None:
            return None
        else:
            # Duyệt ngược path_ids, bắt đầu từ dest_key
            path_ids = [dest_key]
            prev_node_key = prev_node_keys[dest_key]
            while prev_node_key is not None:
                path_ids.append(prev_node_key)
                prev_node_key = prev_node_keys[prev_node_key]
            # Đảo ngược danh sách vì ta đã duyệt ngược
            return path_ids[::-1]

    def _shortest_path(self, source_key, dest_key, path):
        # Dùng id để lấy Person
        source = self.person(source_key)
        # Cập nhật hàng đợi BFS
        queue = deque()
        queue.append(source)
        # prev_node_keys ghi lại từng bước nhảy (hop) từ
        # source_key tới dest_key
        prev_node_keys = {source_key: None}
        # Dùng visited_ids để theo dõi những node đã
        # thăm; điều này khác với BFS thông thường, nơi
        # trạng thái đó có thể được lưu ngay trong node
        visited_ids = set()
        visited_ids.add(source.id)
        while queue:
            node = queue.popleft()
            if node.key is dest_key:
                return prev_node_keys
            prev_node = node
            for friend_id in node.friend_ids:
                if friend_id not in visited_ids:
                    friend_node = self.person(friend_id)
                    queue.append(friend_node)
                    prev_node_keys[friend_id] = prev_node.key
                    visited_ids.add(friend_id)
        return None
```

Chúng ta sẽ dùng một [**REST API**](../../../README.md#chuyển-giao-trạng-thái-đại-diện-representational-state-transfer---rest) công khai:

```
$ curl https://social.com/api/v1/friend_search?person_id=1234
```

Phản hồi (Response):

```
{
    "person_id": "100",
    "name": "foo",
    "link": "https://social.com/foo",
},
{
    "person_id": "53",
    "name": "bar",
    "link": "https://social.com/bar",
},
{
    "person_id": "1234",
    "name": "baz",
    "link": "https://social.com/baz",
},
```

Với giao tiếp nội bộ, chúng ta có thể dùng [gọi thủ tục từ xa (Remote Procedure Call)](../../../README.md#gọi-thủ-tục-từ-xa-remote-procedure-call---rpc).

## Bước 4: Mở rộng thiết kế

> Xác định và xử lý các điểm nghẽn dựa trên các ràng buộc.

![Imgur](http://i.imgur.com/cdCv5g7.png)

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

Để đáp ứng ràng buộc 400 request đọc mỗi giây *trung bình* (cao hơn vào giờ cao điểm), dữ liệu người dùng có thể được phục vụ từ một **Memory Cache** như Redis hoặc Memcached để giảm thời gian phản hồi và giảm lưu lượng tới các dịch vụ downstream. Điều này có thể đặc biệt hữu ích với những người thực hiện nhiều lượt tìm kiếm liên tiếp và những người có nhiều kết nối. Đọc tuần tự 1 MB từ bộ nhớ mất khoảng 250 micro giây, trong khi đọc từ SSD mất gấp 4 lần và từ đĩa mất gấp 80 lần.<sup><a href=../../../README.md#các-con-số-về-độ-trễ-mà-mọi-lập-trình-viên-nên-biết>1</a></sup>

Dưới đây là các tối ưu bổ sung:

* Lưu toàn bộ hoặc một phần kết quả duyệt BFS trong **Memory Cache** để tăng tốc các lần tra cứu sau
* Tính toán theo lô (batch) ngoại tuyến (offline) rồi lưu toàn bộ hoặc một phần kết quả duyệt BFS trong một **NoSQL Database** để tăng tốc các lần tra cứu sau
* Giảm số lần nhảy giữa các máy bằng cách gom theo lô các lượt tra cứu bạn bè nằm trên cùng một **Person Server**
    * [Phân mảnh (shard)](../../../README.md#phân-mảnh-sharding) các **Person Server** theo vị trí để cải thiện thêm, vì bạn bè thường sống gần nhau
* Thực hiện đồng thời hai lượt tìm kiếm BFS, một bắt đầu từ nguồn và một bắt đầu từ đích, sau đó hợp nhất hai đường đi
* Bắt đầu tìm kiếm BFS từ những người có số lượng bạn bè lớn, vì họ có nhiều khả năng giảm được số [bậc phân cách (degrees of separation)](https://en.wikipedia.org/wiki/Six_degrees_of_separation) giữa người dùng hiện tại và mục tiêu tìm kiếm
* Đặt giới hạn dựa trên thời gian hoặc số bước nhảy trước khi hỏi người dùng có muốn tiếp tục tìm kiếm không, vì trong một số trường hợp việc tìm kiếm có thể mất khá nhiều thời gian
* Dùng một **Graph Database** như [Neo4j](https://neo4j.com/) hoặc một ngôn ngữ truy vấn chuyên cho đồ thị như [GraphQL](http://graphql.org/) (nếu không có ràng buộc cấm sử dụng **Graph Database**)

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
