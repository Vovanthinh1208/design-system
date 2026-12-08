# Thiết kế Mint.com

> **Ghi chú về file này:** `README-zh-Hans.md` vốn là bản dịch tiếng Trung giản thể của lời giải này. Trong fork này, file đã được Việt hóa và có nội dung giống [README.md](README.md), dựa trên phiên bản tiếng Anh mới nhất. Bản tiếng Trung gốc: [README-zh-Hans.md trên repository gốc](https://github.com/donnemartin/system-design-primer/blob/master/system_design/mint/README-zh-Hans.md).

*Lưu ý: Tài liệu này liên kết trực tiếp tới các phần liên quan trong [các chủ đề thiết kế hệ thống](../../../README.md#mục-lục-các-chủ-đề-thiết-kế-hệ-thống) để tránh trùng lặp. Hãy tham khảo nội dung được liên kết để biết các điểm thảo luận chung, các sự đánh đổi và các phương án thay thế.*

## Bước 1: Phác thảo các trường hợp sử dụng và ràng buộc

> Thu thập yêu cầu và xác định phạm vi bài toán.
> Đặt câu hỏi để làm rõ các trường hợp sử dụng và ràng buộc.
> Thảo luận về các giả định.

Vì không có người phỏng vấn để trả lời các câu hỏi làm rõ, chúng ta sẽ tự định nghĩa một số trường hợp sử dụng và ràng buộc.

### Các trường hợp sử dụng (Use cases)

#### Chúng ta sẽ giới hạn bài toán, chỉ xử lý các trường hợp sử dụng sau

* **Người dùng** kết nối tới một tài khoản tài chính
* **Dịch vụ** trích xuất các giao dịch từ tài khoản
    * Cập nhật hàng ngày
    * Phân loại các giao dịch
        * Cho phép người dùng ghi đè danh mục một cách thủ công
        * Không tự động phân loại lại
    * Phân tích chi tiêu hàng tháng theo danh mục
* **Dịch vụ** đề xuất ngân sách
    * Cho phép người dùng tự đặt ngân sách
    * Gửi thông báo khi sắp chạm hoặc vượt quá ngân sách
* **Dịch vụ** có tính sẵn sàng cao

#### Ngoài phạm vi

* **Dịch vụ** thực hiện thêm việc ghi log và phân tích số liệu

### Ràng buộc và giả định

#### Nêu các giả định

* Lưu lượng không phân bố đồng đều
* Việc tự động cập nhật tài khoản hàng ngày chỉ áp dụng cho những người dùng hoạt động trong 30 ngày qua
* Việc thêm hoặc xóa tài khoản tài chính tương đối hiếm
* Thông báo ngân sách không cần gửi tức thì
* 10 triệu người dùng
    * 10 danh mục ngân sách cho mỗi người dùng = 100 triệu mục ngân sách
    * Ví dụ về các danh mục:
        * Nhà ở (Housing) = $1,000
        * Ăn uống (Food) = $200
        * Xăng dầu (Gas) = $100
    * Người bán (seller) được dùng để xác định danh mục giao dịch
        * 50.000 người bán
* 30 triệu tài khoản tài chính
* 5 tỷ giao dịch mỗi tháng
* 500 triệu request đọc mỗi tháng
* Tỷ lệ ghi/đọc là 10:1
    * Thiên về ghi, người dùng thực hiện giao dịch hàng ngày, nhưng ít người truy cập trang web hàng ngày

#### Tính toán mức sử dụng

**Hãy hỏi rõ người phỏng vấn xem bạn có nên thực hiện các phép tính ước lượng nhanh (back-of-the-envelope) về mức sử dụng hay không.**

* Kích thước mỗi giao dịch:
    * `user_id` - 8 byte
    * `created_at` - 5 byte
    * `seller` - 32 byte
    * `amount` - 5 byte
    * Tổng: ~50 byte
* 250 GB nội dung giao dịch mới mỗi tháng
    * 50 byte mỗi giao dịch * 5 tỷ giao dịch mỗi tháng
    * 9 TB nội dung giao dịch mới trong 3 năm
    * Giả định phần lớn là giao dịch mới thay vì cập nhật giao dịch đã có
* Trung bình 2.000 giao dịch mỗi giây
* Trung bình 200 request đọc mỗi giây

Bảng quy đổi tiện dụng:

* 2,5 triệu giây mỗi tháng
* 1 request mỗi giây = 2,5 triệu request mỗi tháng
* 40 request mỗi giây = 100 triệu request mỗi tháng
* 400 request mỗi giây = 1 tỷ request mỗi tháng

## Bước 2: Tạo thiết kế tổng quan

> Phác thảo một thiết kế tổng quan với tất cả các thành phần quan trọng.

![Imgur](http://i.imgur.com/E8klrBh.png)

## Bước 3: Thiết kế các thành phần cốt lõi

> Đi sâu vào chi tiết của từng thành phần cốt lõi.

### Trường hợp sử dụng: Người dùng kết nối tới một tài khoản tài chính

Chúng ta có thể lưu thông tin của 10 triệu người dùng trong một [cơ sở dữ liệu quan hệ](../../../README.md#hệ-quản-trị-cơ-sở-dữ-liệu-quan-hệ-relational-database-management-system---rdbms). Chúng ta nên thảo luận về [các trường hợp sử dụng và sự đánh đổi giữa việc chọn SQL hay NoSQL](../../../README.md#sql-hay-nosql).

* **Client** gửi một request tới **Web Server**, đang chạy như một [reverse proxy](../../../README.md#reverse-proxy-máy-chủ-web)
* **Web Server** chuyển tiếp request tới máy chủ **Accounts API**
* Máy chủ **Accounts API** cập nhật bảng `accounts` trong **SQL Database** với thông tin tài khoản vừa nhập

**Hãy hỏi rõ người phỏng vấn xem bạn được kỳ vọng viết bao nhiêu code**.

Bảng `accounts` có thể có cấu trúc như sau:

```
id int NOT NULL AUTO_INCREMENT
created_at datetime NOT NULL
last_update datetime NOT NULL
account_url varchar(255) NOT NULL
account_login varchar(32) NOT NULL
account_password_hash char(64) NOT NULL
user_id int NOT NULL
PRIMARY KEY(id)
FOREIGN KEY(user_id) REFERENCES users(id)
```

Chúng ta sẽ tạo [chỉ mục (index)](../../../README.md#sử-dụng-chỉ-mục-index-tốt) trên `id`, `user_id ` và `created_at` để tăng tốc tra cứu (thời gian logarit thay vì quét toàn bộ bảng) và để giữ dữ liệu trong bộ nhớ. Đọc tuần tự 1 MB từ bộ nhớ mất khoảng 250 micro giây, trong khi đọc từ SSD mất gấp 4 lần và từ đĩa mất gấp 80 lần.<sup><a href=../../../README.md#các-con-số-về-độ-trễ-mà-mọi-lập-trình-viên-nên-biết>1</a></sup>

Chúng ta sẽ dùng một [**REST API**](../../../README.md#chuyển-giao-trạng-thái-đại-diện-representational-state-transfer---rest) công khai:

```
$ curl -X POST --data '{ "user_id": "foo", "account_url": "bar", \
    "account_login": "baz", "account_password": "qux" }' \
    https://mint.com/api/v1/account
```

Với giao tiếp nội bộ, chúng ta có thể dùng [gọi thủ tục từ xa (Remote Procedure Call)](../../../README.md#gọi-thủ-tục-từ-xa-remote-procedure-call---rpc).

Tiếp theo, dịch vụ trích xuất các giao dịch từ tài khoản.

### Trường hợp sử dụng: Dịch vụ trích xuất các giao dịch từ tài khoản

Chúng ta sẽ muốn trích xuất thông tin từ một tài khoản trong các trường hợp sau:

* Người dùng liên kết tài khoản lần đầu
* Người dùng làm mới tài khoản một cách thủ công
* Tự động mỗi ngày đối với những người dùng đã hoạt động trong 30 ngày qua

Luồng dữ liệu (Data flow):

* **Client** gửi một request tới **Web Server**
* **Web Server** chuyển tiếp request tới máy chủ **Accounts API**
* Máy chủ **Accounts API** đặt một công việc (job) vào một **Queue** như [Amazon SQS](https://aws.amazon.com/sqs/) hoặc [RabbitMQ](https://www.rabbitmq.com/)
    * Việc trích xuất giao dịch có thể mất một lúc, có lẽ chúng ta sẽ muốn làm việc này [bất đồng bộ với một hàng đợi](../../../README.md#xử-lý-bất-đồng-bộ-asynchronism), mặc dù điều này làm tăng thêm độ phức tạp
* **Transaction Extraction Service** thực hiện các bước sau:
    * Lấy công việc từ **Queue** và trích xuất các giao dịch của tài khoản tương ứng từ tổ chức tài chính, lưu kết quả dưới dạng file log thô trong **Object Store**
    * Dùng **Category Service** để phân loại từng giao dịch
    * Dùng **Budget Service** để tính tổng chi tiêu hàng tháng theo danh mục
        * **Budget Service** dùng **Notification Service** để báo cho người dùng biết nếu họ sắp chạm hoặc đã vượt quá ngân sách
    * Cập nhật bảng `transactions` trong **SQL Database** với các giao dịch đã được phân loại
    * Cập nhật bảng `monthly_spending` trong **SQL Database** với tổng chi tiêu hàng tháng theo danh mục
    * Thông báo cho người dùng rằng các giao dịch đã được xử lý xong thông qua **Notification Service**:
        * Dùng một **Queue** (hàng đợi, không có trong hình) để gửi thông báo một cách bất đồng bộ

Bảng `transactions` có thể có cấu trúc như sau:

```
id int NOT NULL AUTO_INCREMENT
created_at datetime NOT NULL
seller varchar(32) NOT NULL
amount decimal NOT NULL
user_id int NOT NULL
PRIMARY KEY(id)
FOREIGN KEY(user_id) REFERENCES users(id)
```

Chúng ta sẽ tạo [chỉ mục](../../../README.md#sử-dụng-chỉ-mục-index-tốt) trên `id`, `user_id ` và `created_at`.

Bảng `monthly_spending` có thể có cấu trúc như sau:

```
id int NOT NULL AUTO_INCREMENT
month_year date NOT NULL
category varchar(32)
amount decimal NOT NULL
user_id int NOT NULL
PRIMARY KEY(id)
FOREIGN KEY(user_id) REFERENCES users(id)
```

Chúng ta sẽ tạo [chỉ mục](../../../README.md#sử-dụng-chỉ-mục-index-tốt) trên `id` và `user_id `.

#### Category service (dịch vụ phân loại)

Với **Category Service**, chúng ta có thể khởi tạo (seed) một từ điển ánh xạ người bán sang danh mục với những người bán phổ biến nhất. Nếu ước tính có 50.000 người bán và mỗi mục chiếm chưa tới 255 byte, từ điển sẽ chỉ chiếm khoảng 12 MB bộ nhớ.

**Hãy hỏi rõ người phỏng vấn xem bạn được kỳ vọng viết bao nhiêu code**.

```python
class DefaultCategories(Enum):

    HOUSING = 0
    FOOD = 1
    GAS = 2
    SHOPPING = 3
    ...

seller_category_map = {}
seller_category_map['Exxon'] = DefaultCategories.GAS
seller_category_map['Target'] = DefaultCategories.SHOPPING
...
```

Với những người bán chưa có sẵn trong map ban đầu, chúng ta có thể áp dụng cách tiếp cận dựa vào cộng đồng (crowdsourcing) bằng cách đánh giá các lần ghi đè danh mục thủ công mà người dùng cung cấp. Chúng ta có thể dùng một heap để nhanh chóng tra cứu lần ghi đè thủ công phổ biến nhất cho mỗi người bán trong thời gian O(1).

```python
class Categorizer(object):

    def __init__(self, seller_category_map, seller_category_crowd_overrides_map):
        self.seller_category_map = seller_category_map
        self.seller_category_crowd_overrides_map = \
            seller_category_crowd_overrides_map

    def categorize(self, transaction):
        if transaction.seller in self.seller_category_map:
            return self.seller_category_map[transaction.seller]
        elif transaction.seller in self.seller_category_crowd_overrides_map:
            self.seller_category_map[transaction.seller] = \
                self.seller_category_crowd_overrides_map[transaction.seller].peek_min()
            return self.seller_category_map[transaction.seller]
        return None
```

Triển khai Transaction:

```python
class Transaction(object):

    def __init__(self, created_at, seller, amount):
        self.created_at = created_at
        self.seller = seller
        self.amount = amount
```

### Trường hợp sử dụng: Dịch vụ đề xuất ngân sách

Để bắt đầu, chúng ta có thể dùng một mẫu ngân sách chung, phân bổ số tiền cho các danh mục dựa trên các bậc thu nhập. Với cách tiếp cận này, chúng ta sẽ không phải lưu 100 triệu mục ngân sách đã xác định trong phần ràng buộc, mà chỉ lưu những mục người dùng ghi đè. Nếu người dùng ghi đè một danh mục ngân sách, chúng ta có thể lưu phần ghi đè đó trong `TABLE budget_overrides`.

```python
class Budget(object):

    def __init__(self, income):
        self.income = income
        self.categories_to_budget_map = self.create_budget_template()

    def create_budget_template(self):
        return {
            DefaultCategories.HOUSING: self.income * .4,
            DefaultCategories.FOOD: self.income * .2,
            DefaultCategories.GAS: self.income * .1,
            DefaultCategories.SHOPPING: self.income * .2,
            ...
        }

    def override_category_budget(self, category, amount):
        self.categories_to_budget_map[category] = amount
```

Với **Budget Service**, chúng ta có thể chạy các truy vấn SQL trên bảng `transactions` để tạo bảng tổng hợp `monthly_spending`. Bảng `monthly_spending` nhiều khả năng sẽ có ít hàng hơn nhiều so với tổng số 5 tỷ giao dịch, vì người dùng thường có nhiều giao dịch mỗi tháng.

Một phương án thay thế là chạy các job **MapReduce** trên các file giao dịch thô để:

* Phân loại từng giao dịch
* Tạo tổng chi tiêu hàng tháng theo danh mục

Chạy phân tích trên các file giao dịch có thể giảm đáng kể tải cho cơ sở dữ liệu.

Chúng ta có thể gọi **Budget Service** để chạy lại phân tích nếu người dùng cập nhật một danh mục.

**Hãy hỏi rõ người phỏng vấn xem bạn được kỳ vọng viết bao nhiêu code**.

Định dạng file log mẫu, phân tách bằng tab:

```
user_id   timestamp   seller  amount
```

Triển khai **MapReduce**:

```python
class SpendingByCategory(MRJob):

    def __init__(self, categorizer):
        self.categorizer = categorizer
        self.current_year_month = calc_current_year_month()
        ...

    def calc_current_year_month(self):
        """Trả về năm và tháng hiện tại."""
        ...

    def extract_year_month(self, timestamp):
        """Trả về phần năm và tháng của timestamp."""
        ...

    def handle_budget_notifications(self, key, total):
        """Gọi API thông báo nếu sắp chạm hoặc đã vượt ngân sách."""
        ...

    def mapper(self, _, line):
        """Phân tích từng dòng log, trích xuất và biến đổi các dòng liên quan.

        Đối số line sẽ có dạng:

        user_id   timestamp   seller  amount

        Dùng categorizer để chuyển người bán (seller) thành danh mục (category),
        phát ra các cặp key-value có dạng:

        (user_id, 2016-01, shopping), 25
        (user_id, 2016-01, shopping), 100
        (user_id, 2016-01, gas), 50
        """
        user_id, timestamp, seller, amount = line.split('\t')
        category = self.categorizer.categorize(seller)
        period = self.extract_year_month(timestamp)
        if period == self.current_year_month:
            yield (user_id, period, category), amount

    def reducer(self, key, value):
        """Cộng tổng các giá trị của mỗi key.

        (user_id, 2016-01, shopping), 125
        (user_id, 2016-01, gas), 50
        """
        total = sum(values)
        yield key, sum(values)
```

## Bước 4: Mở rộng thiết kế

> Xác định và xử lý các điểm nghẽn dựa trên các ràng buộc.

![Imgur](http://i.imgur.com/V5q57vU.png)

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
* [Xử lý bất đồng bộ (Asynchronism)](../../../README.md#xử-lý-bất-đồng-bộ-asynchronism)
* [Các mô hình nhất quán](../../../README.md#các-mô-hình-nhất-quán-consistency-patterns)
* [Các mô hình đảm bảo tính sẵn sàng](../../../README.md#các-mô-hình-đảm-bảo-tính-sẵn-sàng-availability-patterns)

Chúng ta sẽ bổ sung thêm một trường hợp sử dụng: **Người dùng** truy cập các bản tóm tắt và giao dịch.

Session người dùng, số liệu thống kê tổng hợp theo danh mục và các giao dịch gần đây có thể được đặt trong một **Memory Cache** như Redis hoặc Memcached.

* **Client** gửi một request đọc tới **Web Server**
* **Web Server** chuyển tiếp request tới máy chủ **Read API**
    * Nội dung tĩnh có thể được phục vụ từ **Object Store** như S3, được cache trên **CDN**
* Máy chủ **Read API** thực hiện các bước sau:
    * Kiểm tra nội dung trong **Memory Cache**
        * Nếu URL có trong **Memory Cache**, trả về nội dung đã cache
        * Ngược lại
            * Nếu URL có trong **SQL Database**, lấy nội dung
                * Cập nhật **Memory Cache** với nội dung đó

Tham khảo [Khi nào cập nhật cache](../../../README.md#khi-nào-cập-nhật-cache) để biết các sự đánh đổi và phương án thay thế. Cách tiếp cận trên mô tả [cache-aside](../../../README.md#cache-aside).

Thay vì giữ bảng tổng hợp `monthly_spending` trong **SQL Database**, chúng ta có thể tạo một **Analytics Database** riêng sử dụng một giải pháp kho dữ liệu (data warehousing) như Amazon Redshift hoặc Google BigQuery.

Có thể chúng ta chỉ muốn lưu dữ liệu `transactions` của một tháng trong cơ sở dữ liệu, phần còn lại lưu trong kho dữ liệu (data warehouse) hoặc trong một **Object Store**. Một **Object Store** như Amazon S3 có thể dễ dàng đáp ứng ràng buộc 250 GB nội dung mới mỗi tháng.

Để xử lý 200 request đọc mỗi giây *trung bình* (cao hơn vào giờ cao điểm), lưu lượng cho nội dung phổ biến nên được xử lý bởi **Memory Cache** thay vì cơ sở dữ liệu. **Memory Cache** cũng hữu ích để xử lý lưu lượng phân bố không đồng đều và các đợt tăng đột biến. Các **SQL Read Replicas** sẽ có thể xử lý các trường hợp cache miss, miễn là các replica không bị quá tải vì phải nhân bản các thao tác ghi.

2.000 lượt ghi giao dịch mỗi giây *trung bình* (cao hơn vào giờ cao điểm) có thể là quá sức đối với một **SQL Write Master-Slave** duy nhất. Có thể chúng ta sẽ cần áp dụng thêm các mô hình mở rộng SQL:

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
