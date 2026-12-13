import pytest
from api.inits import Apiclient

import time


@pytest.fixture(scope="function")
def client():
    client = Apiclient()
    yield client
    client.close()


@pytest.fixture(scope="function")
def captcha_info(client):
    """获取验证码信息（uuid + 验证码答案）。"""
    # 注意：参数 client 依赖「夹具1」，pytest 会先把 client 准备好，再传进来
    response = client.get_captcha()  # 调用「获取验证码」接口
    assert response.status_code == 200  # 先确认接口调用成功（HTTP 200）
    data = response.json()  # 把响应体（JSON 字符串）解析成字典

    # 返回验证码信息：
    #   code : 验证码答案，测试环境固定是 "2"
    #   uuid : 验证码唯一标识（登录时要一起提交）
    # 注意：接口返回的 data["code"] 是「业务状态码」200，不是验证码答案，别混用。
    return {
        "code": "2",
        "uuid": data["uuid"],
    }


# ==================== 夹具3：已登录的客户端 ====================
@pytest.fixture(scope="function")
def logged_in_client(client, captcha_info):
    """自动完成「拿验证码 → 登录」，返回一个已经登录好的客户端。"""
    code = captcha_info["code"]  # 验证码答案
    uuid = captcha_info["uuid"]  # 验证码唯一标识

    # 登录（用系统内置的 admin 账号）
    response = client.login("admin", "HM_2023_test", code, uuid)
    assert response.status_code == 200  # 1) HTTP 层成功
    data = response.json()
    # 2) 业务层成功；失败时断言会报错，并显示服务器返回的原因
    assert data["code"] == 200, f"登陆失败：{data.get('msg')}"

    # 把登录返回的 token 存到客户端，后续请求会自动带上登录态
    client.set_token(data["token"])
    print(f"\n自动登陆成功，token:{client.token[:30]}...")  # 打印 token 前 30 个字符

    return client  # 返回已登录的客户端


@pytest.fixture(scope="function")
def created_course_id(logged_in_client):
    course_name = f"测试课程_{int(time.time())}"
    response = logged_in_client.add_course(
        name=course_name,
        subject="6",  # 学科编号
        price=888,  # 价格
        applicable_person="2",  # 适用人群
        info="由fixture创建的测试课程"  # 课
    )
    assert response.status_code == 200
    data = response.json()
    assert data["code"] == 200, f"创建课程失败{data.get('msg')}"
    list_response = logged_in_client.get_course_list(name=course_name)
    list_data = list_response.json()
    rows =list_data.get("rows") or []
    matched = [r for r in rows if r.get("name") == course_name]
    if matched:
        course_id = matched[0].get("id")
        print(f"创建课程成功，课程ID: {course_id}")
        return course_id
    pytest.fail(f"无法获取创建课程ID，接口返回：{list_data}")
