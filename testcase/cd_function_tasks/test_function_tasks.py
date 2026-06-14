# -*- coding: utf-8 -*-
# @project: api_auto
# @file： test_function_tasks.py
# @微信：supli999
# @Author：测试小志
from common.log import log


class TestFunctionTasks:

    def test_01(self, login):
        api = login
        # 查询产品列表
        res = api.api_get_products_g()
        log.info(res.text)

        # 使用 JMESPath 表达式来根据 name 的值 获取对应的 id 的表达式
        products_id = res.search('products')[0]['id']
        log.info(products_id)

        # 创建任务
        res = api.api_create_tasks_p(product_id=products_id)
        log.info(res.text)
