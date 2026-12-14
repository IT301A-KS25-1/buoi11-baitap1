class ArrayStack:
    """Ngăn xếp cài bằng list, đỉnh là phần tử cuối list."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class Draft:
    """Tin nhắn nháp và hai ngăn xếp hoàn tác, làm lại."""

    def __init__(self):
        self.words = []
        self.undo_stack = ArrayStack()
        self.redo_stack = ArrayStack()

    def text(self):
        return " ".join(self.words) if self.words else "(trống)"


def type_word(draft, text):
    """Gõ thêm một từ."""
    text = text.strip()

    if not text or len(text) > 20 or any(char.isspace() for char in text):
        raise ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")

    draft.words.append(text)

    operation = ("gõ", text)
    draft.undo_stack.push(operation)

    draft.redo_stack = ArrayStack()

    return text


def delete_word(draft):
    """Xóa từ cuối."""
    if not draft.words:
        raise ValueError("Tin nhắn đang trống")

    word = draft.words.pop()

    operation = ("xóa", word)
    draft.undo_stack.push(operation)

    draft.redo_stack = ArrayStack()

    return word


def undo(draft):
    """Hoàn tác thao tác gần nhất."""
    if draft.undo_stack.is_empty():
        raise ValueError("Không có thao tác để hoàn tác")

    operation = draft.undo_stack.pop()
    action, word = operation

    if action == "gõ":
        draft.words.pop()
    else:
        draft.words.append(word)

    draft.redo_stack.push(operation)

    return operation


def redo(draft):
    """Làm lại thao tác vừa hoàn tác."""
    if draft.redo_stack.is_empty():
        raise ValueError("Không có thao tác để làm lại")

    operation = draft.redo_stack.pop()
    action, word = operation

    if action == "gõ":
        draft.words.append(word)
    else:
        draft.words.pop()

    draft.undo_stack.push(operation)

    return operation
