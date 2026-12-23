n = int(input("n*n*n에서 n의 값 입력: "))

num = n*n*n
num_area = 6 * num
sticker_area = n * n * 6
hide_num_area = num_area - sticker_area


print(f"{n}*{n}*{n} 로 구성된 큐브의 전체 개수는 {num}개 입니다.")
print(f"{n}*{n}*{n} 로 구성된 큐브의 전체 조각의 면수는 {num_area}개 입니다.")
print(f"{n}*{n}*{n} 로 구성된 큐브의 숨겨진 조각의 면수는 {hide_num_area}개 입니다.")
print(f"{n}*{n}*{n} 로 구성된 큐브의 보이는 면에 스티커를 붙이기 위한 스티커 개수는 {sticker_area}개 입니다.")



