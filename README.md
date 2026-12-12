# 🧮 Python Calculation Algorithms (Thuật Toán Tính Toán Bằng Python)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

Dự án tổng hợp và cài đặt các **thuật toán tính toán từ cơ bản đến nâng cao** bằng ngôn ngữ Python. Kho lưu trữ này được xây dựng nhằm mục đích học tập, luyện tập tư duy lập trình, tối ưu hóa độ phức tạp thuật toán và làm tài liệu tham khảo nhanh.

---

## 📋 Mục lục

- [Tính năng & Danh sách thuật toán](#-tính-năng--danh-sách-thuật-toán)
- [Cấu trúc thư mục](#-cấu-trúc-thư-mục)
- [Yêu cầu hệ thống](#-yêu-cầu-hệ-thống)
- [Hướng dẫn cài đặt & sử dụng](#-hướng-dẫn-cài-đặt--sử-dụng)
- [Ví dụ minh họa](#-ví-dụ-minh-họa)
- [Đóng góp](#-đóng-góp)
- [Giấy phép](#-giấy-phép)

---

## 🚀 Tính năng & Danh sách thuật toán

### 1. Số học cơ bản (`basic_math/`)
* **Kiểm tra số nguyên tố:** Tối ưu bằng cách duyệt đến $\sqrt{n}$ và Sàng Eratosthenes.
* **Ước chung lớn nhất (UCLN) & Bội chung nhỏ nhất (BCNN):** Sử dụng thuật toán Euclid.
* **Dãy Fibonacci:** Cài đặt bằng vòng lặp, đệ quy và quy hoạch động (Memoization).
* **Tính giai thừa & Tổ hợp:** Tính $n!$ và $C(n, k)$.

### 2. Giải phương trình & Đại số (`algebra/`)
* Giải phương trình bậc nhất ($ax + b = 0$) và bậc hai ($ax^2 + bx + c = 0$).
* Chuyển đổi hệ cơ số (Nhị phân, Thập phân, Thập lục phân).
* Các phép toán trên ma trận (Cộng, trừ, nhân ma trận).

### 3. Thuật toán sắp xếp & tìm kiếm (`sorting_searching/`)
* **Tìm kiếm:** Tìm kiếm tuyến tính (Linear Search), Tìm kiếm nhị phân (Binary Search).
* **Sắp xếp:** Bubble Sort, Insertion Sort, Merge Sort, Quick Sort.

### 4. Thống kê cơ bản (`statistics/`)
* Tính giá trị trung bình (Mean), trung vị (Median), mốt (Mode) và độ lệch chuẩn (Standard Deviation).

---

## 📂 Cấu trúc thư mục

```text
python-calculation-algorithms/
│
├── basic_math/
│   ├── prime.py              # Kiểm tra & sàng số nguyên tố
│   ├── gcd_lcm.py            # Thuật toán Euclid tìm UCLN, BCNN
│   └── fibonacci.py          # Các cách tính dãy Fibonacci
│
├── algebra/
│   ├── equations.py          # Giải phương trình bậc 1, bậc 2
│   └── matrix_ops.py         # Các phép toán ma trận
│
├── sorting_searching/
│   ├── binary_search.py      # Tìm kiếm nhị phân
│   └── quick_sort.py         # Sắp xếp nhanh
│
├── main.py                   # File chạy menu tổng hợp
└── README.md                 # Tài liệu dự án
