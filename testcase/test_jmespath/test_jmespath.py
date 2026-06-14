# -*- coding: utf-8 -*-
# @project: api_auto
# @file： test_jmespath.py
# @微信：supli999
# @Author：测试小志
import jmespath


class TestJmespath:
    def test_jmespath(self):
        data = {
            "name": "小志",
            "age": 18,
            "sex": "男",
            "hobby": ["足球", "篮球", "排球"],
            "address": {
                "province": "北京",
                "city": "北京",
                "street": "北京222"
            }
        }
        # 1. 取出name
        res = jmespath.search("address.street", data)
        print(res)
        # assert "小志" == res

    def test_jmespath1(self):
        data = {
            "fruits": ["apple", "banana", "cherry2", "cherry3", "cherry4"]
        }
        res = jmespath.search("fruits[:3]", data)
        print(res)

    def test_jmespath2(self):
        data = {
            "students": [
                {
                    "name": "Eve",
                    "age": 22
                },
                {
                    "name": "Frank",
                    "age": 27
                },
                {
                    "name": "Grace",
                    "age": 22
                }
            ]
        }
        res = jmespath.search("students[?age == `22`].name", data)
        print(res)
