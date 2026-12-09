N = int(input())
cnt = 0

for i in range(N):
    word = input()
    set_word = set(word[0])
    for i in range(1, len(word)):
        if word[i-1] != word[i]:
            if word[i] not in set_word:
                set_word.add(word[i])
            else:
                break
    else:
        cnt += 1

print(cnt)