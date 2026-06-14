# -*- coding: utf-8 -*-
# @project: api_auto
# @file： test_demo2.py
# @微信：supli999
# @Author：测试小志
import pytest


@pytest.mark.slow
def test_slow_operation():
    # ces
    import time
    time.sleep(5)
    result = 1 + 1
    assert result == 2


@pytest.mark.slow
def test_smoke_test():
    result = 2 + 2
    assert result == 4
