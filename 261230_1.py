# 6주차 종합 문제: 야간 자전거대여소 이용프로그램을 작성

import random
r = random.choice(['앞면', '뒷면'])


age = int(input('나이를 입력하세요: '))

if age >= 16:
    print('대여 가능')
    print('보너스 이벤트 진행.')
    if r == '앞면':
        print('당첨! 대여료 무료')
    else:
        print('꽝.. 대여료 1000원')
elif age >=10:
    yn = input('부모님 동반 여부 (o/x): ')
    if yn == 'o':
        print('대여 가능')
    else:
        print('대여 불가능')
else:
    print('대여 불가능')
    
        


