from numba import njit
import random

@njit
def candy_sum(arr):
    total = 0
    for i in range(len(arr)):
        total += arr[i]
    return total

@njit
def candy_len(arr):
    return len(arr)

def candy_sort(arr):
    return sorted(arr)

def candy_rand():
    return random.random()

def 실행하기(코드):
    코드 = 코드.strip()

    if 코드.startswith("출력"):
        내용 = 코드[3:].strip("()\" ")
        print(내용)

    elif 코드.startswith("입력"):
        메시지 = 코드[3:].strip("()\" ")
        값 = input(메시지 + " > ")
        print("입력값:", 값)

    elif 코드.startswith("반복"):
        try:
            횟수, 본문 = 코드[3:].split("){")
            횟수 = int(횟수.strip("() "))
            본문 = 본문.strip("} \n")
            for _ in range(횟수):
                실행하기(본문)
        except:
            print("반복 문법 오류")

    elif 코드.startswith("조건"):
        try:
            조건식, 본문 = 코드[3:].split("){")
            조건식 = 조건식.strip("() ")
            본문 = 본문.strip("} \n")
            if eval(조건식):
                실행하기(본문)
        except:
            print("조건 문법 오류")

    elif 코드.startswith("합계"):
        try:
            값 = [int(x) for x in 코드[3:].strip("()[] ").split(",")]
            print("합계:", candy_sum(값))
        except:
            print("합계 문법 오류")

    elif 코드.startswith("길이"):
        try:
            값 = [int(x) for x in 코드[3:].strip("()[] ").split(",")]
            print("길이:", candy_len(값))
        except:
            print("길이 문법 오류")

    elif 코드.startswith("정렬"):
        try:
            값 = [int(x) for x in 코드[3:].strip("()[] ").split(",")]
            print("정렬:", candy_sort(값))
        except:
            print("정렬 문법 오류")

    elif 코드.startswith("랜덤"):
        print("랜덤값:", candy_rand())

def main(파일경로):
    try:
        with open(파일경로, "r", encoding="utf-8") as f:
            줄들 = f.readlines()
        for 줄 in 줄들:
            실행하기(줄)
    except FileNotFoundError:
        print("파일을 찾을 수 없습니다:", 파일경로)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("사용법: python 실행하기.py sample.can")
    else:
        main(sys.argv[1])
