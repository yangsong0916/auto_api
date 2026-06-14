# -*- coding: utf-8 -*-
# @project: api_auto
# @file： test_demo6.py
# @微信：supli999
# @Author：测试小志
import pytest


@pytest.fixture(scope="module")
def module_setup():
    print("测试前")
    yield
    print("测试后")


def test_case1(module_setup):
    print('测试测试过程')


def test_case2(module_setup):
    pass
