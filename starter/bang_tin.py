"""Bảng tin dùng danh sách liên kết đơn."""


ANSWERS = {
    "post": "O(1)",
    "pin": "O(n)",
    "archive_old": "O(n)",
    "python_insert_zero": "O(n)",
}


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
        return " -> ".join(parts + ["None"])


def post(board, notice_id):
    node = Node(notice_id, board.head)
    board.head = node
    if board.tail is None:
        board.tail = node
    board.size += 1


def latest(board, k):
    result = []
    if k <= 0:
        return result
    current = board.head
    while current is not None and len(result) < k:
        result.append(current.value)
        current = current.next
    return result


def pin(board, notice_id):
    if board.head is None:
        return False
    if board.head.value == notice_id:
        return True

    previous = board.head
    current = board.head.next
    while current is not None:
        if current.value == notice_id:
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
    removed = []
    if keep < 0:
        keep = 0
    if keep >= board.size:
        return removed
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
    position = 1
    while position < keep:
        current = current.next
        position += 1

    removed_node = current.next
    board.tail = current
    board.tail.next = None
    while removed_node is not None:
        removed.append(removed_node.value)
        removed_node = removed_node.next
    board.size = keep
    return removed
