# -*- coding: utf-8 -*-
# @project: api_auto
# @file： task_api.py
# @微信：supli999
# @Author：测试小志
from common.request_api import CDClient
from common.response import ResponsePro
from data.random_data import day_time, day_time_after, generate_random_product_name


class TaskApi(CDClient):
    """
    【任务】相关接口
    封装最原始的被测系统api接口
    """

    def api_create_tasks_p(self, product_id=None, raw_data=None) -> ResponsePro:
        """
        接口名：创建任务
        """
        url = self.url + f"/executions/{product_id}/tasks"
        params = {
        }
        data = {
            "name": generate_random_product_name(),
            "assignedTo": ["admin"],
            "type": "devel",
            "estStarted": day_time(),
            "deadline": day_time_after()
        }
        if raw_data:
            data = raw_data
        response = self.request(url=url, method="post", params=params, json=data)
        return response
