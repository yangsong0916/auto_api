# -*- coding: utf-8 -*-
# @project: api_auto
# @file： user_api.py
# @微信：supli999
"""
被测系统的api封装
"""
from common.request_api import CDClient
from common.response import ResponsePro


class UserApi(CDClient):
    """
    【用户】相关接口
    封装最原始的被测系统api接口
    """

    def api_login_p(self, username=None, password=None, raw_data=None) -> ResponsePro:
        """
        接口名：登录
        """

        url = self.url + "/tokens"
        params = {
        }
        data = {
            "account": username,
            "password": password
        }
        if raw_data:
            data = raw_data
        response = self.request(url=url, method="post", params=params, json=data)
        return response

    def api_get_user_list_g(self, ) -> ResponsePro:
        """
        接口名：获取用户列表

        :return: response 支持jmespath和re正则，res.search(expression), res.find_all(pattern), res.find_one(pattern)
        """

        url = self.url + "/users"
        params = {
        }
        data = {
        }
        response = self.request(url=url, method="get", params=params, data=data)
        return response

    def api_get_user_info_g(self, user_id=None) -> ResponsePro:
        """
        接口名：获取用户信息

        :return: response 支持jmespath和re正则，res.search(expression), res.find_all(pattern), res.find_one(pattern)
        """

        url = self.url + f"/users/{user_id}"
        params = {
        }
        data = {
        }
        response = self.request(url=url, method="get", params=params, data=data)
        return response
