N, M = input().split()
N, M = int(N), int(M)

pokemon_dic = {}
for i in range(N):
    tmp = input()
    pokemon_dic[i+1] = tmp
    pokemon_dic[tmp] = i+1

for i in range(M):
    tmp = input()
    if tmp.isdigit():
        print(pokemon_dic[int(tmp)])
    else:
        print(pokemon_dic[tmp])