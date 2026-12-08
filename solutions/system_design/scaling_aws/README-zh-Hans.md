# Thiết kế một hệ thống mở rộng đến hàng triệu người dùng trên AWS

> **Ghi chú về file này:** `README-zh-Hans.md` vốn là bản dịch tiếng Trung giản thể của lời giải này. Trong fork này, file đã được Việt hóa và có nội dung giống [README.md](README.md), dựa trên phiên bản tiếng Anh mới nhất. Bản tiếng Trung gốc: [README-zh-Hans.md trên repository gốc](https://github.com/donnemartin/system-design-primer/blob/master/system_design/scaling_aws/README-zh-Hans.md).

*Lưu ý: Tài liệu này liên kết trực tiếp tới các phần liên quan trong [các chủ đề thiết kế hệ thống](../../../README.md#mục-lục-các-chủ-đề-thiết-kế-hệ-thống) để tránh trùng lặp. Hãy tham khảo nội dung được liên kết để biết các điểm thảo luận chung, các sự đánh đổi và các phương án thay thế.*

## Bước 1: Phác thảo các trường hợp sử dụng và ràng buộc

> Thu thập yêu cầu và xác định phạm vi bài toán.
> Đặt câu hỏi để làm rõ các trường hợp sử dụng và ràng buộc.
> Thảo luận về các giả định.

Vì không có người phỏng vấn để trả lời các câu hỏi làm rõ, chúng ta sẽ tự định nghĩa một số trường hợp sử dụng và ràng buộc.

### Các trường hợp sử dụng (Use cases)

Giải bài toán này đòi hỏi một cách tiếp cận lặp lại gồm: 1) **Đo hiệu năng/Kiểm thử tải (Benchmark/Load Test)**, 2) **Phân tích hiệu năng (Profile)** để tìm điểm nghẽn, 3) xử lý các điểm nghẽn đồng thời đánh giá các phương án thay thế và sự đánh đổi, và 4) lặp lại. Đây là một mô hình tốt để phát triển các thiết kế cơ bản thành các thiết kế có khả năng mở rộng.

Trừ khi bạn có nền tảng về AWS hoặc đang ứng tuyển vào vị trí đòi hỏi kiến thức AWS, các chi tiết đặc thù của AWS không phải là yêu cầu bắt buộc. Tuy nhiên, **phần lớn các nguyên lý được thảo luận trong bài tập này có thể áp dụng rộng rãi hơn bên ngoài hệ sinh thái AWS.**

#### Chúng ta sẽ giới hạn bài toán, chỉ xử lý các trường hợp sử dụng sau

* **Người dùng** thực hiện một request đọc hoặc ghi
    * **Dịch vụ** xử lý, lưu dữ liệu người dùng, rồi trả về kết quả
* **Dịch vụ** cần phát triển từ việc phục vụ một lượng nhỏ người dùng lên hàng triệu người dùng
    * Thảo luận các mô hình mở rộng chung khi chúng ta phát triển kiến trúc để xử lý một số lượng lớn người dùng và request
* **Dịch vụ** có tính sẵn sàng cao

### Ràng buộc và giả định

#### Nêu các giả định

* Lưu lượng không phân bố đồng đều
* Cần dữ liệu quan hệ
* Mở rộng từ 1 người dùng lên hàng chục triệu người dùng
    * Ký hiệu sự gia tăng người dùng như sau:
        * Users+
        * Users++
        * Users+++
        * ...
    * 10 triệu người dùng
    * 1 tỷ lượt ghi mỗi tháng
    * 100 tỷ lượt đọc mỗi tháng
    * Tỷ lệ đọc/ghi là 100:1
    * 1 KB nội dung mỗi lượt ghi

#### Tính toán mức sử dụng

**Hãy hỏi rõ người phỏng vấn xem bạn có nên thực hiện các phép tính ước lượng nhanh (back-of-the-envelope) về mức sử dụng hay không.**

* 1 TB nội dung mới mỗi tháng
    * 1 KB mỗi lượt ghi * 1 tỷ lượt ghi mỗi tháng
    * 36 TB nội dung mới trong 3 năm
    * Giả định phần lớn lượt ghi là nội dung mới thay vì cập nhật nội dung đã có
* Trung bình 400 lượt ghi mỗi giây
* Trung bình 40.000 lượt đọc mỗi giây

Bảng quy đổi tiện dụng:

* 2,5 triệu giây mỗi tháng
* 1 request mỗi giây = 2,5 triệu request mỗi tháng
* 40 request mỗi giây = 100 triệu request mỗi tháng
* 400 request mỗi giây = 1 tỷ request mỗi tháng

## Bước 2: Tạo thiết kế tổng quan

> Phác thảo một thiết kế tổng quan với tất cả các thành phần quan trọng.

![Imgur](http://i.imgur.com/B8LDKD7.png)

## Bước 3: Thiết kế các thành phần cốt lõi

> Đi sâu vào chi tiết của từng thành phần cốt lõi.

### Trường hợp sử dụng: Người dùng thực hiện một request đọc hoặc ghi

#### Mục tiêu

* Với chỉ 1-2 người dùng, bạn chỉ cần một thiết lập cơ bản
    * Một máy (box) duy nhất cho đơn giản
    * Mở rộng theo chiều dọc khi cần
    * Giám sát để xác định các điểm nghẽn

#### Bắt đầu với một máy duy nhất

* **Web server** trên EC2
    * Lưu trữ dữ liệu người dùng
    * [**MySQL Database**](../../../README.md#hệ-quản-trị-cơ-sở-dữ-liệu-quan-hệ-relational-database-management-system---rdbms)

Dùng **Mở rộng theo chiều dọc (Vertical Scaling)**:

* Đơn giản là chọn một máy lớn hơn
* Theo dõi các chỉ số (metric) để xác định cách nâng cấp (scale up)
    * Dùng giám sát cơ bản để xác định điểm nghẽn: CPU, bộ nhớ, IO, mạng, v.v.
    * CloudWatch, top, nagios, statsd, graphite, v.v.
* Mở rộng theo chiều dọc có thể trở nên rất tốn kém
* Không có dự phòng (redundancy)/failover

*Sự đánh đổi, phương án thay thế và chi tiết bổ sung:*

* Phương án thay thế cho **Mở rộng theo chiều dọc** là [**Mở rộng theo chiều ngang (Horizontal scaling)**](../../../README.md#mở-rộng-theo-chiều-ngang-horizontal-scaling)

#### Bắt đầu với SQL, cân nhắc NoSQL

Các ràng buộc giả định rằng có nhu cầu về dữ liệu quan hệ. Chúng ta có thể bắt đầu bằng việc dùng một **MySQL Database** trên một máy duy nhất.

*Sự đánh đổi, phương án thay thế và chi tiết bổ sung:*

* Xem phần [Hệ quản trị cơ sở dữ liệu quan hệ (RDBMS)](../../../README.md#hệ-quản-trị-cơ-sở-dữ-liệu-quan-hệ-relational-database-management-system---rdbms)
* Thảo luận lý do dùng [SQL hay NoSQL](../../../README.md#sql-hay-nosql)

#### Gán một IP tĩnh công khai

* Elastic IP cung cấp một endpoint công khai có IP không thay đổi khi khởi động lại
* Hỗ trợ failover, chỉ cần trỏ domain tới một IP mới

#### Dùng DNS

Thêm một **DNS** như Route 53 để ánh xạ domain tới IP công khai của instance.

*Sự đánh đổi, phương án thay thế và chi tiết bổ sung:*

* Xem phần [Hệ thống tên miền (DNS)](../../../README.md#hệ-thống-tên-miền-domain-name-system---dns)

#### Bảo mật máy chủ web

* Chỉ mở những cổng cần thiết
    * Cho phép máy chủ web phản hồi các request đến từ:
        * Cổng 80 cho HTTP
        * Cổng 443 cho HTTPS
        * Cổng 22 cho SSH, chỉ với các IP trong danh sách trắng (whitelist)
    * Ngăn máy chủ web khởi tạo các kết nối ra ngoài (outbound)

*Sự đánh đổi, phương án thay thế và chi tiết bổ sung:*

* Xem phần [Bảo mật](../../../README.md#bảo-mật-security)

## Bước 4: Mở rộng thiết kế

> Xác định và xử lý các điểm nghẽn dựa trên các ràng buộc.

### Users+

![Imgur](http://i.imgur.com/rrfjMXB.png)

#### Giả định

Số lượng người dùng bắt đầu tăng và tải trên máy duy nhất của chúng ta ngày càng lớn. Kết quả **Benchmark/Load Test** và **Profile** cho thấy **MySQL Database** ngày càng chiếm nhiều bộ nhớ và tài nguyên CPU, trong khi nội dung của người dùng đang lấp đầy dung lượng đĩa.

Cho đến nay, chúng ta đã có thể giải quyết các vấn đề này bằng **Mở rộng theo chiều dọc**. Đáng tiếc là cách này đã trở nên khá tốn kém và không cho phép mở rộng **MySQL Database** và **Web Server** một cách độc lập.

#### Mục tiêu

* Giảm tải cho máy duy nhất và cho phép mở rộng độc lập
    * Lưu nội dung tĩnh riêng trong một **Object Store**
    * Chuyển **MySQL Database** sang một máy riêng
* Nhược điểm
    * Những thay đổi này làm tăng độ phức tạp và đòi hỏi phải thay đổi **Web Server** để trỏ tới **Object Store** và **MySQL Database**
    * Phải áp dụng thêm các biện pháp bảo mật để bảo vệ các thành phần mới
    * Chi phí AWS cũng có thể tăng, nhưng cần cân nhắc so với chi phí tự quản lý các hệ thống tương tự

#### Lưu nội dung tĩnh riêng

* Cân nhắc dùng một **Object Store** được quản lý sẵn như S3 để lưu nội dung tĩnh
    * Khả năng mở rộng và độ tin cậy cao
    * Mã hóa phía máy chủ (server side encryption)
* Chuyển nội dung tĩnh sang S3
    * File của người dùng
    * JS
    * CSS
    * Ảnh
    * Video

#### Chuyển MySQL database sang một máy riêng

* Cân nhắc dùng một dịch vụ như RDS để quản lý **MySQL Database**
    * Dễ quản trị, dễ mở rộng
    * Nhiều vùng sẵn sàng (availability zone)
    * Mã hóa dữ liệu khi lưu trữ (encryption at rest)

#### Bảo mật hệ thống

* Mã hóa dữ liệu khi truyền và khi lưu trữ
* Dùng một Virtual Private Cloud (VPC - đám mây riêng ảo)
    * Tạo một subnet công khai (public subnet) cho **Web Server** duy nhất để nó có thể gửi và nhận lưu lượng từ internet
    * Tạo một subnet riêng (private subnet) cho mọi thứ còn lại, ngăn chặn truy cập từ bên ngoài
    * Với mỗi thành phần, chỉ mở cổng cho các IP trong danh sách trắng
* Các mô hình tương tự nên được áp dụng cho các thành phần mới trong phần còn lại của bài tập

*Sự đánh đổi, phương án thay thế và chi tiết bổ sung:*

* Xem phần [Bảo mật](../../../README.md#bảo-mật-security)

### Users++

![Imgur](http://i.imgur.com/raoFTXM.png)

#### Giả định

Kết quả **Benchmark/Load Test** và **Profile** cho thấy **Web Server** duy nhất của chúng ta bị nghẽn vào giờ cao điểm, dẫn đến phản hồi chậm và trong một số trường hợp là ngừng hoạt động (downtime). Khi dịch vụ trưởng thành hơn, chúng ta cũng muốn hướng tới tính sẵn sàng và khả năng dự phòng cao hơn.

#### Mục tiêu

* Các mục tiêu sau nhằm giải quyết các vấn đề mở rộng của **Web Server**
    * Dựa trên kết quả **Benchmark/Load Test** và **Profile**, có thể bạn chỉ cần triển khai một hoặc hai trong số các kỹ thuật này
* Dùng [**Mở rộng theo chiều ngang (Horizontal Scaling)**](../../../README.md#mở-rộng-theo-chiều-ngang-horizontal-scaling) để xử lý tải ngày càng tăng và loại bỏ các điểm lỗi đơn
    * Thêm một [**Load Balancer**](../../../README.md#bộ-cân-bằng-tải-load-balancer) như ELB của Amazon hoặc HAProxy
        * ELB có tính sẵn sàng cao
        * Nếu bạn tự cấu hình **Load Balancer**, việc thiết lập nhiều máy chủ ở chế độ [chủ động - chủ động (active-active)](../../../README.md#chủ-động---chủ-động-active-active) hoặc [chủ động - bị động (active-passive)](../../../README.md#chủ-động---bị-động-active-passive) trên nhiều vùng sẵn sàng sẽ cải thiện tính sẵn sàng
        * Kết thúc SSL (terminate SSL) tại **Load Balancer** để giảm tải tính toán cho các máy chủ backend và đơn giản hóa việc quản trị chứng chỉ
    * Dùng nhiều **Web Server** phân bố trên nhiều vùng sẵn sàng
    * Dùng nhiều instance **MySQL** ở chế độ [**Master-Slave Failover**](../../../README.md#nhân-bản-master-slave-master-slave-replication) trên nhiều vùng sẵn sàng để cải thiện khả năng dự phòng
* Tách **Web Server** khỏi các [**Application Server**](../../../README.md#tầng-ứng-dụng-application-layer)
    * Mở rộng và cấu hình hai tầng một cách độc lập
    * **Web Server** có thể chạy như một [**Reverse Proxy**](../../../README.md#reverse-proxy-máy-chủ-web)
    * Ví dụ, bạn có thể thêm các **Application Server** xử lý **Read API** trong khi các máy khác xử lý **Write API**
* Chuyển nội dung tĩnh (và một phần nội dung động) sang một [**Mạng phân phối nội dung (CDN)**](../../../README.md#mạng-phân-phối-nội-dung-content-delivery-network---cdn) như CloudFront để giảm tải và độ trễ

*Sự đánh đổi, phương án thay thế và chi tiết bổ sung:*

* Xem nội dung được liên kết ở trên để biết chi tiết

### Users+++

![Imgur](http://i.imgur.com/OZCxJr0.png)

**Lưu ý:** Các **Internal Load Balancer** (bộ cân bằng tải nội bộ) không được thể hiện để sơ đồ đỡ rối

#### Giả định

Kết quả **Benchmark/Load Test** và **Profile** cho thấy hệ thống của chúng ta thiên về đọc (tỷ lệ 100:1 so với ghi) và cơ sở dữ liệu đang có hiệu năng kém do lượng request đọc lớn.

#### Mục tiêu

* Các mục tiêu sau nhằm giải quyết các vấn đề mở rộng của **MySQL Database**
    * Dựa trên kết quả **Benchmark/Load Test** và **Profile**, có thể bạn chỉ cần triển khai một hoặc hai trong số các kỹ thuật này
* Chuyển các dữ liệu sau sang một [**Memory Cache**](../../../README.md#bộ-nhớ-đệm-cache) như Elasticache để giảm tải và độ trễ:
    * Nội dung được truy cập thường xuyên từ **MySQL**
        * Trước tiên, hãy thử cấu hình cache của **MySQL Database** xem có đủ để giải tỏa điểm nghẽn không trước khi triển khai **Memory Cache**
    * Dữ liệu session từ các **Web Server**
        * Các **Web Server** trở thành phi trạng thái (stateless), cho phép **Tự động mở rộng (Autoscaling)**
    * Đọc tuần tự 1 MB từ bộ nhớ mất khoảng 250 micro giây, trong khi đọc từ SSD mất gấp 4 lần và từ đĩa mất gấp 80 lần.<sup><a href=../../../README.md#các-con-số-về-độ-trễ-mà-mọi-lập-trình-viên-nên-biết>1</a></sup>
* Thêm các [**MySQL Read Replica**](../../../README.md#nhân-bản-master-slave-master-slave-replication) để giảm tải cho write master
* Thêm nhiều **Web Server** và **Application Server** hơn để cải thiện khả năng phản hồi

*Sự đánh đổi, phương án thay thế và chi tiết bổ sung:*

* Xem nội dung được liên kết ở trên để biết chi tiết

#### Thêm MySQL read replica

* Bên cạnh việc thêm và mở rộng **Memory Cache**, các **MySQL Read Replica** cũng có thể giúp giảm tải cho **MySQL Write Master**
* Thêm logic vào **Web Server** để tách riêng thao tác ghi và đọc
* Thêm các **Load Balancer** phía trước các **MySQL Read Replica** (không thể hiện trong hình để đỡ rối)
* Hầu hết các dịch vụ đều thiên về đọc hơn là thiên về ghi

*Sự đánh đổi, phương án thay thế và chi tiết bổ sung:*

* Xem phần [Hệ quản trị cơ sở dữ liệu quan hệ (RDBMS)](../../../README.md#hệ-quản-trị-cơ-sở-dữ-liệu-quan-hệ-relational-database-management-system---rdbms)

### Users++++

![Imgur](http://i.imgur.com/3X8nmdL.png)

#### Giả định

Kết quả **Benchmark/Load Test** và **Profile** cho thấy lưu lượng của chúng ta tăng đột biến trong giờ làm việc thông thường ở Mỹ và giảm đáng kể khi người dùng rời văn phòng. Chúng ta nghĩ có thể cắt giảm chi phí bằng cách tự động bật và tắt máy chủ dựa trên tải thực tế. Chúng ta là một đội nhỏ nên muốn tự động hóa DevOps càng nhiều càng tốt cho **Autoscaling** và cho vận hành nói chung.

#### Mục tiêu

* Thêm **Autoscaling** để cấp phát năng lực theo nhu cầu
    * Theo kịp các đợt tăng đột biến lưu lượng
    * Giảm chi phí bằng cách tắt các instance không sử dụng
* Tự động hóa DevOps
    * Chef, Puppet, Ansible, v.v.
* Tiếp tục giám sát các chỉ số để xử lý điểm nghẽn
    * **Mức host** - Xem xét một instance EC2 đơn lẻ
    * **Mức tổng hợp** - Xem xét số liệu thống kê của load balancer
    * **Phân tích log** - CloudWatch, CloudTrail, Loggly, Splunk, Sumo
    * **Hiệu năng website từ bên ngoài** - Pingdom hoặc New Relic
    * **Xử lý thông báo và sự cố (incident)** - PagerDuty
    * **Báo cáo lỗi** - Sentry

#### Thêm autoscaling

* Cân nhắc một dịch vụ được quản lý sẵn như AWS **Autoscaling**
    * Tạo một nhóm cho mỗi loại **Web Server** và một nhóm cho mỗi loại **Application Server**, đặt mỗi nhóm trên nhiều vùng sẵn sàng
    * Đặt số lượng instance tối thiểu và tối đa
    * Kích hoạt việc mở rộng lên và thu hẹp xuống thông qua CloudWatch
        * Chỉ số đơn giản theo thời điểm trong ngày cho các tải có thể dự đoán, hoặc
        * Các chỉ số trong một khoảng thời gian:
            * Tải CPU
            * Độ trễ
            * Lưu lượng mạng
            * Chỉ số tùy chỉnh
    * Nhược điểm
        * Autoscaling có thể làm tăng độ phức tạp
        * Có thể mất một khoảng thời gian trước khi hệ thống mở rộng lên phù hợp để đáp ứng nhu cầu tăng, hoặc thu hẹp xuống khi nhu cầu giảm

### Users+++++

![Imgur](http://i.imgur.com/jj3A5N8.png)

**Lưu ý:** Các nhóm **Autoscaling** không được thể hiện để sơ đồ đỡ rối

#### Giả định

Khi dịch vụ tiếp tục phát triển hướng tới các con số được nêu trong phần ràng buộc, chúng ta lặp đi lặp lại việc chạy **Benchmark/Load Test** và **Profile** để phát hiện và xử lý các điểm nghẽn mới.

#### Mục tiêu

Chúng ta sẽ tiếp tục giải quyết các vấn đề mở rộng phát sinh từ các ràng buộc của bài toán:

* Nếu **MySQL Database** bắt đầu trở nên quá lớn, chúng ta có thể cân nhắc chỉ lưu dữ liệu của một khoảng thời gian giới hạn trong cơ sở dữ liệu, phần còn lại lưu trong một kho dữ liệu (data warehouse) như Redshift
    * Một kho dữ liệu như Redshift có thể dễ dàng đáp ứng ràng buộc 1 TB nội dung mới mỗi tháng
* Với trung bình 40.000 request đọc mỗi giây, lưu lượng đọc cho nội dung phổ biến có thể được xử lý bằng cách mở rộng **Memory Cache**, điều này cũng hữu ích để xử lý lưu lượng phân bố không đồng đều và các đợt tăng đột biến
    * Các **SQL Read Replica** có thể gặp khó khăn khi xử lý các trường hợp cache miss, có lẽ chúng ta sẽ cần áp dụng thêm các mô hình mở rộng SQL
* Trung bình 400 lượt ghi mỗi giây (với các đỉnh có lẽ cao hơn đáng kể) có thể là quá sức đối với một **SQL Write Master-Slave** duy nhất, điều này cũng cho thấy nhu cầu về các kỹ thuật mở rộng bổ sung

Các mô hình mở rộng SQL gồm:

* [Liên kết (Federation)](../../../README.md#liên-kết-federation)
* [Phân mảnh (Sharding)](../../../README.md#phân-mảnh-sharding)
* [Phi chuẩn hóa (Denormalization)](../../../README.md#phi-chuẩn-hóa-denormalization)
* [Tinh chỉnh SQL (SQL Tuning)](../../../README.md#tinh-chỉnh-sql-sql-tuning)

Để xử lý thêm lượng request đọc và ghi lớn, chúng ta cũng nên cân nhắc chuyển dữ liệu phù hợp sang một [**NoSQL Database**](../../../README.md#nosql) như DynamoDB.

Chúng ta có thể tách tiếp các [**Application Server**](../../../README.md#tầng-ứng-dụng-application-layer) để cho phép mở rộng độc lập. Các tiến trình xử lý theo lô (batch) hoặc các phép tính không cần thực hiện theo thời gian thực có thể được thực hiện [**bất đồng bộ**](../../../README.md#xử-lý-bất-đồng-bộ-asynchronism) với **Queue** và **Worker**:

* Ví dụ, trong một dịch vụ ảnh, việc tải ảnh lên và tạo ảnh thu nhỏ (thumbnail) có thể được tách riêng:
    * **Client** tải ảnh lên
    * **Application Server** đặt một công việc vào một **Queue** như SQS
    * **Worker Service** trên EC2 hoặc Lambda lấy công việc ra khỏi **Queue**, sau đó:
        * Tạo ảnh thu nhỏ
        * Cập nhật **Database**
        * Lưu ảnh thu nhỏ vào **Object Store**

*Sự đánh đổi, phương án thay thế và chi tiết bổ sung:*

* Xem nội dung được liên kết ở trên để biết chi tiết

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
