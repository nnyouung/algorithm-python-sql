N, M = input().split()
N, M = int(N), int(M)

hear_set = set()
for i in range(N):
    hear_set.add(input())

hear_see_lst = list()
for i in range(M):
    tmp = input()
    if tmp in hear_set:
        hear_see_lst.append(tmp)

hear_see_lst.sort()
print(len(hear_see_lst))
print(*hear_see_lst, sep="\n")

