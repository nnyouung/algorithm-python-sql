X = int(input())

line = 1  # 대각선 번호
line_last_num = 1  # 대각선의 마지막 분수 번호

while line_last_num < X:
    line += 1
    line_last_num += line

# 그 라인의 마지막 분수 번호를 기준으로 몇 칸 떨어져 있는지
num = line_last_num - X

if line % 2 == 0:
    a = line - num
    b = 1 + num
else:
    a = 1 + num
    b = line - num

print(f"{a}/{b}")