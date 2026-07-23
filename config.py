# class Config:
#     HOSTNAME = "127.0.0.1"
#     PORT = '3306'
#     USERNAME = "root"
#     PASSWORD = "Aa123123123"
#     DATABASE = "m_info"
#     DB_URI = "mysql+pymysql://{}:{}@{}:{}/{}?charset=utf8mb4".format(USERNAME, PASSWORD, HOSTNAME, PORT, DATABASE)
#     SQLALCHEMY_DATABASE_URI = DB_URI
#
#     # 添加 SECRET_KEY 配置
#     SECRET_KEY = "d3425869ert4"  # 替换为你的密钥
class Config:
    HOSTNAME = "127.0.0.1"
    PORT = '3306'
    USERNAME = "root"
    PASSWORD = "QKYnb666"
    DATABASE = "tcm_db"
    DB_URI = "mysql+pymysql://{}:{}@{}:{}/{}?charset=utf8mb4".format(USERNAME, PASSWORD, HOSTNAME, PORT, DATABASE)
    SQLALCHEMY_DATABASE_URI = DB_URI

    # 添加 SECRET_KEY 配置
    SECRET_KEY = "d3425869ert4"  # 替换为你的密钥