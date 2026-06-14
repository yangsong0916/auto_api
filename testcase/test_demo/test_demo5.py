# -*- coding: utf-8 -*-
# @project: api_auto
# @file： test_demo5.py
# @微信：supli999
# @Author：测试小志

import pytest


@pytest.fixture
def setup_data():
    data = [1, 2, 3, 4]
    return data


def test_sum(setup_data):
    result = sum(setup_data)
    print(result)
    assert result == 10
