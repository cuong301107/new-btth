from bang_tin import NoticeBoard, post
from ai_bang_tin import remove_all, count_with_prefix, oldest


def make_board(codes):
    board = NoticeBoard()
    for code in codes:
        post(board, code)
    return board


def test_remove_all_basic():
    board = make_board(["TB101", "TB102", "TB101"])
    assert remove_all(board, "TB101") == 2
    assert board.to_text() == "TB102 -> None"
    assert board.size == 1 and board.tail is board.head


def test_count_with_prefix():
    board = make_board(["KT1", "TB101", "KT2", "TB102"])
    assert count_with_prefix(board, "KT") == 2


def test_oldest():
    board = make_board(["TB101", "TB102", "TB103"])
    assert oldest(board) == "TB101"


def test_empty_functions():
    board = NoticeBoard()
    assert remove_all(board, "TB101") == 0
    assert count_with_prefix(board, "TB") == 0
    assert oldest(board) is None


def test_em_remove_all_consecutive_and_tail():
    board = make_board(["TB101", "TB102", "TB103", "TB102", "TB102"])
    assert remove_all(board, "TB102") == 3
    assert board.to_text() == "TB103 -> TB101 -> None"
    assert board.size == 2
    assert board.tail.value == "TB101"


def test_em_remove_all_every_node():
    board = make_board(["KT1", "KT1", "KT1"])
    assert remove_all(board, "KT1") == 3
    assert board.head is None
    assert board.tail is None
    assert board.size == 0


def test_em_remove_all_head_does_not_leave_wrong_tail():
    board = make_board(["TB101", "TB102"])
    assert remove_all(board, "TB101") == 1
    assert board.head is board.tail
    assert board.tail.value == "TB102"
