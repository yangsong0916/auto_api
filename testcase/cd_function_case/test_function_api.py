# -*- coding: utf-8 -*-
# @project: api_auto
# @file： test_function_api.py
# @微信：supli999
# @Author：测试小志
import pytest
from common.log import log
from data.random_data import *


class TestDemoApi:

    @pytest.mark.api
    def test_user_list(self, login):
        """
        获取用户列表
        :return:
        """
        api = login
        res = api.api_get_user_list_g()
        log.info(res.text)
        log.info(res.search('users[0].account'))

        # 断言用户数不为零
        assert 0 != res.search('total')

    @pytest.mark.api
    def test_get_userinfo(self, login):
        """
        获取用户信息
        :return:
        """
        api = login
        # 查询用户列表，获取用户id
        res = api.api_get_user_list_g()
        user_id = res.search('users[0].id')

        # 根据id查找用户信息
        user_info = api.api_get_user_info_g(user_id)

        assert 200 == user_info.status_code

    @pytest.mark.api
    def test_create_products(self, login):
        """
        产品增删改查
        :return:
        """
        nane = 'products_' + get_rand_str(5)
        code = get_rand_str(5)

        # 登录
        api = login

        # 创建产品
        api.api_create_products_p(nane, code)

        # 查询产品列表
        res = api.api_get_products_g()

        # 使用 JMESPath 表达式来根据 name 的值 获取对应的 id 的表达式
        products_list = res.search(f"products[?name=='{nane}'].id")
        products_id = products_list[0]

        # 查询产品详情
        products_info = api.api_get_products_info_g(products_id)
        assert nane == products_info.search('name')

        # 删除产品
        res = api.api_del_products_d(products_id)
        assert 'success' == res.search('message')

    @pytest.mark.api
    def test_create_case(self, login):
        """
        创建用例
        :return:
        """
        api = login
        # 创建用例
        title = 'case_title_xxxx冲冲冲' + random_id()
        res = api.api_create_case_p(title=title)
        assert 200 == res.status_code
        assert title == res.search('title')
        log.info('创建用例成功：{}'.format(title))

        # 数据库查询一下
        data = api.db.cd_up.sql_query("select title from zt_case where title='{}'".format(title))
        assert title == data[0]['title']

    @pytest.mark.api
    def test_create_programs(self, login):
        """
        创建项目集
        :return:
        """
        api = login
        res = api.api_create_programs_p()
        log.info(res.text)

    @pytest.mark.api
    def test_create_bug(self, login):
        """
        创建bug
        :param login:
        :return:
        """
        api = login

        # bug标题
        bug_title = "Bug_" + generate_random_product_name()
        res = api.api_create_bug_p(bug_title)
        log.info(res.text)

    # def test_demo(self):
    #     api = requests.Session()
    #     url = 'http://127.0.0.1/zentao/api.php/v1/tokens'
    #     data = {
    #         "account": "admin",
    #         "password": "Qwer1234."
    #     }
    #     res = api.post(url=url, json=data)
    #     log.info(res.text)
    #
    # def test_demo_2(self):
    #     api = requests.Session()
    #     url = 'http://127.0.0.1/zentao/api.php/v1/tokens'
    #     data = {"account": "admin", "password": "Qwer1234."}
    #     res = api.post(url=url, json=data)
    #     log.debug(res.status_code)
    #     log.debug(res.text)
