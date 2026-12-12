N, M = input().split()
N, M = int(N), int(M)

chess_lst = []
for i in range(N):
    tmp = input()
    chess_lst.append(tmp)

min_cnt = 64
for i in range(N-7):
    for j in range(M-7):
        cnt = 0
        for r in range(8):
            for c in range(8):
                expected = 'B' if (r+c) % 2 == 0 else 'W'
                if chess_lst[i+r][j+c] != expected:
                    cnt += 1
        min_cnt = min(min_cnt, cnt, 64-cnt)

print(min_cnt)