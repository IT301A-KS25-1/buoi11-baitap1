# Phân tích và thiết kế: soạn tin Zalo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem tin nhắn | Lựa chọn `1` (str) | Tin nhắn: Chào anh Hùng | Không có |
| Gõ một từ | Lựa chọn `2` (str), từ cần gõ (str) | Tin nhắn được cập nhật sau khi thêm từ | Lỗi: Mỗi lần gõ một từ, 1 đến 20 ký tự |
| Xóa từ cuối | Lựa chọn `3` (str) | Đã xóa "Hùng". Tin nhắn: Chào anh | Lỗi: Tin nhắn đang trống |
| Hoàn tác | Lựa chọn `4` (str) | Đã hoàn tác (gõ "Hùng"). Tin nhắn: Chào anh | Lỗi: Không có thao tác để hoàn tác |
| Làm lại | Lựa chọn `5` (str) | Đã làm lại (gõ "Hùng"). Tin nhắn: Chào anh Hùng | Lỗi: Không có thao tác để làm lại |
| Thoát | Lựa chọn `6` (str) | Đã lưu bản nháp. Tạm biệt! | Không có |
| Nhập lựa chọn khác | Lựa chọn không thuộc 1 đến 6 (str) | Không có | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. |

## 2. Luồng chương trình

1. Khởi tạo đối tượng `Draft`.
2. Tạo tin nhắn ban đầu gồm ba từ: `Chào anh Hùng`.
3. Lưu ba thao tác gõ ban đầu vào `undo_stack`.
4. Hiển thị menu và nhận lựa chọn của người dùng.
5. Xử lý theo lựa chọn:
   - `1`: Hiển thị nội dung tin nhắn.
   - `2`: Nhập một từ, kiểm tra dữ liệu, thêm từ vào cuối tin nhắn và lưu thao tác vào `undo_stack`.
   - `3`: Xóa từ cuối tin nhắn và lưu thao tác xóa vào `undo_stack`.
   - `4`: Lấy thao tác gần nhất từ `undo_stack` để hoàn tác, sau đó chuyển thao tác sang `redo_stack`.
   - `5`: Lấy thao tác gần nhất từ `redo_stack` để làm lại, sau đó chuyển thao tác sang `undo_stack`.
   - `6`: In thông báo thoát và kết thúc chương trình.
6. Nếu dữ liệu không hợp lệ, in thông báo lỗi và tiếp tục vòng lặp menu.

## 3. Hai ngăn xếp sau từng thao tác

Quy ước: Phần tử bên trái là đáy, phần tử bên phải là đỉnh. Trạng thái ban đầu có tin nhắn `Chào anh Hùng`.

| Thao tác | Tin nhắn | Ngăn xếp hoàn tác (đáy -> đỉnh) | Ngăn xếp làm lại (đáy -> đỉnh) |
|---|---|---|---|
| Khởi tạo | Chào anh Hùng | [("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")] | [] |
| Xóa từ cuối | Chào anh | [("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")] | [] |
| Gõ từ Lan | Chào anh Lan | [("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng"), ("gõ", "Lan")] | [] |
| Hoàn tác gõ Lan | Chào anh | [("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")] | [("gõ", "Lan")] |
| Hoàn tác xóa Hùng | Chào anh Hùng | [("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")] | [("gõ", "Lan"), ("xóa", "Hùng")] |
| Làm lại xóa Hùng | Chào anh | [("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")] | [("gõ", "Lan")] |

## 4. Đỉnh ở cuối hay ở đầu list

Đỉnh ngăn xếp nằm ở **cuối list**.

- `push()` sử dụng `append()` để thêm phần tử vào cuối list.
- `pop()` sử dụng `pop()` để lấy và xóa phần tử cuối list.
- `peek()` sử dụng `self._items[-1]` để xem phần tử cuối mà không xóa nó.

Cách cài đặt này tuân theo nguyên tắc LIFO (Last In, First Out - vào sau, ra trước).

Độ phức tạp thời gian:
- `push()`: O(1) trung bình.
- `pop()`: O(1).
- `peek()`: O(1).
- `is_empty()`: O(1).
- `size()`: O(1).