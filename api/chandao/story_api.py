# -*- coding: utf-8 -*-
# @project: api_auto
# @file： story_api.py
# @微信：supli999
# @Author：测试小志
from common.request_api import CDClient
from common.response import ResponsePro
from data.random_data import generate_random_product_name


class StoryApi(CDClient):
    """
        【任务】相关接口
        封装最原始的被测系统api接口
        """

    def api_create_story_p(self, title=None, product_id=None, raw_data=None) -> ResponsePro:
        """
        接口名：创建需求
        """
        url = self.url + f"/stories"
        params = {
        }
        data = {
            "title": title,
            "spec": "测试",
            "product": product_id,
            "pri": 1,
            "category": "feature"
        }
        if raw_data:
            data = raw_data
        response = self.request(url=url, method="post", params=params, json=data)
        return response
