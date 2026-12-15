num = 2021
flag = 0
while num > 0:
    flag += 1
    if (str(flag).count("1") > 0):
        num -= str(flag).count("1")
print(flag)
