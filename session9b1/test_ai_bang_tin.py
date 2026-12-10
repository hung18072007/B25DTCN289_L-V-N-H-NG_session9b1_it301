
from bang_tin import NoticeBoard, post
from ai_bang_tin import remove_all, count_with_prefix, oldest


def make_board(ids):
    board = NoticeBoard()

    for notice_id in ids:
        post(board, notice_id)

    return board


def values(board):
    result = []
    current = board.head

    while current is not None:
        result.append(current.value)
        current = current.next

    return result


def test_em_remove_head():
    board = make_board(["TB101", "TB102", "TB103"])

    assert remove_all(board, "TB103") == 1
    assert values(board) == ["TB102", "TB101"]
    assert board.head.value == "TB102"
    assert board.tail.value == "TB101"
    assert board.size == 2


def test_em_remove_tail():
    board = make_board(["TB101", "TB102", "TB103"])

    assert remove_all(board, "TB101") == 1
    assert values(board) == ["TB103", "TB102"]
    assert board.tail.value == "TB102"
    assert board.tail.next is None
    assert board.size == 2


def test_em_remove_consecutive():
    board = make_board(["TB101", "TB102", "TB102", "TB102"])

    assert remove_all(board, "TB102") == 3
    assert values(board) == ["TB101"]
    assert board.head is board.tail
    assert board.size == 1


def test_em_remove_all():
    board = make_board(["TB101", "TB101", "TB101"])

    assert remove_all(board, "TB101") == 3
    assert board.head is None
    assert board.tail is None
    assert board.size == 0


def test_em_remove_empty():
    board = make_board([])

    assert remove_all(board, "TB101") == 0
    assert board.head is None
    assert board.tail is None
    assert board.size == 0


def test_em_prefix():
    board = make_board(["KT001", "TB101", "KT002", "TB102"])

    assert count_with_prefix(board, "KT") == 2
    assert count_with_prefix(board, "TB") == 2
    assert count_with_prefix(board, "XX") == 0


def test_em_oldest_empty():
    board = make_board([])

    assert oldest(board) is None


def test_em_oldest_nonempty():
    board = make_board(["TB101", "TB102", "TB103"])

    assert oldest(board) == "TB101"
