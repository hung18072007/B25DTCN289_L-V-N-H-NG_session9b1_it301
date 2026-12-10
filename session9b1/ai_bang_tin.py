
def remove_all(board, notice_id):
    """Xóa mọi node có value bằng notice_id."""
    current = board.head
    previous = None
    removed_count = 0

    while current is not None:
        next_node = current.next

        if current.value == notice_id:
            if previous is None:
                board.head = next_node
            else:
                previous.next = next_node

            if current is board.tail:
                board.tail = previous

            current.next = None
            board.size -= 1
            removed_count += 1

        else:
            previous = current

        current = next_node

    if board.head is None:
        board.tail = None

    return removed_count


def count_with_prefix(board, prefix):
    """Đếm các mã thông báo bắt đầu bằng prefix."""
    count = 0
    current = board.head

    while current is not None:
        if current.value.startswith(prefix):
            count += 1

        current = current.next

    return count


def oldest(board):
    """Trả về mã thông báo cũ nhất."""
    if board.tail is None:
        return None

    return board.tail.value
