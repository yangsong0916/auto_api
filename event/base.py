# -*- coding: utf-8 -*-
# @project: api_auto
# @file： base.py
# @微信：supli999
from api.all_api import AllApi
from common.log import log
from common.mysql import MysqlClient
from config.conf import DB


class Base(AllApi):
    """
    公共方法
    """

    def __init__(self):
        super().__init__()

    def __connect_db(self):
        """
        连接数据库
        :return:
        """
        # 自动添加配置文件中的DB
        for i in DB.__dict__.keys():
            if not i.startswith('__'):
                try:
                    self.db.__dict__[i] = MysqlClient(DB.__dict__[i])
                except Exception as e:
                    log.warning(f'连接数据库【{i}】失败，失败原因：{e}')
        else:
            self.is_product = True

    def login(self):
        """
        登录
        :return:
        """
        self.__connect_db()
        return self.api_login_p(self.username, self.password)

    def get_user_info(self):
        """
        获取用户信息。

        :return: 用户信息API的响应
        """
        return self.api_get_user_list_g()
