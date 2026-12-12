N = int(input())

five = N // 5
three = 0
remain = N - five * 5

while five >= 0:
    if remain % 3 == 0:
        three = remain // 3
        print(five + three)
        break
    else:
        five -= 1
        remain = N - five * 5
else:
    print(-1)
