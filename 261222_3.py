a = float(input("첫 번째 값: "))
b = float(input("두 번째 값: "))
c = float(input("세 번째 값: "))


square_area = a ** 2
rectangle_area = a * b
triangle_area = b * c / 2

print(f"Square의 한 변의 길이는 {a}이고, 넓이는 {square_area}")
print(f"Rectangle의 가로는 {a}, 세로는 {b}이고, 넓이는 {rectangle_area}")
print(f"Triangle의 밑변은 {b}, 높이는 {c}이고, 넓이는 {triangle_area}")


