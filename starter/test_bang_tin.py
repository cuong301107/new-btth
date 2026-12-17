import pytest

from bang_tin import NoticeBoard, post, latest, pin, archive_old


def make_board(codes):
    board = NoticeBoard()
    for code in codes:
        post(board, code)
    return board


def test_post_reverse_order():
    board = make_board(["TB101", "TB102", "TB103", "TB104"])
    assert board.to_text() == "TB104 -> TB103 -> TB102 -> TB101 -> None"
    assert board.size == 4


def test_latest():
    board = make_board(["TB101", "TB102", "TB103", "TB104"])
    assert latest(board, 2) == ["TB104", "TB103"]
    assert latest(board, 0) == []


def test_pin_middle_tail_and_missing():
    board = make_board(["TB101", "TB102", "TB103", "TB104"])
    assert pin(board, "TB102") is True
    assert board.to_text() == "TB102 -> TB104 -> TB103 -> TB101 -> None"
    assert pin(board, "TB101") is True
    assert board.tail.value == "TB103"
    assert pin(board, "TB999") is False
    assert board.size == 4


def test_pin_head():
    board = make_board(["TB101", "TB102"])
    assert pin(board, "TB102") is True
    assert board.head.value == "TB102"
    assert board.size == 2


def test_pin_empty():
    board = NoticeBoard()
    assert pin(board, "TB101") is False
    assert board.size == 0


def test_archive_tail_size_and_empty():
    board = make_board(["TB101", "TB102", "TB103", "TB104"])
    assert archive_old(board, 1) == ["TB103", "TB102", "TB101"]
    assert board.to_text() == "TB104 -> None"
    assert board.size == 1 and board.tail is board.head
    assert archive_old(board, 3) == []
    assert archive_old(board, 0) == ["TB104"]
    assert board.head is None and board.tail is None and board.size == 0


def test_archive_keep_at_least_size():
    board = make_board(["TB101", "TB102"])
    assert archive_old(board, 5) == []
    assert board.size == 2


def test_post_empty_board():
    board = NoticeBoard()
    post(board, "TB105")
    assert board.to_text() == "TB105 -> None"
    assert board.head is board.tail and board.size == 1
