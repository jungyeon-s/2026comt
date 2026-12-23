n1 = input("2진수 입력: ")


interger_part = (int(n1[0]) * (2 ** 2)) + (int(n1[1]) * (2 ** 1)) + (int(n1[2]) * (2 ** 0))
float_part = int(n1[4]) * (2 ** -1) + int(n1[5]) * (2 ** -2)

res = interger_part + float_part


print(f"변환된 10진수 : {res}")



