# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| **Menu chính** | Lựa chọn chức năng (`str`, mong đợi `"1"` đến `"5"`) | Chuyển sang chức năng tương ứng; nếu chọn `"5"` thì thoát chương trình | Lựa chọn không hợp lệ (khi nhập khác `"1"`–`"5"` hoặc rỗng); không dừng chương trình |
| **1. Xem danh sách — 1. Toàn bộ** | Cách xem (`str`: `"1"`) | Chuỗi danh sách qua `to_text` (vd: `KH101 -> KH102 -> ... -> None`) và dòng `Tổng: <n> khách` | Nếu danh sách rỗng (`n = 0`): hiển thị `None` (hoặc thông báo rỗng theo mẫu) và `Tổng: 0 khách` |
| **1. Xem danh sách — 2. Một trang 3 khách** | Cách xem (`str`: `"2"`), vị trí bắt đầu (`str` -> `int`, đếm từ `1`) | Tối đa 3 dòng `<vt>. <mã_khách>` từ vị trí nhập (vd: `4. KH104`, `5. KH105`) | Vị trí không phải số nguyên, `< 1`, `> n`, hoặc danh sách rỗng: thông báo vị trí không hợp lệ kèm giới hạn theo `n` hiện tại; menu phụ sai: `Lựa chọn không hợp lệ.` |
| **2. Khách đặt cọc (thêm cuối)** | Mã khách (`str`, chuẩn hóa chữ hoa, vd: `kh106` -> `KH106`) | Thông báo nhận cọc thành công và vị trí mới `n + 1` (vd: `Đã nhận cọc của KH106, vị trí 6.`) | Mã sai định dạng hoặc mã đã tồn tại trong danh sách: thông báo lỗi tương ứng, không thêm vào danh sách |
| **3. Chèn khách ưu tiên** | Mã khách (`str`), vị trí chèn (`str` -> `int`, hợp lệ từ `1` đến `n + 1`) | Thông báo chèn thành công vào vị trí đã chọn | **Kiểm tra mã trước vị trí:** mã sai định dạng hoặc mã đã có -> báo lỗi mã; vị trí không phải số nguyên, `< 1`, hoặc `> n + 1` -> báo lỗi vị trí kèm giới hạn `1` đến `n + 1` hiện tại |
| **4. Hủy suất theo vị trí** | Vị trí cần hủy (`str` -> `int`, hợp lệ từ `1` đến `n`) | Thông báo hủy thành công suất tại vị trí đó (kèm mã khách nếu cần) | Danh sách trống (`n = 0`): thông báo danh sách trống; vị trí không phải số nguyên, `< 1`, hoặc `> n` -> báo lỗi vị trí kèm giới hạn hiện tại |
| **5. Thoát** | Lựa chọn `"5"` (`str`) | Kết thúc vòng lặp CLI gọn gàng | Không áp dụng; các lỗi ở bước trước không làm văng chương trình |

---

## 2. Luồng chương trình

1. **Khởi tạo:** Gọi `make_list()` để tạo danh sách liên kết đơn ban đầu gồm `KH101` đến `KH105` (đếm vị trí từ `1`, duy trì `head`, `tail`, và số lượng `n`).
2. **Vòng lặp menu chính (`main.py`):**
   - In menu chính (`1` đến `5`) và nhận lựa chọn từ người dùng.
   - Nếu không phải `"1"`–`"5"`: in thông báo lỗi, quay lại đầu vòng lặp.
3. **Nhánh Chức năng 1 (Xem danh sách):**
   - In menu phụ (`1. Toàn bộ`, `2. Một trang 3 khách`) và đọc lựa chọn.
   - Nếu chọn `"1"`: gọi `to_text(head)` và in `Tổng: <n> khách`.
   - Nếu chọn `"2"`: đọc vị trí bắt đầu; kiểm tra số nguyên và phạm vi `1 <= pos <= n` (khi `n > 0`). Nếu hợp lệ, duyệt tới `pos` và in tối đa 3 khách liên tiếp (ở trang cuối bắt đầu từ `n - 1` chỉ in 2 khách). Nếu sai, in thông báo kèm giới hạn hiện tại.
   - Nếu chọn khác `"1"`, `"2"`: in `Lựa chọn không hợp lệ.` và quay về menu chính.
4. **Nhánh Chức năng 2 (Khách đặt cọc — thêm cuối):**
   - Nhập mã khách; chuẩn hóa và kiểm tra định dạng + trùng mã. Nếu lỗi thì thông báo và quay lại menu chính.
   - Tạo `Node` mới, gắn vào sau `tail`, cập nhật `tail` (và `head` nếu danh sách từng rỗng), tăng `n`, in xác nhận với vị trí mới.
5. **Nhánh Chức năng 3 (Chèn khách ưu tiên vào `1` đến `n + 1`):**
   - Nhập mã khách; **kiểm tra định dạng và mã trùng trước**. Nếu lỗi mã thì thông báo và dừng nhánh.
   - Nhập vị trí; kiểm tra số nguyên và `1 <= pos <= n + 1`. Nếu lỗi vị trí thì thông báo kèm giới hạn hiện tại.
   - Chèn node tại đầu (`pos == 1`), giữa, hoặc cuối (`pos == n + 1`), cập nhật `head`/`tail` khi cần và tăng `n`.
6. **Nhánh Chức năng 4 (Hủy suất theo vị trí):**
   - Nếu danh sách rỗng (`n == 0`): thông báo danh sách trống và quay lại menu chính.
   - Nhập vị trí; kiểm tra số nguyên và `1 <= pos <= n`. Nếu sai thì thông báo kèm giới hạn hiện tại.
   - Gỡ node tại vị trí `pos`, cập nhật `head` nếu hủy vị trí `1`, duyệt tới node trước cuối và cập nhật `tail` nếu hủy vị trí `n` (hoặc đặt cả `head = None, tail = None` nếu sau khi hủy danh sách rỗng), giảm `n`.
7. **Nhánh Chức năng 5 (Thoát):** Dừng vòng lặp chương trình. Mọi ngoại lệ/nhập sai đều được xử lý an toàn để không dừng đột ngột.

---

## 3. Sơ đồ con trỏ khi chèn, hủy

Giả sử ban đầu danh sách có 3 node: `head -> [N1] -> [N2] -> [N3] <- tail` (với `[N3].next = None`).

### 3.1. Chèn node mới `[X]` vào vị trí `1` (đầu danh sách)
- **Thao tác:** `[X].next = head` (`N1`), sau đó `head = [X]`.
- **Con trỏ thay đổi:** `[X].next` và `head`. `tail` vẫn trỏ `[N3]`.
- **Trạng thái sau:** `head -> [X] -> [N1] -> [N2] -> [N3] <- tail`.
- *(Bẫy 2 — danh sách rỗng:* `head = [X]`, `tail = [X]`, `[X].next = None`.)

### 3.2. Chèn node mới `[X]` vào giữa (ví dụ vị trí `2`, đứng trước `[N2]`)
- **Thao tác:** Duyệt đến `[N1]`; gán `[X].next = [N1].next` (`[N2]`), rồi gán `[N1].next = [X]`.
- **Con trỏ thay đổi:** `[X].next` và `[N1].next`. Cả `head` (`[N1]`) và `tail` (`[N3]`) không đổi.
- **Trạng thái sau:** `head -> [N1] -> [X] -> [N2] -> [N3] <- tail`.

### 3.3. Chèn node mới `[X]` vào vị trí `n + 1` (cuối danh sách)
- **Thao tác:** Gán `tail.next = [X]` (với `[X].next = None`), rồi gán `tail = [X]`.
- **Con trỏ thay đổi:** `[N3].next` (tức `tail.next` cũ) và `tail`. `head` (`[N1]`) không đổi.
- **Trạng thái sau:** `head -> [N1] -> [N2] -> [N3] -> [X] <- tail`.

### 3.4. Hủy node ở vị trí `n` (cuối danh sách, `n >= 2`)
- **Thao tác:** Duyệt từ `head` đến node sát cuối (`[N2]`); gán `[N2].next = None`, rồi gán `tail = [N2]`.
- **Con trỏ thay đổi:** `[N2].next` và `tail` (từ `[N3]` về `[N2]`). `head` (`[N1]`) không đổi.
- **Trạng thái sau:** `head -> [N1] -> [N2] <- tail` (`[N2].next = None`).
- *(Nếu danh sách chỉ có 1 node và bị hủy:* `head = None`, `tail = None`.)

---

## 4. Số node đi qua và Big-O

Với `n` là số khách hiện tại và `k` là vị trí thao tác (đếm từ `1`):

| Phương thức | Số node đi qua (vị trí k) | Big-O |
| :--- | :--- | :--- |
| `get` (lấy khách tại vị trí `k`) | Đi qua `k` node (từ `head` qua `k - 1` bước `next`, tối đa `n` node) | $O(n)$ (tốt nhất $O(1)$ khi `k = 1`) |
| `insert_at` (chèn tại vị trí `k`) | `1` node nếu `k = 1` hoặc `k = n + 1` (nhờ `head`/`tail`); tối đa `k` node nếu ở giữa | $O(n)$ (chèn đầu hoặc chèn cuối là $O(1)$) |
| `remove_at` (hủy tại vị trí `k`) | `1` node nếu `k = 1`; tối đa `k` node nếu hủy ở giữa hoặc cuối (do danh sách đơn phải tìm node trước `tail`) | $O(n)$ (hủy đầu là $O(1)$, hủy cuối vẫn duyệt tới node sát `tail` nên $O(n)$) |
| `page` (trang 3 khách từ vị trí `k`) | Đi qua tối đa `k + 2` node (tới vị trí `k` và đọc thêm tối đa 2 node kế tiếp, dừng sớm ở cuối) | $O(n)$ |

---

## 5. So với list Python

Khi **chèn ở vị trí đầu (`vị trí 1` / chỉ mục `0`)**:
- **`list` Python:** Lưu phần tử liên tiếp trên mảng động nên khi chèn vào đầu phải **dịch chuyển toàn bộ `n` phần tử hiện có sang phải** một vị trí (và có thể cấp phát/sao chép lại vùng nhớ nếu mảng đầy). Chi phí dịch chuyển tăng tuyến tính theo số lượng phần tử ($O(n)$).
- **Danh sách liên kết đơn có `head`, `tail`:** Không phải dời bất kỳ phần tử nào; chỉ tạo một `Node` mới và cập nhật 2 liên kết (`new_node.next = head`, `head = new_node`), tốn chi phí hằng số ($O(1)$).