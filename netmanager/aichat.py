import math
import requests

def view_page(): 
    url = input("请输入网址")    
    response = requests.get(url=url)
    return response

def main(): 
    print(view_page().status_code)

if __name__ == '__main__':
    main()
