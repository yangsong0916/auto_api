# -*- coding: utf-8 -*-
# @project: api_auto
# @file： all_api.py
# @微信：supli999
from api.chandao.bug_api import BugApi
from api.chandao.products_api import ProductApi
from api.chandao.programs_api import ProgramsApi
from api.chandao.story_api import StoryApi
from api.chandao.task_api import TaskApi
from api.chandao.testcases_api import TestcasesApi
from api.chandao.user_api import UserApi


class AllApi(UserApi, ProductApi, ProgramsApi, BugApi, TestcasesApi, TaskApi, StoryApi):
    """
    汇总api，加入未来有很多模块，一个模块一个api文件，直接在allapi类继承即可
    """
    pass
