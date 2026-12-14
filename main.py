"""Chương trình menu dòng lệnh soạn tin nhắn Zalo. Chạy: python main.py"""
from soan_tin import Draft, type_word, delete_word, undo, redo


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ZALO - SOẠN TIN NHẮN =====")
    print("1. Xem tin nhắn")
    print("2. Gõ một từ")
    print("3. Xóa từ cuối")
    print("4. Hoàn tác")
    print("5. Làm lại")
    print("6. Thoát")


def main():
    draft = Draft()
    draft.words = ["Chào", "anh", "Hùng"]

    draft.undo_stack.push(("gõ", "Chào"))
    draft.undo_stack.push(("gõ", "anh"))
    draft.undo_stack.push(("gõ", "Hùng"))
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                print("Tin nhắn:", draft.text())

            elif choice == "2":
                word = input("Từ: ")
                type_word(draft, word)
                print("Tin nhắn:", draft.text())

            elif choice == "3":
                word = delete_word(draft)
                print(f'Đã xóa "{word}". Tin nhắn: {draft.text()}')

            elif choice == "4":
                action, word = undo(draft)
                print(f'Đã hoàn tác ({action} "{word}"). Tin nhắn: {draft.text()}')

            elif choice == "5":
                action, word = redo(draft)
                print(f'Đã làm lại ({action} "{word}"). Tin nhắn: {draft.text()}')

            elif choice == "6":
                print("Đã lưu bản nháp. Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
