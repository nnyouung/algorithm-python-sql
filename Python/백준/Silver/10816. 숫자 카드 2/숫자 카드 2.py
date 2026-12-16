N = int(input())
card_lst = list(map(int, input().split()))

M = int(input())
target_lst = list(map(int, input().split()))
card_dic = {card: 0 for card in target_lst}

for i in range(N):
    if card_lst[i] in card_dic:
        card_dic[card_lst[i]] += 1

print(*(card_dic[card] for card in target_lst))