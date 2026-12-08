# -*- coding: utf-8 -*-


class QueryApi(object):

    def __init__(self, memory_cache, reverse_index_cluster):
        self.memory_cache = memory_cache
        self.reverse_index_cluster = reverse_index_cluster

    def parse_query(self, query):
        """Loại bỏ markup, tách văn bản thành các thuật ngữ, xử lý lỗi chính tả,
        chuẩn hóa chữ hoa/thường, chuyển sang dùng các phép toán boolean.
        """
        ...

    def process_query(self, query):
        query = self.parse_query(query)
        results = self.memory_cache.get(query)
        if results is None:
            results = self.reverse_index_cluster.process_search(query)
            self.memory_cache.set(query, results)
        return results


class Node(object):

    def __init__(self, query, results):
        self.query = query
        self.results = results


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


class Cache(object):

    def __init__(self, MAX_SIZE):
        self.MAX_SIZE = MAX_SIZE
        self.size = 0
        self.lookup = {}
        self.linked_list = LinkedList()

    def get(self, query):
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
        node = self.map[query]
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
