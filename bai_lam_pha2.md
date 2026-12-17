# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề: 10
- **Họ tên: Nguyen Quy Dung
- **Lớp: CNTT1
- **Link repository: https://github.com/dungvyvp2007-tech/IT301A-KS25-HACKATHON-B25DTCN083-NGUYEN-QUY-DUNG
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:https://chatgpt.com/s/cx_6b234c703eac81919002abdb40f3ce62

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
2 passed, 1 warning in 0.04s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng | Đúng | |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới | Đúng | |
| TH4. Mã bảo hành không có trong hàng | Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Có thể phải duyệt từ đầu đến node cuối mới tìm thấy hoặc kết luận không có. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần đổi một liên kết, cập nhật tail khi cần và giảm kích thước. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm độ phức tạp xấu nhất của toàn bộ `roi_hang`: vẫn phải duyệt để tìm node theo mã bảo hành nên là O(n). Danh sách liên kết đôi chỉ giúp gỡ node O(1) khi đã có tham chiếu đến node đó, nhưng ở đây vẫn phải tìm node trước.
