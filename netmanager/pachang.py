import requests

def url_request():
    requests_url= input("请输入你要请求的网址")
    response = requests.get(requests_url,timeout=60)
    print(f"{response.status_code}\n正文：\n{response.text}")

while True:
    url_request()
