#!/usr/bin/python

import math as m

def AgeInput():
    try:
        LatestAge = int(input("请输入您的预期年龄:"))
        NowAge = int(input("请输入您的当前年龄:"))
        return LatestAge,NowAge
    except Exception as message:
        print(f"{message},请输入数字")
        return 100,0

def main():
    LatestAge,NowAge = AgeInput()
    while LatestAge == 100 and NowAge == 0:
        LatestAge,NowAge = AgeInput()
    print(m.log(NowAge/4)/m.log(LatestAge/4)*100,"%",sep="")

if __name__ == "__main__":
    main()
