import requests
import json
from requests.exceptions import JSONDecodeError, Timeout, ConnectionError

url = "https://kdtx-test.itheima.net/api/captchaImage"
headers = {
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0",
}
response = requests.get(url=url, headers=headers)
data = {}
if response.status_code == 200:
    res_dict = response.json()
    print(res_dict)
    if res_dict.get("code") == 200:
        data["uuid"] = res_dict.get("uuid")
else:
    print("失败", response.status_code)
LOG_url = "https://kdtx-test.itheima.net/api/login"
login_data = {
    "username": "admin",
    "password": "HM_2023_test",
    "code": "2",
    "uuid": data["uuid"]
}
# try:
#     login_response = requests.post(url=LOG_url, json=login_data, timeout=5)
#     print("HTTP状态码:", login_response.status_code)
#     login_dict1 = login_response.json()
#     if login_dict1.get("code") == 200:
#         data["token"] = login_dict1.get("token")
#         print("登录成功，数据已保存")
#     else:
#         print(f"业务逻辑失败，错误码: {login_dict1.get('code')}, 提示信息: {login_dict1.get('msg')}")
# except JSONDecodeError:
#     print(" 解析失败！服务器返回的不是 JSON 格式。")
#     print("服务器的原始回答是:\n", login_response.text)
# except Timeout:
#     print(" 请求超时！服务器没反应，检查网络或服务是否挂了。")
# except ConnectionError:
#     print(" 连接失败！可能是域名写错了，或者测试环境没连上。")
# except Exception as e:
#     print(f" 发生未知错误: {e}")



login_response = requests.post(url=LOG_url, json=login_data, headers=headerss)
code1 = login_response.status_code
print(code1)
login_dict1 = login_response.json()
if login_dict1.get("code") == 200:
    data["token"] = login_dict1.get["token"]
    print("登录成功，token 已保存")
else:
    print("登录失败:", login_dict1.get("code"), login_dict1.get("msg"))
headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0",
        "Content-Type": "application/json",
        "Authorization": data.get("token", ""),
    }
with open("./ml.txt", "w+", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)
print("-" * 35)
print("查询课程列表接口")

# 新增课程
new_url = "https://kdtx-test.itheima.net/api/clues/course"
body2 = {
    "name": "删除它133",
    "subject": "6",
    "price": 899,
    "applicablePerson": "2",
    "info": "测试开发提升课"}

new_response = requests.post(url=new_url, json=body2, headers=headerss, timeout=10)
if new_response.status_code == 200:
    pass

# lookurl="https://kdtx-test.itheima.net/api/clues/course/list"
#

# response_list=requests.get(url=lookurl,headers=headers,timeout=10)
# a=""
# try:
#     if response.status_code == 200:
#         dictrep = response_list.json()
#         codelook=dictrep.get('code')
#         print("状态码",codelook)
#         lists1=dictrep.get("rows")
#         for i in lists1:
#             name=i.get('name')
#
#             print(name)
# except Exception as e:
#     print("未知错误",e)
