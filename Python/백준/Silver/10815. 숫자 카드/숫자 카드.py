import sys
input = sys.stdin.readline

N = int(input())
card_lst = set(map(int, input().split()))
M = int(input())
num_lst = list(map(int, input().split()))

for i in num_lst:
    if i in card_lst:
        print(1, end=" ")
    else:
        print(0, end=" ")