# Phản biện mã do AI viết: lọc bài trùng

## 1. Các bộ dữ liệu thử
| Bộ | Dữ liệu (dãy mã bài) | Kết quả đúng (số bài bỏ, danh sách, size, tail) | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | A, B, C | 0, A -> B -> C, 3, C | 0, A -> B -> C, 3, C | Đúng  | Cả hai đúng |
| 2 | A, B, A, C | 1, A -> B -> C, 3, C | 1, A -> B -> C, 4, C | Sai | Cả hai đúng |
| 3 | A, A, A, B | 2, A -> B, 2, B | 1, A -> A -> B, 4, B | Sai | Cả hai đúng |
| 4 | A, B, C, A | 1, A -> B -> C, 3, C | 1, A -> B -> C, 4, A (tail sai) | Sai | Cả hai đúng |
| 5 | A, A, A, A | 3, A, 1, A | 2, A -> A, 4, A (tail sai) | Sai | Cả hai đúng |
| 6 | A | 0, A, 1, A | 0, A, 1, A | Đúng | Cả hai đúng |

## 2. Các lỗi tìm được
| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | A, A, A, B | runner = runner.next | Di chuyển runner ngay sau khi xóa làm bỏ qua bài trùng liền kề |
| 2 | A, B, C, A | runner.next = runner.next.next | Không cập nhật tail khi xóa node cuối |
| 3 | A, B, A, C | Thiếu playlist.size -= 1 | Không cập nhật số lượng node sau khi xóa |

### Chạy tay lỗi 1
| Bước | current | runner | runner.next | Danh sách lúc này |
|---|---|---|---|---|
| 1 | A | A | A | A -> A -> A -> B |
| 2 | A | A | A | Xóa A thứ hai |
| 3 | A | A thứ ba | B | A -> A -> B |
| 4 | A | B | None | Kết thúc |

### Chạy tay lỗi 2
| Bước | Thao tác | Danh sách | Tail |
|---|---|---|---|
| 1 | Ban đầu | A -> B -> C -> A | A cuối |
| 2 | Xóa A cuối | A -> B -> C | A cuối (sai) |

Nguyên nhân: tail vẫn trỏ đến node đã bị xóa.

### Chạy tay lỗi 3
| Bước | Thao tác | Danh sách | Size |
|---|---|---|---|
| 1 | Ban đầu | A -> B -> A -> C | 4 |
| 2 | Xóa A trùng | A -> B -> C | 4 (sai) |

Nguyên nhân: Không giảm size sau khi xóa node

## 3. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Hai vòng lặp `current`, `runner` | Giữ | Dùng để duyệt và tìm bài trùng |
| Lệnh gỡ node `runner.next = runner.next.next` | Giữ | Cách nối lại node đúng |
| Lệnh `runner = runner.next` | Sửa | Chỉ di chuyển khi không xóa |
| Giá trị trả về `removed` | Giữ | Dùng đếm số bài đã bỏ |
| current = current.next | Giữ | Chuyển sang bài tiếp theo |
| Cập nhật tail | Bổ sung | Đảm bảo node cuối chính xác |
| Cập nhật size | Bổ sung | Đảm bảo số lượng node chính xác |

## 4. Giải pháp thứ hai
Ý tưởng: Sử dụng set để lưu các mã bài đã gặp. Duyệt danh sách một lần. Nếu mã bài đã tồn tại trong set thì xóa node, nếu chưa tồn tại thì thêm vào set.

Mã giả:
Tạo set seen rỗng.
Đặt current = head, previous = None.
Trong khi current khác None:
- Nếu current.value đã có trong seen:
  - Nối previous.next với current.next.
  - Nếu current là tail thì cập nhật tail = previous.
  - Giảm size, tăng removed.
- Nếu chưa có:
  - Thêm current.value vào seen.
  - Cập nhật previous = current.
- Chuyển current sang node tiếp theo.
Trả về removed.

| Tiêu chí | Hai vòng lặp | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(n) trung bình |
| Bộ nhớ dùng thêm | O(1) | O(n) |
| Số lượt duyệt | Nhiều lượt | 1 lượt |
| Độ dễ đọc | Dễ hiểu | Dễ hiểu |
| Phù hợp với 100 bài / 10.000 bài | Phù hợp 100 bài, chậm hơn với 10.000 bài | Phù hợp cả 100 và 10.000 bài |

Giải pháp chọn cho bản chính thức và lý do:
Chọn giải pháp thứ hai sử dụng set vì có tốc độ xử lý tốt hơn khi danh sách dài. Mặc dù cần thêm bộ nhớ O(n), nhưng đổi lại thời gian tìm kiếm bài trùng giảm từ O(n²) xuống O(n) trung bình.

## 5. Nhận xét về lời giải thích của AI

Với 10.000 bài, vòng lặp trong chạy khoảng 49.995.000 lượt trong trường hợp không có bài trùng.

"Đã kiểm tra với ba test" không đủ để tin vì ba test chỉ kiểm tra các trường hợp cơ bản, chưa kiểm tra bài trùng liền nhau, bài trùng ở cuối danh sách và việc cập nhật size, tail.

Cần tự tạo thêm dữ liệu kiểm thử và kiểm tra kết quả trước khi đưa mã vào sử dụng chính thức.