# 接口自动化框架

## 项目简介

基于python+request+allure+locust搭建的接口自动化测试基础框架

## 学习使用门槛

- 被测系统禅道
- 相关技能门槛
    - python基础语法
    - pytest框架
    - allure报告
    - locust性能测试
    - requests
    - 接口知识
    - jmespath表达式

## 项目概览

- 本框架借鉴PageObject的分层设计思想设计。
- 框架主要分为三块：api层、event层、testcase层。


## 一、功能介绍

- jmespath&re的响应体解析
- 数据驱动的用例参数化编写
- 用例分级打标失败重试和多进程执行
- har2case录制快速生成接口用例
- 测试报告集成allure
- 支持失败重试
- 支持日志输出
- 支持环境变量

## 二、拓展

### 2.1 接入性能测试

```text
适配locust框架
```

## 三、快速安装

### 3.1 环境安装

- 安装python3.7或以上版本
- 克隆仓库到本地
- 为加快安装速度，可以进行如下设置全局阿里源
  ```cmd
  pip config set global.index-url http://mirrors.aliyun.com/pypi/simple/
  pip config set global.trusted-host mirrors.aliyun.com 
  ```
- 安装项目依赖
  ```command
  pip install -r requirements.txt
  ```

- 安装项目插件（查看测试报告用）
  
  安装java运行环境 [点我下载java8](https://javadl.oracle.com/webapps/download/AutoDL?BundleId=249203_b291ca3e0c8548b5a51d5a5f50063037)
  
  安装allure [点我下载 allure-commandline-2.25.0.zip](https://repo.maven.apache.org/maven2/io/qameta/allure/allure-commandline/2.25.0/allure-commandline-2.25.0.zip)
    - 解压后将 bin 的路径添加系统环境变量

### 3.2 运行

- 直接在代码页面运行
  ```text
  IDE能自动识别符合规范的pytest测试用例，在每个测试类或测试方法前均有run按钮，点击即可即刻运行测试类或测试方法
  ```

### 3.3 查看测试报告

```commandline
allure serve result 
```

## 四、项目目录

```text
+api                            api接口层
    +chandao                    api接口
    -all_api.py                 组装好的api类
+common                         核心代码
    -client.py                  请求客户端
    -log.py                     日志类
    -response.py                响应类，封装响应处理方法
+config                         项目目录，环境信息等配置
+event                          event层
+data                           测试数据，随机数等存放
+files                          其他文件存放
+logs                           运行日志
+result                         allure报告临时文件
+testcases                      测试用例
-conftest.py                    testcase内最先运行的文件，子文件夹也能创建对应文件
-.gitignore                     git忽略规则文件
-run.py                         项目入口
-readme.md                      说明文档
-requirements.txt               项目依赖
```

## 五、使用说明

### 5.1. api层

- api层的代码除了新封装api接口，一般不需要改动
- 在`api/chandao`文件夹中放接口数据，继承了CDClient类，可直接调用api方法
- all_api.py 中封装了所有api类，可直接调用api方法
    - 获取到响应值后，除`response`本身的方法属性外还可以使用以下方法
      ```text
      - search()        通过jmespath表达式查找
      - find_one()      通过正则表达式查找，返回第一个匹配到的数据
      - find_all()      通过正则表达式查找，返回所有匹配到的数据
      ```

### 5.2. event层

- event层继承`base`类，所有封装的api方法可以直接调用
- 每个业务都需要有`base.py`文件，用于共享该业务线的公共方法。
- 继承`all_api`里的所有api类，所有封装的api方法可以直接调用

### 5.3. testcase层

- 编写用例前先了解pytest的使用，[点击跳转pytest文档](pytest.md)
- testcase层无需继承任何类，但文件名、类名、方法名需符合pytest规范
- 每个测试用例应保持独立且环境变化后依然可以正常执行通过

- jemspath表达式  [详细文档](jmespath.md)