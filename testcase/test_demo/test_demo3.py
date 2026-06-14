# -*- coding: utf-8 -*-
# @project: api_auto
# @file： test_demo3.py
# @微信：supli999
# @Author：测试小志

import pytest


class TestDemo3:
    def test_demo_1(self):
        """
        1、获取用户输入的数字
        2、判断用户输入的数字是否是质数():
        """
        print('demo')
        a = 1
        b = 2
        assert a + 1 == b

    def test_demo_2(self):
        """ TestDemo3:"""
        print('demo')

    @pytest.mark.skip(reason="未开发完成")
    def test_unimplemented_feature():
        pass

