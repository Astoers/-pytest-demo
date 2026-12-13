import pytest
import configparser  # 导入ini配置文件解析库，用来读取config.ini
import os  # 导入os库，用来拼接文件路径

config = configparser.ConfigParser()  # 创建配置解析器对象
config_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config", "config.ini")
config.read(config_path, encoding="utf-8")
PASSWORD = config.get("login", "password")
USERNAME = config.get("login", "username")
LOGIN_TEST_DATA_JSON =[
    {
        "id": "TC_LOGIN_001",
        "description": "正确用户名+正确密码+正确验证码 → 登录成功",
        "username": USERNAME,
        "password": PASSWORD,
        "code_type": "correct",
        "expected_code": 200,
        "expected_msg": "操作成功",
        "check_token": True,
    },


    {
        "id": "TC_LOGIN_002",
        "description": "正确用户名+错误密码+正确验证码 → 登录失败",
        "username": "admin",
        "password": "wrong_password",
        "code_type": "correct",
        "expected_code": 500,
        "expected_msg": "用户不存在/密码错误",
        "check_token": False,
    },
    {
        "id": "TC_LOGIN_003",
        "description": "错误用户名+正确密码+正确验证码 → 登录失败",
        "username": "wrong_user",
        "password": "HM_2023_test",
        "code_type": "correct",
        "expected_code": 500,
        "expected_msg": "用户不存在/密码错误",
        "check_token": False,
    },
    {
        "id": "TC_LOGIN_004",
        "description": "正确用户名+正确密码+错误验证码 → 登录失败",
        "username": "admin",
        "password": "HM_2023_test",
        "code_type": "wrong",  # 使用错误验证码
        "expected_code": 500,
        "expected_msg": "验证码错误",
        "check_token": False,
    },
    {
        "id": "TC_LOGIN_005",
        "description": "空用户名+正确密码+正确验证码 → 登录失败",
        "username": "",
        "password": "HM_2023_test",
        "code_type": "correct",
        "expected_code": 500,
        "expected_msg": "用户不存在/密码错误",
        "check_token": False,
    },
    {
        "id": "TC_LOGIN_006",
        "description": "正确用户名+空密码+正确验证码 → 登录失败",
        "username": "admin",
        "password": "",
        "code_type": "correct",
        "expected_code": 500,
        "expected_msg": "用户不存在/密码错误",
        "check_token": False,
    },
]