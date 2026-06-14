# -*- coding: utf-8 -*-
# @project: api_auto
# @file： user_api.py
# @微信：supli999
"""
被测系统的api封装
"""
from common.request_api import CDClient
from common.response import ResponsePro


class ProductApi(CDClient):
    """
    【产品】相关接口
    封装最原始的被测系统api接口
    """

    def api_create_products_p(self, nane=None, code=None, raw_data=None) -> ResponsePro:
        """
        接口名：创建产品
        """
        url = self.url + "/products"
        params = {
        }
        data = {
            "name": nane,
            "code": code,
            "program": 1
        }
        if raw_data:
            data = raw_data
        response = self.request(url=url, method="post", params=params, json=data)
        return response

    def api_get_products_g(self, ) -> ResponsePro:
        """
        接口名：获取产品列表

        :return: response 支持jmespath和re正则，res.search(expression), res.find_all(pattern), res.find_one(pattern)
        """

        url = self.url + "/products"
        params = {
        }
        data = {
        }
        response = self.request(url=url, method="get", params=params, data=data)
        return response

    def api_del_products_d(self, product_id=None) -> ResponsePro:
        """
        接口名：删除产品

        :return: response 支持jmespath和re正则，res.search(expression), res.find_all(pattern), res.find_one(pattern)
        """

        url = self.url + f"/product/{product_id}"
        params = {
        }
        data = {
        }
        response = self.request(url=url, method="delete", params=params, data=data)
        return response

    def api_get_products_info_g(self, product_id=None) -> ResponsePro:
        """
        接口名：获取产品详情

        :return: response 支持jmespath和re正则，res.search(expression), res.find_all(pattern), res.find_one(pattern)
        """

        url = self.url + f"/products/{product_id}"
        params = {
        }
        data = {
        }
        response = self.request(url=url, method="get", params=params, data=data)
        return response

