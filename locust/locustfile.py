# -*- coding: utf-8 -*-
# @project: api_auto
# @file： ocustfile.py
# @微信：supli999
# @Author：测试小志
from locust import HttpUser, constant, task
from common.log import log
from event.cd import CD

"""
使用方法：
1、打开终端，在项目根目录运行：locust -f .\locust\locustfile.py
2、运行成功，点击终端打印的web服务界面，输入如下
    并发用户数：10
    每秒增加：1
    host：http://127.0.0.1/zentao/api.php/v1
3、点击START，即可开始进行性能测试
"""


class CDCase(HttpUser):
    # # 设置每个任务之间的固定等待时间为1秒
    wait_time = constant(1)
    error_count = 0

    def on_start(self):
        """
        在每个用户开始执行任务之前调用的方法。
        初始化CD对象并登录系统。
        """
        # 创建CD对象
        self.cd = CD()
        # 将Locust的客户端会话赋值给CD对象的session属性
        self.cd.session = self.client
        # 使用环境变量中的URL、用户名和密码进行登录
        self.cd.login()

    @task
    def index(self):
        """
        定义一个任务，模拟用户获取用户列表的API请求。
        """
        # 调用CD对象的api_get_user_list_g方法，发送获取用户列表的请求
        res = self.cd.api_get_user_list_g()
        if res.status_code == 200:
            log.info(f'接口响应结果：{res.json()}，接口响应时间：{res.elapsed}')
        else:
            self.error_count += 1
            log.error(f'接口响应结果：{res.json()}')
        log.info(f'接口请求错误次数：{self.error_count}')
