N = int(input())

lst = []
for i in range(N):
    lst.append(list(map(int, input().split())))

lst.sort(key = lambda x: (x[0], x[1]))

for x, y in lst:
    print(x, y)
