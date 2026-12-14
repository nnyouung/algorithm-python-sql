N, M = input().split()
N, M = int(N), int(M)

S_set = set()
for i in range(N):
    S_set.add(input())

word_lst = []
for i in range(M):
    word_lst.append(input())

cnt = 0
for i in word_lst:
    if i in S_set:
        cnt += 1
print(cnt)