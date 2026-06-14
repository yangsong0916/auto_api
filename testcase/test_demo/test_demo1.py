# -*- coding: utf-8 -*-
# @project: api_auto
# @file： test_demo1.py
# @微信：supli999
# @Author：测试小志

import pytest


@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (0, 0, 0),
    (0, 0, 0),
    (0, 0, 0),
    (0, 0, 0),
    (0, 0, 0),
    (0, 0, 0),
    (-1, 1, 0)
])
def test_add(a, b, expected):
    result = a + b
    assert result == expected
