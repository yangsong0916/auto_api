# -*- coding: utf-8 -*-
# @project: api_auto
# @file: response.py
# @微信: supli999

import requests
import jmespath
import re
from common.log import log


class ResponsePro(requests.Response):
    """
    继承自requests.Response，扩展了响应对象的功能，支持JMESPath和正则表达式的数据提取。
    """

    def __init__(self, response):
        """
        初始化ResponsePro对象，继承requests.Response的所有属性和方法。

        :param response: 原始的requests.Response对象
        """
        super().__init__()
        self.__dict__.update(response.__dict__)

    def search(self, expression):
        """
        查找响应数据的内容。

        :param expression: JMESPath表达式
        :return: 查找结果，如果响应内容不是JSON，则返回None
        """
        try:
            json_data = self.json()  # 尝试将响应内容解析为JSON
            result = jmespath.search(expression, json_data)
            log.debug(f"search查找的响应数据如下：\n表达式: {expression}\n结果 : {result}\n")
            return result
        except ValueError:
            log.warning("响应内容无法解析为JSON")
            return None

    def find_all(self, pattern):
        """
        使用正则表达式查找响应内容中的所有匹配项。

        :param pattern: 正则表达式
        :return: 匹配结果列表，如果响应内容无法解析，则返回空列表
        """
        try:
            result = re.findall(pattern, self.text)
            log.debug(
                f"正则查找数据\npattern   : {pattern}\nresult    : {result}"
            )
            return result
        except ValueError:
            log.warning("响应内容无法解析")
            return []

    def find_one(self, pattern):
        """
        使用正则表达式查找响应内容中的第一个匹配项。

        :param pattern: 正则表达式
        :return: 第一个匹配项，如果未找到匹配项或响应内容无法解析，则返回None
        """
        try:
            result = re.findall(pattern, self.text)
            if result:
                result = result[0]
            else:
                result = None
            log.debug(f"正则查找数据\npattern   : {pattern}\nresult    : {result}")
            return result
        except ValueError:
            log.warning("未匹配到数据或响应内容无法解析")
            return None
