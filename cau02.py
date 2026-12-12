def sum(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Lỗi: Không thể chia cho 0"
    return a / b
# Nhập hai số a và b
a = float(input("Nhập số a: "))
b = float(input("Nhập số b: "))
print("\nChọn phép tính:")
print("1. Cộng (sum)")
print("2. Trừ (subtract)")
print("3. Nhân (multiply)")
print("4. Chia (divide)")
# Vòng lặp kiểm tra điều kiện nhập n
while True:
    n = int(input("Nhập lựa chọn (1 - 4): "))
    if 1 <= n <= 4:
        break
    else:
        print("không tồn tại phép tính")
# Thực hiện phép tính theo lựa chọn
if n == 1:
    print("Kết quả:", sum(a, b))
elif n == 2:
    print("Kết quả:", subtract(a, b))
elif n == 3:
    print("Kết quả:", multiply(a, b))
elif n == 4:
    print("Kết quả:", divide(a, b))