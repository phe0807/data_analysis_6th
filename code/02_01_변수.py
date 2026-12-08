# temp 변수에 숫자 25 할당
temp = 25
print("25할당:", temp)  # 25
print("temp 글자 출력:", "temp")  # temp

# temp 변수에 숫자 30 재할당
temp = 30
print("30재할당:", temp)  # 30

# 기존 temp 변수에 숫자 10 더해서 재할당
temp = temp + 10
print("더해서 재할당:", temp)  # 40

# 변수 이름 규칙(영문자, 숫자, 언더바(_)만 사용 가능)
# ! 숫자로 시작 불가
# 2temp = 10
# ! 중간 공백 불가
# te mp =  10
# ! 예약어 변수명으로 사용 불가
# ex) if, for, and ... = 10

# ! 내장 함수 이름 덮어쓰기 절대 금지
# print = "넌 이제 못써"
# print(10) #'str' object is not callable 문자열은 함수처럼 못 부름

# 대소문자 구분 필수
# ex) temp와 Temp는 서로 다른 변수

# 파이썬에서는 snake_case로 변수명을 작성하는 것을 권장
sensor_count = 42  # 값의 의미가 드러나는 좋은 이름 짓기!

# * camelCaseIsGood
# * snake_case_is_good
# * PascalCaseIsGood
# * kebab-case-is-good

# 변수에 다른 변수 할당하는 케이스
a = 10
b = a
a = 99
print(b)  # 10 변수 b는 변수 a를 가리키지 않음

# 한 줄에 여러 변수 선언 가능
x, y, z = 1, 2, 3
print(x, y, z)  # 1 2 3
print(x + y)  # 3

# 변수에 주석 달기
count = 42  # 센서 개수
temp = 25.5  # 설비 온도(섭씨)
is_active = True  # 활성 상태

# 변수를 사용하기 전에 반드시 할당(저장, 정의)하기
# 미할당 시 NameError 발생
print(my_name)  # NameError: name 'my_name' is not defined
# 변수를 만들기 전에 사용한 것, 뒤에 만들어도 에러 발생
