N = int(input())
lst_num = list(map(int, input().split()))

sort_set_lst = sorted(set(lst_num))

dic = {}
for idx, num in enumerate(sort_set_lst):
    dic[num] = idx

for num in lst_num:
    print(dic[num], end=" ")
