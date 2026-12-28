def is_even():
    num = int(input("请输入数字"))
    if num % 2 == 0:
        return True
    else:
        return False
while True:
    if is_even() == False:
        print("这个数字是奇数")
    else:
        print("这个数字是偶数")
