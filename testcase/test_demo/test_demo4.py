# -*- coding: utf-8 -*-
# @project: api_auto
# @file： test_demo4.py
# @微信：supli999
# @Author：测试小志

import pytest
import sys


@pytest.mark.skipif(sys.platform == "linux", reason="当前不是unix系统")
def test_unix_only_feature():
    pass


def test_dd():
    print(sys.platform)
