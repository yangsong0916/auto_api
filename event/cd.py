# -*- coding: utf-8 -*-
# @project: api_auto
# @file： po_case.py
# @微信：supli999
from common.log import log
from event.base import Base


class CD(Base):
    """
    禅道公共方法
    """

    def template_request(self, test_case):
        """
        按模板发起request请求
        :param test_case:
        :return:
        """
        url = test_case['request']['url']
        method = test_case['request']['method']
        headers = test_case.get('request', {}).get('headers', {})
        params = test_case.get('request', {}).get('params', {})
        log.info(f'执行name为：{test_case["name"]}')
        response = self.request(method, url, headers=headers, params=params)
        return response
