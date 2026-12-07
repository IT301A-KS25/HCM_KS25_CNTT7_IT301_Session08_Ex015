"""Lọc bài trùng trong danh sách phát: danh sách liên kết đơn có head, tail, size; mỗi node giữ một mã bài."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    """Danh sách liên kết đơn có head, tail, size. Lớp này đã đúng, không cần sửa."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_last(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])


def remove_duplicates(playlist):
    """Bỏ các bài trùng mã, giữ lại lần xuất hiện đầu tiên. Trả về số bài đã bỏ."""
    removed = 0
    current = playlist.head

    while current is not None:
        runner = current

        while runner.next is not None:
            if runner.next.value == current.value:
                duplicate = runner.next
                runner.next = duplicate.next

                if duplicate == playlist.tail:
                    playlist.tail = runner

                playlist.size -= 1
                removed += 1
            else:
                runner = runner.next
    
        current = current.next
    return removed


def remove_duplicates_fast(playlist):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với remove_duplicates nhưng nhanh hơn khi danh sách dài."""
    seen = set()
    removed = 0

    current = playlist.head
    previous = None

    while current is not None:
        if current.value in seen:
            previous.next = current.next

            if current == playlist.tail:
                playlist.tail = previous

            playlist.size -= 1
            removed += 1
        else:
            seen.add(current.value)
            previous = current

        current = current.next

    return removed

if __name__ == "__main__":
    # Đoạn chạy thử: đổi dãy mã bài dưới đây để thử các bộ dữ liệu của bạn
    test_cases = [
        ["A", "B", "C"],
        ["A", "B", "A", "C"],
        ["A", "A", "A", "B"],
        ["A", "B", "C", "A"],
        ["A", "A", "A", "A"],
        ["A"]
    ]

    for codes in test_cases:
        print("\nDữ liệu:", codes)

        # Chạy giải pháp 1
        p1 = Playlist()
        for code in codes:
            p1.add_last(code)

        removed1 = remove_duplicates(p1)

        print("Giải pháp 1:")
        print("Số bài bỏ:", removed1)
        print("Danh sách:", p1.to_text())
        print("Size:", p1.size)
        print("Tail:", p1.tail.value if p1.tail else None)

        # Chạy giải pháp 2
        p2 = Playlist()
        for code in codes:
            p2.add_last(code)

        removed2 = remove_duplicates_fast(p2)

        print("Giải pháp 2:")
        print("Số bài bỏ:", removed2)
        print("Danh sách:", p2.to_text())
        print("Size:", p2.size)
        print("Tail:", p2.tail.value if p2.tail else None)
