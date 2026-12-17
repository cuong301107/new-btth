from bang_tin import Node, NoticeBoard


def remove_all(board, notice_id):
    removed = 0
    while board.head is not None and board.head.value == notice_id:
        board.head = board.head.next
        board.size -= 1
        removed += 1
    if board.head is None:
        board.tail = None
        return removed

    previous = board.head
    current = board.head.next
    while current is not None:
        if current.value == notice_id:
            previous.next = current.next
            board.size -= 1
            removed += 1
            if current is board.tail:
                board.tail = previous
            current = previous.next
        else:
            previous = current
            current = current.next
    return removed


def count_with_prefix(board, prefix):
    count = 0
    current = board.head
    while current is not None:
        if str(current.value).startswith(prefix):
            count += 1
        current = current.next
    return count


def oldest(board):
    if board.tail is None:
        return None
    return board.tail.value
