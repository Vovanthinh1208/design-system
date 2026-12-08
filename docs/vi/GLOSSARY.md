# Bảng thuật ngữ (Glossary) — System Design Primer tiếng Việt

Bảng thuật ngữ này là chuẩn chung cho toàn bộ bản dịch tiếng Việt của [System Design Primer](https://github.com/donnemartin/system-design-primer) (tác giả: Donne Martin, giấy phép CC BY 4.0). Mọi tài liệu đã dịch đều dùng đúng cách dịch ghi ở đây; khi thêm hoặc sửa bản dịch, hãy tra bảng này trước.

Cột "Chủ đề liên quan" liên kết tới mục tương ứng trong [README tiếng Việt](../../README.md).

## Quy ước chung

| Quy ước | Cách áp dụng |
|---|---|
| Thuật ngữ quan trọng | Lần đầu xuất hiện trong một mục: dịch tiếng Việt kèm tiếng Anh trong ngoặc, ví dụ "bộ cân bằng tải (load balancer)". Các lần sau có thể dùng một trong hai cách. |
| Thuật ngữ giữ nguyên tiếng Anh | Những từ đã phổ biến trong cộng đồng lập trình Việt Nam hoặc khó dịch mà không mất nghĩa: request, response, cache, cache hit/miss, server/client (khi nói về vai trò), API, endpoint, session, cookie, node, shard, replica, master/slave, worker, job, queue (khi là tên thành phần trong sơ đồ), timeline, tweet, fan out, benchmark, profile, MapReduce, microservices, reverse proxy, failover, trade-off (dịch là "sự đánh đổi" nhưng giữ trong ngoặc). |
| Tên thành phần trong sơ đồ | Giữ nguyên tiếng Anh và in đậm như bản gốc (**Web Server**, **Write API**, **Memory Cache**, **SQL Read Replicas**, **Object Store**...) để khớp với chữ trong hình. |
| Mã nguồn, định danh | Không dịch: tên biến, hàm, class, bảng, cột, JSON key, URL, lệnh CLI, cú pháp SQL, HTTP method, chuỗi trong code. Chỉ dịch comment (`# ...`) và docstring (`"""..."""`); giữ nguyên các dòng dữ liệu mẫu trong docstring (ví dụ `(2016-01, url0), 1`) và dòng khai báo `# -*- coding: utf-8 -*-`. File `.py` và cell code tương ứng trong notebook phải được dịch giống nhau. |
| Tiêu đề bài viết tham khảo | Dịch tiêu đề sang tiếng Việt và giữ tiêu đề gốc tiếng Anh trong thuộc tính title của liên kết: `[Tiêu đề tiếng Việt](URL "Original English title")`, để người đọc vẫn tìm được nguồn gốc. Tên riêng (tên sản phẩm, công ty, bài báo khoa học như *Dynamo*, *Bigtable*) giữ nguyên. |
| Số liệu trong văn xuôi | Dùng quy ước tiếng Việt: dấu phẩy thập phân (1,27 KB; 99,9%), dấu chấm phân tách hàng nghìn (2.000; 40.000). Số liệu trong khối code (kể cả bảng độ trễ và bảng lũy thừa của 2, nơi chữ đã được dịch nhưng số giữ nguyên) giữ định dạng gốc để cột thẳng hàng. |
| "Source(s) and further reading" | Luôn dịch là "Nguồn và đọc thêm". |
| "Disadvantage(s): X" | Luôn dịch là "Nhược điểm: X". |
| "Use case" | "Trường hợp sử dụng". |
| "Clarify with your interviewer..." | "Hãy hỏi rõ người phỏng vấn...". |

## Bảng thuật ngữ

| Tiếng Anh | Tiếng Việt | Định nghĩa | Ví dụ | Chủ đề liên quan |
|---|---|---|---|---|
| Scalability | Khả năng mở rộng | Hiệu năng của dịch vụ tăng tương ứng với lượng tài nguyên được bổ sung. | Thêm máy chủ thì phục vụ được nhiều người dùng hơn theo tỷ lệ tương ứng. | [Hiệu năng và khả năng mở rộng](../../README.md#hiệu-năng-và-khả-năng-mở-rộng-performance-vs-scalability) |
| Performance | Hiệu năng | Mức độ nhanh/hiệu quả khi hệ thống xử lý công việc; vấn đề hiệu năng thể hiện ngay cả với một người dùng. | Trang tải chậm dù chỉ có một người truy cập. | [Hiệu năng và khả năng mở rộng](../../README.md#hiệu-năng-và-khả-năng-mở-rộng-performance-vs-scalability) |
| Availability | Tính sẵn sàng | Mọi request đều nhận được phản hồi; thường đo bằng % thời gian hoạt động. | Dịch vụ "bốn số 9" (99,99%). | [Tính sẵn sàng qua các con số](../../README.md#tính-sẵn-sàng-qua-các-con-số) |
| Consistency | Tính nhất quán | Mọi thao tác đọc nhận được dữ liệu ghi gần nhất hoặc một lỗi (theo định lý CAP). | Sau khi chuyển tiền, mọi truy vấn số dư đều thấy số mới. | [Các mô hình nhất quán](../../README.md#các-mô-hình-nhất-quán-consistency-patterns) |
| Partition tolerance | Khả năng chịu phân vùng | Hệ thống tiếp tục hoạt động khi mạng bị chia cắt tùy ý. | Hai trung tâm dữ liệu mất liên lạc nhưng vẫn phục vụ. | [Định lý CAP](../../README.md#định-lý-cap) |
| CAP theorem | Định lý CAP | Hệ phân tán chỉ đảm bảo được hai trong ba: C, A, P. | Chọn CP hoặc AP. | [Định lý CAP](../../README.md#định-lý-cap) |
| Latency | Độ trễ | Thời gian để thực hiện một hành động hoặc tạo ra một kết quả. | Một lượt khứ hồi trong trung tâm dữ liệu ~500 us. | [Độ trễ và thông lượng](../../README.md#độ-trễ-và-thông-lượng-latency-vs-throughput) |
| Throughput | Thông lượng | Số hành động/kết quả trên một đơn vị thời gian. | 4.000 request mỗi giây. | [Độ trễ và thông lượng](../../README.md#độ-trễ-và-thông-lượng-latency-vs-throughput) |
| Trade-off | Sự đánh đổi | Được cái này thì phải chấp nhận mất cái khác. | Nhất quán mạnh đổi lấy độ trễ ghi cao hơn. | [Mục lục chủ đề](../../README.md#mục-lục-các-chủ-đề-thiết-kế-hệ-thống) |
| Weak consistency | Nhất quán yếu | Sau khi ghi, thao tác đọc có thể thấy hoặc không thấy dữ liệu mới. | memcached, VoIP. | [Nhất quán yếu](../../README.md#nhất-quán-yếu-weak-consistency) |
| Eventual consistency | Nhất quán cuối cùng | Sau khi ghi, các thao tác đọc cuối cùng sẽ thấy dữ liệu mới; nhân bản bất đồng bộ. | DNS, email. | [Nhất quán cuối cùng](../../README.md#nhất-quán-cuối-cùng-eventual-consistency) |
| Strong consistency | Nhất quán mạnh | Sau khi ghi, các thao tác đọc thấy ngay dữ liệu mới; nhân bản đồng bộ. | Hệ thống file, RDBMS. | [Nhất quán mạnh](../../README.md#nhất-quán-mạnh-strong-consistency) |
| Fail-over / Failover | Chuyển đổi dự phòng (fail-over) | Tự động chuyển sang máy/thành phần dự phòng khi thành phần chính gặp sự cố. | Máy bị động tiếp quản IP của máy chủ động khi mất heartbeat. | [Fail-over](../../README.md#chuyển-đổi-dự-phòng-fail-over) |
| Active-passive | Chủ động - bị động | Chỉ máy chủ động xử lý lưu lượng; máy bị động chờ (nóng/lạnh) để tiếp quản. | Failover master-slave. | [Active-passive](../../README.md#chủ-động---bị-động-active-passive) |
| Active-active | Chủ động - chủ động | Cả hai máy cùng xử lý lưu lượng, chia tải cho nhau. | Failover master-master. | [Active-active](../../README.md#chủ-động---chủ-động-active-active) |
| Heartbeat | Tín hiệu nhịp tim (heartbeat) | Tín hiệu định kỳ giữa các máy để biết máy kia còn sống. | Mất heartbeat thì kích hoạt failover. | [Active-passive](../../README.md#chủ-động---bị-động-active-passive) |
| Replication | Nhân bản | Sao chép dữ liệu sang nhiều node để tăng tính sẵn sàng/khả năng đọc. | Master nhân bản thao tác ghi sang các slave. | [Nhân bản](../../README.md#nhân-bản-replication) |
| Database replication | Nhân bản cơ sở dữ liệu | Nhân bản áp dụng cho cơ sở dữ liệu. | MySQL read replica. | [RDBMS](../../README.md#hệ-quản-trị-cơ-sở-dữ-liệu-quan-hệ-relational-database-management-system---rdbms) |
| Master-slave replication | Nhân bản master-slave | Master nhận đọc/ghi, slave chỉ phục vụ đọc. | Hệ thống chạy chế độ chỉ đọc khi master hỏng. | [Nhân bản master-slave](../../README.md#nhân-bản-master-slave-master-slave-replication) |
| Master-master replication | Nhân bản master-master | Hai master cùng nhận đọc/ghi và phối hợp khi ghi. | Một master hỏng, master còn lại vẫn nhận ghi. | [Nhân bản master-master](../../README.md#nhân-bản-master-master-master-master-replication) |
| Read replica | Bản sao đọc (read replica) | Bản sao cơ sở dữ liệu chỉ phục vụ đọc. | **SQL Read Replicas** xử lý cache miss. | [Nhân bản master-slave](../../README.md#nhân-bản-master-slave-master-slave-replication) |
| Replication lag | Độ trễ nhân bản | Khoảng thời gian dữ liệu ghi ở master chưa có trên replica. | Càng nhiều slave, độ trễ nhân bản càng lớn. | [Nhược điểm: nhân bản](../../README.md#nhược-điểm-nhân-bản) |
| Federation | Liên kết (federation) | Chia cơ sở dữ liệu theo chức năng (functional partitioning). | Ba DB riêng: forums, users, products. | [Federation](../../README.md#liên-kết-federation) |
| Sharding | Phân mảnh (sharding) | Phân phối dữ liệu trên nhiều DB, mỗi DB giữ một tập con. | Shard bảng users theo vị trí địa lý. | [Sharding](../../README.md#phân-mảnh-sharding) |
| Database sharding | Phân mảnh cơ sở dữ liệu | Sharding áp dụng cho cơ sở dữ liệu. | Thêm shard khi số người dùng tăng. | [Sharding](../../README.md#phân-mảnh-sharding) |
| Partitioning | Phân vùng | Chia dữ liệu/bảng thành các phần nhỏ hơn. | Partition bảng để giữ điểm nóng trong bộ nhớ. | [Tinh chỉnh SQL](../../README.md#tinh-chỉnh-sql-sql-tuning) |
| Consistent hashing | Băm nhất quán | Kỹ thuật băm giảm lượng dữ liệu phải di chuyển khi thêm/bớt node. | Hàm sharding dựa trên consistent hashing. | [Sharding](../../README.md#phân-mảnh-sharding) |
| Denormalization | Phi chuẩn hóa | Ghi bản sao dư thừa của dữ liệu để tránh join tốn kém, đổi lấy hiệu năng ghi. | Materialized view trong PostgreSQL. | [Denormalization](../../README.md#phi-chuẩn-hóa-denormalization) |
| SQL tuning | Tinh chỉnh SQL | Tối ưu lược đồ, chỉ mục, truy vấn dựa trên benchmark/profile. | Dùng `CHAR` cho trường độ dài cố định. | [Tinh chỉnh SQL](../../README.md#tinh-chỉnh-sql-sql-tuning) |
| Index / indices | Chỉ mục | Cấu trúc (thường là B-tree) giúp truy vấn nhanh hơn. | Index trên `created_at`. | [Tinh chỉnh SQL](../../README.md#tinh-chỉnh-sql-sql-tuning) |
| Schema | Lược đồ (schema) | Cấu trúc bảng/trường của cơ sở dữ liệu. | Bảng `pastes` có cột `shortlink`. | [Tinh chỉnh SQL](../../README.md#tinh-chỉnh-sql-sql-tuning) |
| Transaction | Giao dịch | Một đơn vị công việc trên CSDL tuân thủ ACID. | Chuyển tiền giữa hai tài khoản. | [RDBMS](../../README.md#hệ-quản-trị-cơ-sở-dữ-liệu-quan-hệ-relational-database-management-system---rdbms) |
| ACID | ACID (nguyên tử, nhất quán, cô lập, bền vững) | Bộ thuộc tính của giao dịch trong CSDL quan hệ. | Giao dịch hoặc thực hiện hết, hoặc không gì cả. | [RDBMS](../../README.md#hệ-quản-trị-cơ-sở-dữ-liệu-quan-hệ-relational-database-management-system---rdbms) |
| BASE | BASE | Basically available, Soft state, Eventual consistency — thuộc tính thường thấy ở NoSQL. | Ưu tiên tính sẵn sàng hơn nhất quán. | [NoSQL](../../README.md#nosql) |
| RDBMS | Hệ quản trị cơ sở dữ liệu quan hệ | Hệ thống quản lý dữ liệu tổ chức thành bảng. | MySQL, PostgreSQL. | [RDBMS](../../README.md#hệ-quản-trị-cơ-sở-dữ-liệu-quan-hệ-relational-database-management-system---rdbms) |
| NoSQL | NoSQL | Nhóm CSDL không quan hệ: key-value, document, wide column, graph. | Redis, MongoDB, Cassandra, Neo4j. | [NoSQL](../../README.md#nosql) |
| Key-value store | Kho key-value | Kho dữ liệu với trừu tượng bảng băm, đọc/ghi O(1). | Redis, Memcached. | [Kho key-value](../../README.md#kho-key-value-key-value-store) |
| Document store | Kho tài liệu | Kho key-value với giá trị là tài liệu (JSON, XML...). | MongoDB, CouchDB. | [Kho tài liệu](../../README.md#kho-tài-liệu-document-store) |
| Wide column store | Kho cột rộng | Đơn vị dữ liệu là cột, nhóm thành họ cột (column family). | Bigtable, HBase, Cassandra. | [Kho cột rộng](../../README.md#kho-cột-rộng-wide-column-store) |
| Graph database | Cơ sở dữ liệu đồ thị | Mỗi node là một bản ghi, mỗi cung là một quan hệ. | Neo4j, FlockDB. | [Cơ sở dữ liệu đồ thị](../../README.md#cơ-sở-dữ-liệu-đồ-thị-graph-database) |
| Load balancer | Bộ cân bằng tải | Phân phối request tới các tài nguyên tính toán, tránh máy không khỏe và điểm lỗi đơn. | HAProxy, Amazon ELB. | [Bộ cân bằng tải](../../README.md#bộ-cân-bằng-tải-load-balancer) |
| Load balancing | Cân bằng tải | Hoạt động phân phối tải giữa nhiều máy. | Round robin, least loaded. | [Bộ cân bằng tải](../../README.md#bộ-cân-bằng-tải-load-balancer) |
| Layer 4 / Layer 7 load balancing | Cân bằng tải tầng 4 / tầng 7 | Quyết định dựa trên tầng giao vận (IP, cổng) hoặc tầng ứng dụng (header, cookie, nội dung). | Chuyển lưu lượng video tới máy chủ video (tầng 7). | [Tầng 4](../../README.md#cân-bằng-tải-tầng-4-layer-4-load-balancing), [Tầng 7](../../README.md#cân-bằng-tải-tầng-7-layer-7-load-balancing) |
| Round robin / Weighted round robin | Xoay vòng / Xoay vòng có trọng số | Lần lượt chia request cho các máy; có trọng số thì máy mạnh nhận nhiều hơn. | DNS weighted round robin cho A/B testing. | [DNS](../../README.md#hệ-thống-tên-miền-domain-name-system---dns) |
| Single point of failure | Điểm lỗi đơn | Thành phần mà khi hỏng thì cả hệ thống ngừng hoạt động. | Một bộ cân bằng tải duy nhất. | [Bộ cân bằng tải](../../README.md#bộ-cân-bằng-tải-load-balancer) |
| SSL termination | Kết thúc SSL (SSL termination) | Giải mã request/mã hóa response tại load balancer hoặc reverse proxy. | Không cần cài chứng chỉ X.509 trên từng máy. | [Bộ cân bằng tải](../../README.md#bộ-cân-bằng-tải-load-balancer) |
| Session persistence | Duy trì phiên | Định tuyến request của cùng một client tới cùng một instance. | Dùng cookie để "dính" client vào một máy. | [Bộ cân bằng tải](../../README.md#bộ-cân-bằng-tải-load-balancer) |
| Horizontal scaling (scale out) | Mở rộng theo chiều ngang | Thêm nhiều máy phổ thông. | Thêm Web Server phía sau load balancer. | [Mở rộng theo chiều ngang](../../README.md#mở-rộng-theo-chiều-ngang-horizontal-scaling) |
| Vertical scaling (scale up) | Mở rộng theo chiều dọc | Nâng cấp một máy lên phần cứng mạnh hơn. | Chọn instance EC2 lớn hơn. | [Mở rộng theo chiều ngang](../../README.md#mở-rộng-theo-chiều-ngang-horizontal-scaling) |
| Stateless | Phi trạng thái | Máy chủ không lưu dữ liệu riêng của người dùng (như session). | Lưu session trong Redis để web server phi trạng thái. | [Mở rộng theo chiều ngang](../../README.md#mở-rộng-theo-chiều-ngang-horizontal-scaling) |
| Autoscaling | Tự động mở rộng (autoscaling) | Tự động thêm/bớt instance theo tải. | AWS Autoscaling dựa trên chỉ số CloudWatch. | [Lời giải AWS](../../solutions/system_design/scaling_aws/README.md) |
| Reverse proxy | Reverse proxy (proxy ngược) | Máy chủ web tập trung hóa dịch vụ nội bộ, cung cấp giao diện thống nhất ra ngoài. | NGINX đứng trước các máy chủ ứng dụng. | [Reverse proxy](../../README.md#reverse-proxy-máy-chủ-web) |
| Application layer | Tầng ứng dụng | Tầng xử lý nghiệp vụ, tách riêng khỏi tầng web. | Thêm API mới chỉ cần thêm Application Server. | [Tầng ứng dụng](../../README.md#tầng-ứng-dụng-application-layer) |
| Microservices | Microservices | Bộ dịch vụ nhỏ, mô-đun, triển khai độc lập. | Pinterest: hồ sơ, follower, feed, tìm kiếm. | [Microservices](../../README.md#microservices) |
| Service discovery | Khám phá dịch vụ | Cơ chế giúp các dịch vụ tìm thấy nhau qua tên, địa chỉ, cổng đã đăng ký. | Consul, Etcd, Zookeeper. | [Khám phá dịch vụ](../../README.md#khám-phá-dịch-vụ-service-discovery) |
| Health check | Kiểm tra sức khỏe | Kiểm tra định kỳ xem dịch vụ còn hoạt động đúng. | Endpoint HTTP `/health`. | [Khám phá dịch vụ](../../README.md#khám-phá-dịch-vụ-service-discovery) |
| DNS | Hệ thống tên miền | Chuyển tên miền thành địa chỉ IP. | www.example.com -> IP. | [DNS](../../README.md#hệ-thống-tên-miền-domain-name-system---dns) |
| TTL (time to live) | Thời gian sống | Khoảng thời gian dữ liệu (bản ghi DNS, mục cache) còn hiệu lực. | Cache hết hạn sau TTL 60 giây. | [DNS](../../README.md#hệ-thống-tên-miền-domain-name-system---dns) |
| CDN | Mạng phân phối nội dung | Mạng máy chủ proxy toàn cầu phục vụ nội dung từ vị trí gần người dùng. | CloudFront. | [CDN](../../README.md#mạng-phân-phối-nội-dung-content-delivery-network---cdn) |
| Push CDN / Pull CDN | Push CDN / Pull CDN | Push: bạn chủ động đẩy nội dung lên CDN; Pull: CDN tự kéo nội dung khi có request đầu tiên. | Website ít lưu lượng dùng push CDN. | [Push CDN](../../README.md#push-cdn), [Pull CDN](../../README.md#pull-cdn) |
| Cache / Caching | Bộ nhớ đệm / Lưu đệm (cache) | Lưu kết quả để trả về nhanh mà không cần tính lại. | Memcached, Redis. | [Bộ nhớ đệm](../../README.md#bộ-nhớ-đệm-cache) |
| Cache hit / cache miss | Cache hit / cache miss | Tìm thấy / không tìm thấy dữ liệu trong cache. | Cache miss phải đọc từ CSDL. | [Cache-aside](../../README.md#cache-aside) |
| Cache invalidation | Vô hiệu hóa cache | Loại bỏ/làm mới mục cache khi dữ liệu gốc thay đổi. | Xóa key khi bản ghi được cập nhật. | [Nhược điểm: cache](../../README.md#nhược-điểm-cache) |
| Client caching | Cache phía client | Cache ở hệ điều hành hoặc trình duyệt. | Trình duyệt cache file CSS. | [Cache phía client](../../README.md#cache-phía-client-client-caching) |
| CDN caching | Cache trên CDN | CDN đóng vai trò một tầng cache. | Ảnh tĩnh được phục vụ từ CDN. | [Cache trên CDN](../../README.md#cache-trên-cdn-cdn-caching) |
| Web server caching | Cache trên máy chủ web | Reverse proxy/Varnish trả lời trực tiếp mà không gọi máy chủ ứng dụng. | Varnish cache trang HTML. | [Cache trên máy chủ web](../../README.md#cache-trên-máy-chủ-web-web-server-caching) |
| Database caching | Cache cơ sở dữ liệu | Cache có sẵn trong cấu hình CSDL. | Tinh chỉnh buffer pool của MySQL. | [Cache cơ sở dữ liệu](../../README.md#cache-cơ-sở-dữ-liệu-database-caching) |
| Application caching | Cache ứng dụng | Cache trong bộ nhớ (in-memory) giữa ứng dụng và kho dữ liệu. | Redis lưu session người dùng. | [Cache ứng dụng](../../README.md#cache-ứng-dụng-application-caching) |
| Cache-aside (lazy loading) | Cache-aside (nạp lười) | Ứng dụng tự đọc cache, khi miss thì đọc CSDL rồi ghi vào cache. | Hàm `get_user` trong README. | [Cache-aside](../../README.md#cache-aside) |
| Write-through | Write-through (ghi xuyên) | Ứng dụng ghi vào cache, cache ghi đồng bộ xuống CSDL. | Hàm `set_user` trong README. | [Write-through](../../README.md#write-through) |
| Write-behind (write-back) | Write-behind / write-back (ghi sau) | Ghi vào cache, rồi ghi bất đồng bộ xuống kho dữ liệu. | Có thể mất dữ liệu nếu cache hỏng trước khi ghi xuống. | [Write-behind](../../README.md#write-behind-write-back) |
| Refresh-ahead | Refresh-ahead (làm mới trước) | Tự động làm mới mục cache vừa được truy cập trước khi hết hạn. | Giảm độ trễ nếu dự đoán đúng. | [Refresh-ahead](../../README.md#refresh-ahead) |
| LRU (least recently used) | Ít được dùng gần đây nhất | Chính sách loại bỏ mục cache lâu nhất chưa được dùng. | Lời giải LRU cache, query cache. | [Cache ứng dụng](../../README.md#cache-ứng-dụng-application-caching) |
| Asynchronism | Xử lý bất đồng bộ | Thực hiện công việc tốn thời gian ngoài luồng request chính. | Tạo thumbnail bằng worker. | [Xử lý bất đồng bộ](../../README.md#xử-lý-bất-đồng-bộ-asynchronism) |
| Message queue | Hàng đợi thông điệp | Nhận, lưu giữ và chuyển phát thông điệp. | RabbitMQ, Amazon SQS. | [Hàng đợi thông điệp](../../README.md#hàng-đợi-thông-điệp-message-queues) |
| Message broker | Message broker (bộ trung gian thông điệp) | Thành phần trung gian định tuyến thông điệp giữa bên gửi và bên nhận. | Redis dùng làm broker đơn giản. | [Hàng đợi thông điệp](../../README.md#hàng-đợi-thông-điệp-message-queues) |
| Task queue | Hàng đợi tác vụ | Nhận tác vụ và dữ liệu, thực thi rồi trả kết quả; hỗ trợ lập lịch. | Celery. | [Hàng đợi tác vụ](../../README.md#hàng-đợi-tác-vụ-task-queues) |
| Back pressure | Áp lực ngược | Giới hạn kích thước hàng đợi để giữ thông lượng; khi đầy trả HTTP 503. | Client thử lại với exponential backoff. | [Áp lực ngược](../../README.md#áp-lực-ngược-back-pressure) |
| Exponential backoff | Lùi theo cấp số nhân | Thời gian chờ giữa các lần thử lại tăng theo cấp số nhân. | Thử lại sau 1s, 2s, 4s, 8s. | [Áp lực ngược](../../README.md#áp-lực-ngược-back-pressure) |
| Fault tolerance | Khả năng chịu lỗi | Khả năng tiếp tục hoạt động khi một phần hệ thống gặp sự cố. | Nhiều máy chủ trên nhiều vùng sẵn sàng. | [Các mô hình đảm bảo tính sẵn sàng](../../README.md#các-mô-hình-đảm-bảo-tính-sẵn-sàng-availability-patterns) |
| Redundancy | Dự phòng (redundancy) | Có thành phần thừa để thay thế khi thành phần chính hỏng. | MySQL master-slave failover. | [Lời giải AWS](../../solutions/system_design/scaling_aws/README.md) |
| Bottleneck | Điểm nghẽn | Thành phần giới hạn hiệu năng của toàn hệ thống. | Fanout Service với người dùng có hàng triệu follower. | [Cách tiếp cận câu hỏi phỏng vấn](../../README.md#cách-tiếp-cận-một-câu-hỏi-phỏng-vấn-thiết-kế-hệ-thống) |
| Benchmark / Load test | Đo hiệu năng / Kiểm thử tải | Mô phỏng tải cao để đo hệ thống. | Dùng công cụ `ab`. | [Tinh chỉnh SQL](../../README.md#tinh-chỉnh-sql-sql-tuning) |
| Profile | Phân tích hiệu năng (profile) | Thu thập dữ liệu chi tiết để tìm điểm nghẽn. | Bật slow query log. | [Tinh chỉnh SQL](../../README.md#tinh-chỉnh-sql-sql-tuning) |
| Back-of-the-envelope calculation | Tính toán ước lượng nhanh | Ước lượng nhanh bằng tay các con số dung lượng, lưu lượng. | 2,5 triệu giây mỗi tháng. | [Tính toán ước lượng nhanh](../../README.md#tính-toán-ước-lượng-nhanh-back-of-the-envelope) |
| Fan out | Fan out (phân phối tỏa ra) | Đẩy một mục (ví dụ một tweet) tới nhiều nơi nhận. | Tweet được ghi vào home timeline của mọi follower. | [Lời giải Twitter](../../solutions/system_design/twitter/README.md) |
| Object store | Kho lưu trữ đối tượng (Object Store) | Dịch vụ lưu file/đối tượng có khả năng mở rộng cao. | Amazon S3. | [Lời giải Pastebin](../../solutions/system_design/pastebin/README.md) |
| Data warehouse | Kho dữ liệu (data warehouse) | Hệ thống lưu trữ phục vụ phân tích dữ liệu lớn. | Amazon Redshift, Google BigQuery. | [Lời giải Mint](../../solutions/system_design/mint/README.md) |
| Reverse index | Chỉ mục ngược | Ánh xạ từ khóa tới các tài liệu chứa từ khóa đó. | Reverse Index Service của web crawler. | [Lời giải Web Crawler](../../solutions/system_design/web_crawler/README.md) |
| TCP | Giao thức điều khiển truyền vận | Giao thức hướng kết nối, đảm bảo thứ tự và toàn vẹn gói tin. | Web server, SSH, FTP. | [TCP](../../README.md#giao-thức-điều-khiển-truyền-vận-transmission-control-protocol---tcp) |
| UDP | Giao thức gói dữ liệu người dùng | Giao thức không kết nối, hiệu quả hơn nhưng không đảm bảo thứ tự/đến đích. | VoIP, game thời gian thực, DHCP. | [UDP](../../README.md#giao-thức-gói-dữ-liệu-người-dùng-user-datagram-protocol---udp) |
| HTTP | Giao thức truyền tải siêu văn bản | Giao thức request/response ở tầng ứng dụng. | GET, POST, PUT, PATCH, DELETE. | [HTTP](../../README.md#giao-thức-truyền-tải-siêu-văn-bản-hypertext-transfer-protocol---http) |
| Idempotent | Idempotent (lũy đẳng) | Gọi nhiều lần cho cùng một kết quả. | GET, PUT, DELETE. | [HTTP](../../README.md#giao-thức-truyền-tải-siêu-văn-bản-hypertext-transfer-protocol---http) |
| RPC | Gọi thủ tục từ xa | Client thực thi thủ tục trên không gian địa chỉ khác như gọi hàm cục bộ. | Protobuf, Thrift, Avro. | [RPC](../../README.md#gọi-thủ-tục-từ-xa-remote-procedure-call---rpc) |
| REST | Chuyển giao trạng thái đại diện | Phong cách kiến trúc client/server, phi trạng thái, thao tác trên tài nguyên qua URI và động từ HTTP. | `GET /persons/1234`. | [REST](../../README.md#chuyển-giao-trạng-thái-đại-diện-representational-state-transfer---rest) |
| Marshal / Unmarshal | Đóng gói / giải nén (marshal/unmarshal) | Chuyển dữ liệu thành/từ định dạng truyền qua mạng. | Client stub marshal id thủ tục và đối số. | [RPC](../../README.md#gọi-thủ-tục-từ-xa-remote-procedure-call---rpc) |
| Connection pooling | Nhóm kết nối (connection pooling) | Tái sử dụng một tập kết nối mở thay vì mở mới liên tục. | Pool kết nối tới memcached. | [TCP](../../README.md#giao-thức-điều-khiển-truyền-vận-transmission-control-protocol---tcp) |
| Security | Bảo mật | Bảo vệ hệ thống và dữ liệu. | Mã hóa khi truyền và khi lưu trữ. | [Bảo mật](../../README.md#bảo-mật-security) |
| Least privilege | Đặc quyền tối thiểu | Chỉ cấp quyền tối thiểu cần thiết. | Mỗi thành phần chỉ mở cổng cho IP trong whitelist. | [Bảo mật](../../README.md#bảo-mật-security) |
| SQL injection / XSS | SQL injection / XSS | Các lỗ hổng do không làm sạch đầu vào. | Dùng truy vấn tham số hóa. | [Bảo mật](../../README.md#bảo-mật-security) |
| Encryption in transit / at rest | Mã hóa khi truyền / khi lưu trữ | Mã hóa dữ liệu trên đường truyền và trên đĩa. | HTTPS; mã hóa S3 phía máy chủ. | [Bảo mật](../../README.md#bảo-mật-security) |
| Use case | Trường hợp sử dụng | Một kịch bản sử dụng hệ thống cần hỗ trợ. | Người dùng đăng một tweet. | [Bước 1](../../README.md#bước-1-phác-thảo-các-trường-hợp-sử-dụng-ràng-buộc-và-giả-định) |
| Constraint | Ràng buộc | Giới hạn/yêu cầu phi chức năng (tải, dung lượng, độ trễ). | 10 triệu người dùng, 100:1 đọc/ghi. | [Bước 1](../../README.md#bước-1-phác-thảo-các-trường-hợp-sử-dụng-ràng-buộc-và-giả-định) |
| High level design | Thiết kế tổng quan | Phác thảo các thành phần chính và kết nối. | Sơ đồ Bước 2 trong mỗi lời giải. | [Bước 2](../../README.md#bước-2-tạo-thiết-kế-tổng-quan) |
| Scatter gather | Scatter gather (phân tán - thu thập) | Gửi truy vấn tới nhiều máy song song rồi gom kết quả. | Search Cluster của Twitter. | [Đang phát triển](../../README.md#đang-phát-triển-under-development) |
