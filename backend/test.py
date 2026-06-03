import pymysql

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="123456",
    database="moviehub"
)

print("连接成功")