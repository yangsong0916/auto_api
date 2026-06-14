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


class ProgramsApi(CDClient):
    """
    【项目集】相关接口
    封装最原始的被测系统api接口
    """

    def api_create_programs_p(self, raw_data=None) -> ResponsePro:
        """
        接口名：创建项目集
        """

        url = self.url + "/programs"
        params = {
        }
        data = {
            "name": '项目集--' + generate_random_product_name(),
            "begin": '2024-11-24',
            'end': '2024-11-29'
        }
        if raw_data:
            data = raw_data
        response = self.request(url=url, method="post", params=params, json=data)
        return response
