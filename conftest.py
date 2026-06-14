# -*- coding: utf-8 -*-
# @project: api_auto
# @file： conftest.py
# @微信：supli999
# @Author：测试小志
import pytest
from event.cd import CD


@pytest.fixture(scope="class")
def login():
    """
    api登录
    """
    api = CD()
    api.login()
    yield api
