# import pytest
# from test_2.inits import Apiclient
# from data.login_data import LOGIN_TEST_DATA_JSON
#
#
#
# class TestLoginData:
#     CORRECT_CAPTCHA = "2"
#
#     @pytest.fixture(scope="function")
#     def login_client(self):
#         login_client = Apiclient()
#         yield login_client
#         login_client.close()
#
#
#     def test_login_data_driven(self, login_client,captcha_client,test_case):
#         test_id = test_case["id"]  # 用例编号，如 TC_LOGIN_001
#         description = test_case["description"]  # 用例描述
#         username = test_case["username"]  # 用户名
#         password = test_case["password"]  # 密码
#         code_type = test_case["code_type"]  # 验证码类型："correct" / "wrong"
#         expected_code = test_case["expected_code"]  # 期望的业务码：200=成功 / 500=失败
#         # expected_msg 用 get() 而不是 []，因为有些用例可能没写这个字段，用 get 不会报错（返回 None）
#         expected_msg = test_case.get("expected_msg")
#         # check_token 同理用 get()，并给默认值 False（不校验 token）
#         check_token = test_case.get("check_token", False)
#
#         # ---- 第 2 步：准备「真实」的请求参数 ----
#         # code_type 只是一个标记（"correct"/"wrong"），要转成真正的验证码：
#         #   标记为 correct → 用正确验证码 CORRECT_CAPTCHA（即 "2"）
#         #   否则（wrong） → 用错误验证码 "9999"
#         code = self.CORRECT_CAPTCHA if code_type == "correct" else "9999"
#
#         # uuid 不在测试数据里，而是来自验证码夹具（每个用例重新获取一个）
#         uuid = captcha_client["uuid"]
#
#
#         # ---- 第 3 步：执行 ----
#         print(f"\n执行用例：{test_id} - {description}")  # 打印当前执行哪条用例，方便观察
#         # 用「关键字参数」调用 login，好处是名字清晰、参数顺序可以随意调换
#         response = login_client.login(
#             username=username,
#             password=password,
#             uuid=uuid,
#             code=code,
#
#         )
#
#         # ---- 第 4 步：断言（校验结果是否符合预期）----
#         assert response.status_code == 200  # 1) HTTP 状态码必须是 200
#         data = response.json()  # 把响应体解析成字典
#
#         # 2) 业务码要和期望一致。
#         #    行尾的反斜杠 \ 表示「这行还没写完，换行继续」，让长语句读起来更清楚。
#         assert data["code"] == expected_code, \
#             f"用例{test_id}失败：期望 code={expected_code}，实际 code={data['code']}"
#
#         # 3) 如果数据里写了期望提示信息，就校验提示信息；没写则跳过（比如有些用例不关心 msg）
#         if expected_msg:
#             assert data["msg"] == expected_msg, \
#                 f"用例{test_id}失败：期望 msg={expected_msg}，实际 msg={data['msg']}"
#
#         # 4) 只有成功用例才校验 token（失败用例的返回里根本没有 token）
#         if check_token:
#             assert "token" in data  # token 字段必须存在
#             assert data["token"] is not None and data["token"] != ""  # token 不能为空
#             print(f"token:{data['token'][:30]}...")  # 打印 token 前 30 个字符
#
#         print(f"用例{test_id}通过！")
import pytest

from data.login_data import LOGIN_TEST_DATA_JSON
from api.inits import Apiclient


class TestLoginData:
    CORRECT_CAPTCHA = "2"

    # 夹具1：准备客户端
    @pytest.fixture(scope="function")
    def login_client(self):
        client = Apiclient()
        yield client
        client.close()

    # 【关键修复】夹具2：获取验证码 uuid
    @pytest.fixture(scope="function")
    def captcha_client(self, login_client):
        # 调用登录客户端去获取验证码
        response = login_client.get_captcha()
        assert response.status_code == 200
        data = response.json()
        # 返回一个字典，包含 uuid
        return {"uuid": data["uuid"]}

    @pytest.mark.parametrize("test_case", LOGIN_TEST_DATA_JSON)
    def test_login_data_driven(self, login_client, captcha_client, test_case):
        test_id = test_case["id"]
        description = test_case["description"]
        username = test_case["username"]
        password = test_case["password"]
        code_type = test_case["code_type"]
        expected_code = test_case["expected_code"]
        expected_msg = test_case.get("expected_msg")
        check_token = test_case.get("check_token", False)

        # 处理验证码
        code = self.CORRECT_CAPTCHA if code_type == "correct" else "9999"

        # 从 captcha_client 夹具里取 uuid
        uuid = captcha_client["uuid"]

        print(f"\n执行用例：{test_id} - {description}")

        # 调用登录接口
        response = login_client.login(
            username=username,
            password=password,
            uuid=uuid,
            code=code
        )

        # 断言
        assert response.status_code == 200
        data = response.json()

        assert data["code"] == expected_code, \
            f"用例{test_id}失败：期望 code={expected_code}，实际 code={data['code']}"

        if expected_msg:
            assert data["msg"] == expected_msg, \
                f"用例{test_id}失败：期望 msg={expected_msg}，实际 msg={data['msg']}"

        if check_token:
            assert "token" in data
            assert data["token"] is not None and data["token"] != ""
            print(f"token:{data['token'][:30]}...")

        print(f"用例{test_id}通过！")
#
#
#
#
