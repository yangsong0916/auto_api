# -*- coding: utf-8 -*-
# @project: api_auto
# @file： test_function_story.py
# @微信：supli999
# @Author：测试小志
from common.log import log
from data.random_data import generate_random_product_name


class TestFunctionStory:

    def test_create_story(self, login):
        api = login
        story_name = "测试需求_" + generate_random_product_name()
        # 创建需求
        res = api.api_get_products_g()
        log.info(res.text)
        product_id = res.search('products')[0]['id']
        log.info(product_id)
        res = api.api_create_story_p(title=story_name, product_id=product_id)
        log.info(res.text)

        name = api.db.cd_up.sql_query(f'SELECT title FROM zt_story where title="{story_name}";')
        assert name[0]["title"] == story_name
