# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu)     | Kết quả in ra khi hợp lệ                   | Thông báo trong các bẫy                                                                             |
| --------- | ----------------------- | ------------------------------------------ | --------------------------------------------------------------------------------------------------- |
| 1. Xem    | không                   | `1. A -> 2. B -> ...`                      | Rỗng: `Lộ trình trống.`                                                                             |
| 2. Chèn   | vị trí (int), tên (str) | `Đã chèn vào vị trí <i> (dịch <k> điểm).`  | `Vị trí phải là số nguyên`; `Vị trí phải từ 1 đến <n+1>`; `Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| 3. Xóa    | vị trí (int)            | `Đã xóa <tên> (dịch <k> điểm).`            | `Vị trí phải là số nguyên`; `Vị trí phải từ 1 đến <n>` (rỗng: n = 0)                                |
| 4.1 Đảo   | `1`                     | `Đã đảo ngược lộ trình (đổi chỗ <s> lần).` | Rỗng, 1 điểm: s = 0                                                                                 |
| 4.2 Xoay  | `2`, k (int)            | `Đã bắt đầu từ <tên> (đổi chỗ <s> lần).`   | `Vị trí phải là số nguyên`; `Vị trí phải từ 1 đến <n>`; k = 1: giữ nguyên                           |
| 5. Thoát  | `5`                     | `Tạm biệt!`                                |                                                                                                     |
| Menu sai  | str khác                |                                            | `Lựa chọn không hợp lệ`                                                                             |

Các thông báo lỗi đều có `Lỗi: ` ở đầu.

## 2. Luồng chương trình

1. Tạo `route = make_route()`.
2. Lặp: in menu, đọc lựa chọn.
3. 1-4: đọc dữ liệu, gọi hàm; `ValueError` thì in `Lỗi: ...`.
4. 5: thoát.

## 3. Số điểm phải dịch

n là số điểm trước khi thao tác, i là vị trí ở giữa.

| Thao tác | Vị trí 1 | Giữa                   | Cuối          | Big-O             |
| -------- | -------- | ---------------------- | ------------- | ----------------- |
| Chèn     | n        | n − i + 1 (khoảng n/2) | 0 (i = n + 1) | O(n), ở cuối O(1) |
| Xóa      | n − 1    | n − i (khoảng n/2)     | 0 (i = n)     | O(n), ở cuối O(1) |

## 4. Xoay bằng ba lần đảo (k = 3)

Ban đầu: Kho Q1, Bến Thành, Đức Bà, Landmark, Thảo Điền.

| Bước         | Lộ trình sau bước                              |
| ------------ | ---------------------------------------------- |
| Đảo đoạn đầu | Bến Thành, Kho Q1, Đức Bà, Landmark, Thảo Điền |
| Đảo đoạn sau | Bến Thành, Kho Q1, Thảo Điền, Landmark, Đức Bà |
| Đảo cả list  | Đức Bà, Landmark, Thảo Điền, Kho Q1, Bến Thành |

**Vì sao đúng:** gọi đoạn đầu là A, đoạn sau là B. Đảo từng đoạn được A' B'. Đảo cả list thì hai đoạn đổi chỗ cho nhau và mỗi đoạn trở lại đúng thứ tự: B A.

**Số lần đổi chỗ:** (k−1)//2 + (n−k+1)//2 + n//2, không quá n. Với n = 5, k = 3 là 1 + 1 + 2 = 4.

**Bộ nhớ phụ:** ba lần đảo tốn O(1); cắt lát `route[k-1:] + route[:k-1]` tạo list mới, tốn O(n).
