# -*- coding: utf-8 -*-
# @project: api_auto
# @file： conf.py
# @微信：supli999
"""
本api框架所有的配置文件，如账号密码，url，mysql账号等等
"""
import datetime
import logging
import os

# print(os.path.dirname(__file__))
# --------- 文件路径 ---------
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

Test_data = os.path.join(BASE_DIR, 'data')

# --------- 测试用例目录文件夹 ---------
TEST_CASE_DIR = os.path.join(BASE_DIR, "testcase")

# --------- 日志文件夹 ---------
LOG_DIR = os.path.join(BASE_DIR, "logs")
Fail_Picture = os.path.join(LOG_DIR, "fail_picture")

# --------- 测试报告文件夹 ---------
REPORT = os.path.join(BASE_DIR, "result")
ALLURE_DATA = os.path.join(REPORT, "allure_data")
ALLURE_REPORT = os.path.join(REPORT, "allure_report-" + str(datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")))

# --------- 日志级别 ---------
T_LOG_LEVEL = logging.DEBUG

# --------- 测试环境 ---------
T_ENV = 'test'


class Env:
    if T_ENV == 'test':
        """被测系统的url和登录账号"""
        url = 'http://127.0.0.1/zentao/api.php/v1'
        username = 'admin'
        password = 'Qwer1234.'
    if T_ENV == 'dev':
        """被测系统的url和登录账号"""
        url = 'http://dev/zentao/api.php/v1'
        username = 'admin'
        password = 'Qwer1234.'


class DB:
    """
    以下添加的DB会在测试环境时自动连接，可直接在event层调用
    调用示例：
    self.db.amz_up.query(sql)
    self.db.data.execute(sql)
    """
    # 主项目
    cd_up = {
        'host': "127.0.0.1",
        'port': 3307,
        'user': "root",
        'password': "Qwer1234.",
        'charset': "utf8",
        'db': "zentao",
    }


if __name__ == '__main__':
    print(ALLURE_REPORT)
