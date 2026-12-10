class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class NoticeBoard:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        parts.append("None")
        return " -> ".join(parts)


def post(board, notice_id):
    """Đăng thông báo mới lên đầu bảng tin. O(1)."""
    new_node = Node(notice_id, board.head)
    board.head = new_node

    if board.tail is None:
        board.tail = new_node

    board.size += 1


def latest(board, k):
    """Trả về tối đa k thông báo đầu bảng."""
    result = []
    current = board.head

    while current is not None and len(result) < k:
        result.append(current.value)
        current = current.next

    return result


def pin(board, notice_id):
    """Đưa node có mã notice_id lên đầu, không tạo node mới."""
    if board.head is None:
        return False

    current = board.head
    previous = None

    while current is not None:
        if current.value == notice_id:
            if current is board.head:
                return True

            previous.next = current.next

            if current is board.tail:
                board.tail = previous

            current.next = board.head
            board.head = current

            return True

        previous = current
        current = current.next

    return False


def archive_old(board, keep):
    """Giữ lại keep node đầu, trả danh sách node bị cắt."""
    if keep >= board.size:
        return []

    removed = []

    if keep == 0:
        current = board.head

        while current is not None:
            removed.append(current.value)
            current = current.next

        board.head = None
        board.tail = None
        board.size = 0

        return removed

    current = board.head

    for _ in range(keep - 1):
        current = current.next

    removed_node = current.next
    current.next = None

    board.tail = current

    while removed_node is not None:
        removed.append(removed_node.value)
        removed_node = removed_node.next

    board.size = keep

    return removed


ANSWERS = {
    "post": "O(1)",
    "pin_xau_nhat": "O(n)",
    "archive_old": "O(n)",
    "list_post_dau": "O(n)",
}