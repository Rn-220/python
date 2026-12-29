def is_even():
    num = int(input("请输入数字"))
    if num % 2 == 0:
        return True
    else:
        return False
def main():
    while True:
        if is_even() == False:
            print("这个数字是奇数")
        else:
            print("这个数字是偶数")

if __name__ == "__main__":
    try:
        main()
    except Exception as message:
        print(message,"退出")
        exit(1)
