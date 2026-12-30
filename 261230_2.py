# 7주차 종합 문제 야구 배팅 연습게임

import random

coin = int(input('시작하려면 500원을 투입하세요: '))

while coin != 500:
    coin = int(input('500원을 다시 투입하세요: '))
    
hit = 0
homerun = 0

for i in range(5):
    swing = int(input(f'{i + 1}회 스윙 위치(1~9)를 입력하세요: '))
    while not(1<= swing <= 9):
        swing = int(input(f'{i + 1}회 스윙 위치(1~9)를 다시 입력하세요: '))
    
    throw = random.randint(1,9)
    
    if swing == throw:
        print(f'투구 위치는 {throw}이다. 스윙 위치는 {swing}이다.')
        print('홈런입니다')
        homerun += 1
    elif throw - 1 <= swing <= throw + 1:
        print(f'투구 위치는 {throw}이다. 스윙 위치는 {swing}이다.')
        print('안타입니다')
        hit += 1
    else:
        print(f'투구 위치는 {throw}이다. 스윙 위치는 {swing}이다.')
        print('헛스윙입니다.')
    
print(f'게임 종료 안타 개수는 {hit}이다. 홈런 개수는 {homerun}이다..')


    
