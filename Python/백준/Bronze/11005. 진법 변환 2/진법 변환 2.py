N, B = input().split()
N, B = int(N), int(B)
alpha = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

answer = ""
while N > 0:
    if N % B < B:
        answer += alpha[N % B]
        N //= B

print(answer[::-1])