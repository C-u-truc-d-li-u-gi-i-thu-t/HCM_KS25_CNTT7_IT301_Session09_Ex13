# Phân tích và so sánh giải pháp: gợi ý chờ giá giảm

## 1. Phân tích Input / Output

| Hàm | Đầu vào | Kết quả / tác dụng | Trường hợp biên |
|---|---|---|---|
| `wait_days_v1(prices)` | Danh sách giá số, mỗi phần tử là giá của một ngày | Trả về list cùng độ dài; phần tử `i` là khoảng cách tới ngày gần nhất phía sau có giá thấp hơn nghiêm ngặt, hoặc `0` nếu không có | `[]` → `[]`; `[7]` → `[0]`; các giá bằng nhau không được coi là giảm |
| `wait_days_v2(prices)` | Cùng kiểu đầu vào với v1 | Trả về cùng kết quả như v1 bằng cách dùng stack chỉ số | Tăng dần → toàn số 0; giảm dần → 1 cho mỗi ngày trừ ngày cuối; không sửa list đầu vào |
| `wait_message(prices, day)` | List giá và số nguyên `day` đếm từ 1 | Trả thông báo cho ngày đó; dùng kết quả v2 để tìm giá thấp hơn gần nhất | `day < 1` hoặc `day > len(prices)` → `"Ngày không hợp lệ."`; với list rỗng mọi ngày đều không hợp lệ |
| `money(amount)` | Số tiền | Chuỗi có dấu chấm ngăn cách hàng nghìn, ví dụ `135000` → `"135.000"` | Hàm hỗ trợ định dạng, không thay đổi dữ liệu |

Giá bằng nhau không đáp ứng điều kiện “thấp hơn hẳn”. Trong v2, điều kiện loại khỏi stack là `prices[stack[-1]] >= prices[i]`, nhờ vậy các giá bằng nhau cũng bị bỏ khỏi ứng viên.

## 2. Hai giải pháp

### Giải pháp 1 — Dò lần lượt các ngày phía sau (`wait_days_v1`)

Với mỗi ngày, duyệt từng ngày kế tiếp cho đến khi tìm thấy giá thấp hơn đầu tiên. Đây là cách trực tiếp, dễ đọc và dễ kiểm tra, nhưng với dãy tăng dần không tìm thấy giá thấp hơn nên phải dò hết phần còn lại cho mọi ngày.

Mã giả:

```text
result = danh sách n số 0
với mỗi i từ 0 tới n - 1:
    với mỗi j từ i + 1 tới n - 1:
        tăng bộ đếm phép so sánh
        nếu prices[j] < prices[i]:
            result[i] = j - i
            dừng vòng lặp j
trả result
```

Minh họa với giá `[129, 125, 135, 140, 119, 119, 139, 99]` (đơn vị nghìn đồng): ngày 1 gặp 125 ngay ngày 2 nên chờ 1; ngày 2 bỏ qua 135 và 140, gặp 119 ngày 5 nên chờ 3; ngày 3 gặp 119 ngày 5 nên chờ 2. Tiếp tục như vậy thu được `[1, 3, 2, 1, 3, 2, 1, 0]`.

### Giải pháp 2 — Stack đơn điệu các chỉ số (`wait_days_v2`)

Duyệt giá từ ngày cuối về ngày đầu. Stack giữ các chỉ số có thể là câu trả lời; trước khi dùng đỉnh stack, loại các ngày có giá bằng hoặc cao hơn giá ngày hiện tại vì chúng không thể là ngày giảm gần nhất cho ngày hiện tại hay những ngày sớm hơn. Sau khi loại xong, đỉnh stack (nếu còn) là ngày gần nhất có giá thấp hơn.

Mã giả:

```text
result = danh sách n số 0
stack = rỗng
với i từ n - 1 về 0:
    trong khi stack không rỗng và prices[stack cuối] >= prices[i]:
        tăng bộ đếm so sánh giá
        bỏ stack cuối
    nếu stack không rỗng:
        tăng bộ đếm so sánh giá
        result[i] = stack cuối - i
    thêm i vào stack
trả result
```

Với ví dụ trên, ngày 8 (giá 99) chưa có ngày sau nên kết quả 0. Khi xử lý ngày 7 (139), ngày 8 là ứng viên và kết quả là 1. Khi tới ngày 6 (119), ngày 7 bị loại vì 139 không thấp hơn 119; ngày 8 còn lại nên kết quả là 2. Tiếp tục quét ngược cho ra cùng list `[1, 3, 2, 1, 3, 2, 1, 0]`.

## 3. Chạy tay trên ví dụ

### v1 — Dò phía sau

Mỗi hàng là một ngày bắt đầu; các giá được ghi là những giá đã so sánh cho đến khi tìm được giá thấp hơn hoặc hết lịch sử. Số so sánh tổng cộng là 12.

| Ngày | Giá | Các giá phía sau được so sánh | Kết quả (số ngày chờ) |
|---:|---:|---|---:|
| 1 | 129 | 125 (thấp hơn) | 1 |
| 2 | 125 | 135, 140, 119 (thấp hơn) | 3 |
| 3 | 135 | 140, 119 (thấp hơn) | 2 |
| 4 | 140 | 119 (thấp hơn) | 1 |
| 5 | 119 | 119, 139, 99 (thấp hơn) | 3 |
| 6 | 119 | 139, 99 (thấp hơn) | 2 |
| 7 | 139 | 99 (thấp hơn) | 1 |
| 8 | 99 | Không có ngày phía sau | 0 |

### v2 — Stack chỉ số, duyệt từ ngày 8 về ngày 1

Trong bảng, stack hiển thị từ đáy đến đỉnh bằng cặp `ngày:giá`; đỉnh nằm bên phải. “So sánh giá” đếm phép so sánh giữa hai mức giá, không tính kiểm tra stack rỗng.

| Ngày đang xử lý | Thao tác chính | Stack sau xử lý (đáy → đỉnh) | Kết quả ngày đó | So sánh giá |
|---:|---|---|---:|---:|
| 8: 99 | Thêm ngày 8 | `[8:99]` | 0 | 0 |
| 7: 139 | 99 < 139, dùng ngày 8; thêm ngày 7 | `[8:99, 7:139]` | 1 | 1 |
| 6: 119 | Bỏ 7:139; giữ 8:99; thêm ngày 6 | `[8:99, 6:119]` | 2 | 2 |
| 5: 119 | Bỏ 6:119 vì bằng; giữ 8:99; thêm ngày 5 | `[8:99, 5:119]` | 3 | 2 |
| 4: 140 | 5:119 thấp hơn; thêm ngày 4 | `[8:99, 5:119, 4:140]` | 1 | 1 |
| 3: 135 | Bỏ 4:140; 5:119 thấp hơn; thêm ngày 3 | `[8:99, 5:119, 3:135]` | 2 | 2 |
| 2: 125 | Bỏ 3:135; 5:119 thấp hơn; thêm ngày 2 | `[8:99, 5:119, 2:125]` | 3 | 2 |
| 1: 129 | 2:125 thấp hơn; thêm ngày 1 | `[8:99, 5:119, 2:125, 1:129]` | 1 | 1 |

Tổng cộng v2 thực hiện 11 so sánh giá trên ví dụ này. Mỗi chỉ số được thêm vào stack một lần và bị lấy ra tối đa một lần.

## 4. Đo thời gian bằng `timeit`

Đo trên dãy giá tăng dần `prices = list(range(n))`, là trường hợp xấu của v1 vì mọi ngày phải dò đến cuối mà không tìm được giá thấp hơn. Mỗi số đo chạy một lần (`number=1`); đây là số đo tham khảo trên máy hiện tại, thời gian thực tế có thể thay đổi theo tải máy.

- Python: 3.12.4, 64-bit (MSC v.1940 / AMD64).
- Máy: Windows 11 x64; CPU được Python báo là `AuthenticAMD`, Family 25 Model 68.
- Bộ đếm phép so sánh giá cho dãy tăng: v1 là `n × (n − 1) / 2`; v2 là `n − 1` (mỗi phần tử lớn hơn kế tiếp bị loại một lần khi quét ngược).

Để đếm phép so sánh giá bằng biến đếm khi chạy, tăng `comparisons` ngay trước mỗi phép so sánh giữa hai giá. Với v1, đặt `comparisons += 1` trong vòng lặp `j`, trước `if prices[j] < prices[i]`. Với v2, tách điều kiện `while` để chỉ tăng biến đếm khi stack còn phần tử:

```python
comparisons = 0
while stack:
    comparisons += 1
    if prices[stack[-1]] < prices[i]:
        break
    stack.pop()
```

Phần còn lại của v2 dùng đỉnh stack còn lại (nếu có) làm ngày giảm gần nhất. Đếm theo cách này cho dãy tăng thu được đúng các số trong cột “So sánh giá”.

| Số mốc n | So sánh giá v1 | Thời gian v1 (giây) | So sánh giá v2 | Thời gian v2 (giây) |
|---:|---:|---:|---:|---:|
| 5.000 | 12.497.500 | 0,467950 | 4.999 | 0,000560 |
| 10.000 | 49.995.000 | 1,921472 | 9.999 | 0,001587 |
| 20.000 | 199.990.000 | 7,406184 | 19.999 | 0,002056 |

V1 tăng gần theo bình phương kích thước đầu vào. V2 tăng gần tuyến tính; chênh lệch thời gian lớn dần khi lịch sử giá dài hơn.

## 5. So sánh và lựa chọn

| Tiêu chí | v1: dò từng ngày sau | v2: stack đơn điệu |
|---|---|---|
| Thời gian (Big-O) | Tốt nhất `O(n)`, xấu nhất `O(n²)` | `O(n)` tổng thể; mỗi chỉ số vào/ra stack tối đa một lần |
| Bộ nhớ phụ (Big-O) | `O(n)` cho list kết quả; ngoài kết quả dùng `O(1)` | `O(n)` cho kết quả và stack |
| Kết quả đo | 0,467950 s / 1,921472 s / 7,406184 s với n = 5k / 10k / 20k | 0,000560 s / 0,001587 s / 0,002056 s với cùng n |
| Dễ đọc, bảo trì | Rất trực quan; dễ xác nhận bằng tay | Cần hiểu vì sao bỏ giá `>=` khỏi stack; vẫn có thể giải thích theo bất biến stack |
| Phù hợp bối cảnh | Phù hợp dữ liệu nhỏ, làm đối chứng; không phù hợp lịch sử 200.000 mốc | Phù hợp xử lý hàng loạt và lịch sử dài; thời gian tuyến tính |

`wait_message` dùng v2. Hàm này được gọi để phục vụ sản phẩm có thể có tới 200.000 mốc giá; v1 có trường hợp xấu `O(n²)`, trong khi v2 tính toàn bộ lịch sử trong `O(n)`. V1 vẫn hữu ích làm lời giải đối chiếu độc lập trên dữ liệu nhỏ.

## 6. Bẫy dữ liệu và kết quả kiểm tra

| Trường hợp | Kết quả mong đợi | Kết quả kiểm tra |
|---|---|---|
| Giá bằng nhau `[5, 5, 5]` | `[0, 0, 0]` | Đạt |
| Hai giá bằng nhau rồi giảm `[5, 5, 4]` | `[2, 1, 0]` | Đạt |
| Giá tăng `[1, 2, 3, 4]` | `[0, 0, 0, 0]` | Đạt |
| Giá giảm `[4, 3, 2, 1]` | `[1, 1, 1, 0]` | Đạt |
| Rỗng và một ngày `[]`, `[7]` | `[]`, `[0]` | Đạt |
| Ngày 0 hoặc vượt lịch sử | `"Ngày không hợp lệ."` | Đạt |
| Lịch sử 200.000 mốc | Trả thông báo dưới 1 giây theo test | Đạt |

Kết quả chạy `pytest -q`: **7 passed**. Kịch bản `python cho_giam_gia.py` in list chờ `[1, 3, 2, 1, 3, 2, 1, 0]`, các thông báo trong README và thông báo cho 200.000 mốc như yêu cầu.
