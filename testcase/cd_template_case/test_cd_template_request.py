# -*- coding: utf-8 -*-
# @project: api_auto
# @file： test_cd_template_request.py
# @微信：supli999
# @Author：测试小志
import pytest
import json

from config.conf import BASE_DIR


class TestCDApi:
    """
    录制的接口测试用例
    """

    with open(BASE_DIR + '/data/禅道/hardemo.json', 'r', encoding='utf-8') as f:
        test_data = json.load(f)
    with open(BASE_DIR + '/data/禅道/测试.json', 'r', encoding='utf-8') as f:
        test_data_2 = json.load(f)
    with open(BASE_DIR + '/data/禅道/demo演示.json', 'r', encoding='utf-8') as f:
        test_data_3 = json.load(f)

    @pytest.mark.api
    @pytest.mark.parametrize("test_case", test_data['teststeps'])
    def test_template_api_1(self, test_case, login):
        api = login
        response = api.template_request(test_case)
        assert response.status_code == 200  # 异常、操作失败 code=-1

    @pytest.mark.api
    @pytest.mark.parametrize("test_case", test_data_2['teststeps'])
    def test_template_api_2(self, test_case, login):
        api = login
        response = api.template_request(test_case)
        assert response.status_code == 200

    @pytest.mark.api
    @pytest.mark.parametrize("test_case", test_data_3['teststeps'])
    def test_template_api_3(self, test_case, login):
        api = login
        response = api.template_request(test_case)
        assert response.status_code == 200
