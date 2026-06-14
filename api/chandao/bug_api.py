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


class BugApi(CDClient):
    """
    【Bug】相关接口
    封装最原始的被测系统api接口
    """

    def api_create_bug_p(self, bug_title=None, products_id=1, raw_data=None) -> ResponsePro:
        """
        接口名：创建bug
        """

        url = self.url + f"/products/{products_id}/bugs"
        params = {
        }
        data = {
            "title": bug_title,
            "severity": random.randint(1, 4),
            "pri": random.randint(1, 4),
            "steps": "",
            "type": "codeerror",
            "openedBuild": [
                "trunk"
            ]
        }
        if raw_data:
            data = raw_data
        response = self.request(url=url, method="post", params=params, json=data)
        return response
if __name__ == '__main__':
    bug_api = BugApi()
    resp = bug_api.api_create_bug_p("Bug5")
    print(resp)
