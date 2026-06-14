# -*- coding: utf-8 -*-
# @project: api_auto
# @file： user_api.py
# @微信：supli999
"""
被测系统的api封装
"""
from common.request_api import CDClient
from common.response import ResponsePro
from data.random_data import *


class TestcasesApi(CDClient):
    """
    【用例】相关接口
    封装最原始的被测系统api接口
    """

    def api_create_case_p(self, products_id=1, title=None, raw_data=None) -> ResponsePro:
        """
        接口名：创建用例
        """

        url = self.url + f"/products/{products_id}/testcases"
        params = {
        }
        data = {
            "title": title,
            "pri": random.randint(1, 4),
            "steps": [
                {
                    "desc": "desc1",
                    "expect": "expect1"
                }
            ],
            "type": "feature"
        }
        if raw_data:
            data = raw_data
        response = self.request(url=url, method="post", params=params, json=data)
        return response
