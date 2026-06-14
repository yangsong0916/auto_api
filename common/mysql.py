import pymysql
from common.log import log


class MysqlClient(object):
    """
    用于与 MySQL 数据库进行交互的客户端类。
    提供了连接数据库、查询、执行 SQL 语句以及执行 SQL 文件的功能。
    """

    def __init__(self, db_conf):
        """
        初始化 MysqlClient 类的实例，连接到 MySQL 数据库。

        :param db_conf: 数据库连接配置，字典类型，包含数据库连接所需的参数
        """
        try:
            self.conn = pymysql.connect(**db_conf, autocommit=True)
            self.cur = self.conn.cursor(cursor=pymysql.cursors.DictCursor)
            log.info(f'连接数据库【{self.conn.db}】成功')
        except pymysql.MySQLError as e:
            log.error(f'连接数据库失败，错误原因：{e}')
            raise

    def __del__(self):
        """
        析构函数，在对象销毁时关闭游标和数据库连接。
        """
        self.close()

    def close(self):
        """
        关闭游标和数据库连接。
        """
        if self.cur:
            self.cur.close()
        if self.conn:
            self.conn.close()

    def sql_query(self, sql, params=None):
        """
        执行 SQL 查询语句，并返回查询结果。

        :param sql: 要执行的 SQL 查询语句
        :param params: SQL 查询语句中的参数，可选，默认为 None
        :return: 查询结果，以字典列表形式返回
        """
        try:
            self._check_connection()
            self.cur.execute(sql, params)
            data = self.cur.fetchall()
            self._log_query_details(sql, params, data)
            return data
        except pymysql.MySQLError as e:
            log.error(f'执行查询失败，SQL: {sql}, 错误原因：{e}')
            raise

    def sql_execute(self, sql, args=None):
        """
        执行 SQL 更新、新增或删除语句。

        :param sql: 要执行的 SQL 语句
        :param args: SQL 语句中的参数，可选，默认为 None
        """
        try:
            self._check_connection()
            self.cur.execute(sql, args)
            log.debug("执行SQL成功！")
        except pymysql.MySQLError as e:
            log.error(f'执行SQL失败，SQL: {sql}, 错误原因：{e}')
            raise

    def sql_execute_file(self, path, **kwargs):
        """
        执行 SQL 文件中的所有 SQL 语句。

        :param path: SQL 文件的路径
        :param kwargs: 用于替换 SQL 文件中占位符的关键字参数
        """
        try:
            with open(path, 'r', encoding='utf-8') as f:
                sql_str = f.read().replace('\n', '')
            sqls = sql_str.split(';')
            self.conn.begin()
            self._check_connection()
            for ori_sql in sqls:
                if not ori_sql.strip():
                    continue
                sql = ori_sql.format(**kwargs)
                log.debug(f"\nSQL：{sql}")
                self.cur.execute(sql)
            self.conn.commit()
        except pymysql.MySQLError as e:
            log.error(f'执行SQL文件失败，路径: {path}, 错误原因：{e}')
            self.conn.rollback()
            raise

    def _check_connection(self):
        """
        检查数据库连接是否正常，如果断开则重新连接。
        """
        try:
            self.conn.ping(reconnect=True)
        except pymysql.MySQLError as e:
            log.error(f'数据库连接断开，错误原因：{e}')
            raise

    def _log_query_details(self, sql, params, data):
        """
        记录查询详细信息，仅有前5条数据。

        :param sql: SQL 查询语句
        :param params: 查询参数
        :param data: 查询结果
        """
        msg = f"\n================== query details ==================\n"
        msg += f"SQL: {sql}\n"
        if params:
            msg += f"Params: {params}\n"
        msg += "----------------- 只有前5条数据 -----------------\n"
        for i in data[:10]:
            msg += str(i) + "\n"
        log.debug(msg)


if __name__ == "__main__":
    from config.conf import DB, BASE_DIR

    db = MysqlClient(DB.cd_up)
    sql = 'SELECT * FROM zt_user;'
    db.sql_query(sql)
    # sql_file = BASE_DIR + '/files/sql_files/demo.sql'
    # db.sql_execute_file(sql_file)
