# Nhật ký phản biện AI

Họ tên: ................................  
Mã sinh viên: ................................

## 1. Nhật ký kiểm tra

| Hàm | Trường hợp kiểm tra | Test | Kết quả AI | Quyết định | Cách sửa | Kết quả |
|---|---|---|---|---|---|---|
| `remove_all` | Xóa đầu, cuối, xóa hết | `test_em_remove_tail`, `test_em_remove_all` | Sai tail, size | Sửa | Cập nhật tail và size khi xóa | Passed |
| `count_with_prefix` | Prefix đúng, sai, rỗng | `test_em_prefix` | Đúng | Giữ | Không cần sửa | Passed |
| `oldest` | Bảng tin rỗng | `test_em_oldest_empty` | Bị lỗi khi bảng rỗng | Sửa | Kiểm tra bảng rỗng trước khi lấy tail | Passed |

## 2. Kết quả kiểm tra

`python -m pytest -q test_ai_bang_tin.py`: 9 passed.

## 3. Vì sao test AI xanh nhưng vẫn sai?

Các test ban đầu chưa kiểm tra hết trường hợp đặc biệt như bảng rỗng, xóa node cuối và xóa toàn bộ danh sách nên vẫn còn lỗi.

## 4. Sử dụng AI

- Câu lệnh: Kiểm tra lỗi ba hàm, viết test trường hợp biên và sửa code để head, tail, size đúng.
- Chỗ em không đồng ý: Em không tin rằng code hoàn toàn đúng chỉ vì test xanh. Em bổ sung test để kiểm tra thêm các trường hợp dễ gây lỗi.
