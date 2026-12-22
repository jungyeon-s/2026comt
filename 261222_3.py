a = float(input("첫 번째 값: "))
b = float(input("두 번째 값: "))
c = float(input("세 번째 값: "))


square_area = a ** 2
rectangle_area = a * b
triangle_area = b * c / 2
parallelogram_area = b * c
trapezoid_area = c * (a+b) / 2
rectangular_box_area = 2 * a * b + 2 * a * c + 2 * b * c
cube_area = 6 * (a ** 2)
if b > a:
    circular_ring_area = 3.141592 * ((b ** 2) - (a ** 2))
else:
    circular_ring_area = 3.141592 * ((a ** 2) - (b ** 2))


print(f"Square의 한 변의 길이는 {a}이고, 넓이는 {square_area}")
print(f"Rectangle의 가로는 {a}, 세로는 {b}이고, 넓이는 {rectangle_area}")
print(f"Triangle의 밑변은 {b}, 높이는 {c}이고, 넓이는 {triangle_area}")
print(f"parallelogram의 밑변은 {b}, 높이는 {c}이고, 넓이는 {parallelogram_area}")
print(f"trapezoid의 윗변은 {a}, 밑변은 {b}, 높이는 {c}이고, 넓이는 {trapezoid_area}")
print(f"rectangular_box의 가로는 {a}, 세로는 {b}, 높이는 {c}이고, 넓이는 {rectangular_box_area}")
print(f"cube의 한 변의 길이는 {a}이고, 넓이는 {cube_area}")
if b > a:
    print(f"circular_ring의 바깥쪽 반지름은 {b}이고, 안쪽 반지름은{a}, 넓이는 {circular_ring_area}")
else:
    print(f"circular_ring의 바깥쪽 반지름은 {a}이고, 안쪽 반지름은{b}, 넓이는 {circular_ring_area}")
    






