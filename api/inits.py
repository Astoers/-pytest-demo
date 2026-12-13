import requests


class Apiclient:
    base_url = "https://kdtx-test.itheima.net"

    # 接口环境
    def __init__(self, base_url=None):
        self.session = requests.Session()
        self.headers = {
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0",
            "content-type": "application/json"
        }
        # 设置init函数

    def get_captcha(self):
        url = self.base_url + "/api/captchaImage"
        response = self.session.get(url, headers=self.headers, timeout=10)
        return response

    def login(self, username, password, code, uuid):
        url = self.base_url + "/api/login"
        data = {
            "username": username,
            "password": password,
            "code": code,
            "uuid": uuid
        }

        response = self.session.post(url, json=data, headers=self.headers)
        return response

    def set_token(self, token):
        self.token = token
        self.headers["Authorization"] = f"Bearer {self.token}"

    def add_course(self, name, subject, price, applicable_person, info=""):
        """新增课程（需先登录）。

        参数：
          name             : 课程名称
          subject          : 学科
          price            : 价格
          applicable_person: 适用人群
          info             : 课程介绍（可选，默认空字符串）
        """
        url = self.base_url + "/api/clues/course"  # 新增课程的接口地址
        data = {
            "name": name,
            "subject": subject,
            "price": price,
            "applicablePerson": applicable_person,
            "info": info,
        }
        return self.session.post(url, json=data, headers=self.headers, timeout=10)

    def get_course_list(self, name="", subject="", price="", applicable_person="", info=""):
        """查询课程列表（需先登录）。

        所有参数都是可选的：传了就按条件过滤，不传就查全部。
        """
        url = self.base_url + '/api/clues/course/list'  # 查询列表的接口地址

        # 查询接口用 GET，参数用 params 拼在 URL 后面（而不是像新增那样放 body）
        params = {}
        if name:  # 传了名字，就按名字过滤
            params["name"] = name
        if subject:
            params["subject"] = subject
        if price != "" and price is not None:
            params["price"] = price
        if applicable_person:
            params["applicable_person"] = applicable_person
        if info:
            params["info"] = info

        response = self.session.get(url, params=params, headers=self.headers)
        return response

    def     update_course(self, course_id, name="", subject="", price=None, applicable_person="", info=""):
        """修改课程（需先登录）。

        参数：
          course_id        : 课程 id（必填，指定要修改哪门课）
          name             : 新的课程名称
          subject          : 新的课程学科
          price            : 新的课程价格
          applicable_person: 新的适用人群
          info             : 新的课程介绍
        """
        url = self.base_url + '/api/clues/course'  # 修改课程的接口地址
        data = {
            "id": course_id,
            "name": name,
            "subject": subject,
            "price": price,
            "applicablePerson": applicable_person,
            "info": info,
        }
        # 修改用 PUT 方法，参数放 body（json=）
        response = self.session.put(url, json=data, headers=self.headers)
        return response

    def get_course_by_id(self, course_id):
        """按 id 查询课程详情。"""
        url = self.base_url + f"/api/clues/course/{course_id}"
        response = self.session.get(url, headers=self.headers)
        return response

    def add_contract(self, contract_no, phone, name, subject, course_id, file_name, channel=""):
        """新增合同。"""
        url = self.base_url + "/api/contract"
        data = {
            "contractNo": contract_no,
            "phone": phone,
            "name": name,
            "subject": subject,
            "courseId": course_id,
            "fileName": file_name,
            "channel": channel,
        }
        response = self.session.post(url, json=data, headers=self.headers, timeout=10)
        return response

    def get_contract_list(self, phone=""):
        """按手机号查询合同列表。"""
        url = self.base_url + "/api/contract/list"
        params = {}
        if phone:
            params["phone"] = phone
        response = self.session.get(url, params=params, headers=self.headers, timeout=10)
        return response

    def upload_file(self, file_path):
        """上传文件。"""
        url = self.base_url + "/api/common/upload"

        # 强行把 token 和 user-agent 都带上，哪怕 token 是空的
        headers = {
            "User-Agent": self.headers.get("user-agent", "Mozilla/5.0"),
            "Authorization": self.headers.get("Authorization", "")
        }

        # 打印出来，看看你到底有没有把 Token 发出去！
        print(f"\n🚨 当前上传文件的请求头: {headers}")

        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = self.session.post(url, files=files, headers=headers, timeout=10)

            # 如果还是 405，把服务器返回的 HTML 页面打出来看看！
            if response.status_code == 405:
                print(f"❌ 依然405，服务器原始返回: {response.text}")

        return response

    def delete_course(self, course_id):
        """删除课程（需先登录）。

        参数：
          course_id : 要删除的课程 id
        """
        url = self.base_url + f'/api/clues/course/{course_id}'  # 删除课程的接口地址
        response = self.session.delete(url, headers=self.headers)  # 用 DELETE 方法
        return response

    def close(self):

        """关闭会话，释放连接资源。"""
        self.session.close()
