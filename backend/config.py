import os


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'your-secret-key-change-this')

    # 数据库配置 - 连接到 Docker 中的 MySQL
    # 注意：host 要改成 'mysql'（服务名），不是 localhost
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'mysql+pymysql://root:123456@mysql:3306/moviehub'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Redis 配置（如果需要）
    REDIS_URL = os.environ.get('REDIS_URL', 'redis://redis:6379/0')

    # JWT 配置
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', 'jwt-secret-key')
    JWT_ACCESS_TOKEN_EXPIRES = 3600