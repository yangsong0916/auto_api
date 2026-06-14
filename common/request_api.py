# -*- coding: utf-8 -*-
# @project: api_auto
# @file: request_api.py
# @微信: supli999

"""
二次封装request的api
"""
import json

import allure
import requests
from common.log import log
from common.response import ResponsePro
from config.conf import Env, DB


class Client(requests.Session):
    """
    继承自requests.Session
    提供了URL拼接、请求和响应的日志记录功能。
    """

    def __init__(self):
        super().__init__()
        self.url = Env.url
        self.username = Env.username
        self.password = Env.password

    @allure.step("接口请求")
    def request(self, *args, **kwargs):
        """
        重写Session的request方法，添加URL拼接和日志记录功能。

        :param args: 传递给父类request方法的参数
        :param kwargs: 传递给父类request方法的关键字参数
        :return: 响应对象
        """
        try:
            # 发起请求
            response = super().request(*args, **kwargs)
        except requests.RequestException as e:
            log.error(f"Request failed: {e}", exc_info=True)
            raise

        # 记录请求和响应数据
        self._log_request_details(response.request)
        self._log_response_details(response)

        return response

    def _log_request_details(self, request):
        """
        记录请求的详细信息。

        :param request: 请求对象
        """
        request_data = {
            'method': request.method,
            'url': request.url,
            'headers': dict(request.headers),
            'cookies': request._cookies.get_dict(),
            'body': request.body
        }
        self._log_details(request_data, 'request')

    def _log_response_details(self, response):
        """
        记录响应的详细信息。

        :param response: 响应对象
        """
        response_data = {
            'status_code': response.status_code,
            'cookies': response.cookies.get_dict(),
            'encoding': response.encoding,
            'headers': dict(response.headers),
            'content_type': response.headers.get("content-type", ""),
            'body': response.text
        }
        self._log_details(response_data, 'response')

    @staticmethod
    def _log_details(data, data_type):
        """
        格式化并打印请求和响应的详细信息。

        :param data: 请求或响应的数据
        :param data_type: 数据类型，可以是'request'或'response'
        """
        msg = f"\n================== {data_type} details ==================\n"
        for key, value in data.items():
            if isinstance(value, (dict, list)):
                # 将字典或列表转换为JSON字符串
                value = json.dumps(value, indent=4, ensure_ascii=False)
            msg += f"{key:<8} : {value}\n"
        # 控制debug日志的打印
        log.debug(msg)


def escaped_string(escaped_str: str):
    """
    记录响应数据,对于像 "case_title_xxxx\\u51b2\\u51b2\\u51b2107063" 这样的字符串，
    其中的 u 是 Unicode 转义序列，表示一个 Unicode 字符。为了将这些转义序列转换为实际的中文字符，
    可以使用 Python 的 unicode-escape 编码方式。
    """
    # 使用 unicode-escape 解码
    return escaped_str.encode('utf-8').decode('unicode-escape')


class CDClient(Client):
    """
    扩展Client类，添加登录功能。
    """

    def __init__(self):
        super().__init__()
        self.db = DB()

    @allure.step("登录请求")
    def login(self):
        """
        执行登录操作。
        """
        login_url = f"{self.url}/login"
        payload = {
            'username': self.username,
            'password': self.password
        }
        response = self.post(login_url, data=payload)
        if response.status_code == 200:
            log.info("登录成功")
        else:
            log.error(f"登录失败，状态码: {response.status_code}")
        return response

    @allure.step("接口请求")
    def request(self, *args, **kwargs):
        """
        调用Client的request方法，并返回一个包装后的响应对象ResponsePro。

        :param args: 传递给Client.request方法的参数
        :param kwargs: 传递给Client.request方法的关键字参数
        :return: 包装后的响应对象
        """
        response = super().request(*args, **kwargs)
        return ResponsePro(response)
