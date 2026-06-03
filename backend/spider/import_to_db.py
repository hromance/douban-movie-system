#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
将 douban_data.json 导入 MySQL 数据库
需要在启动 Flask 后端的环境中运行
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app import create_app
from extensions import db
from models.movie import Movie

DATA_PATH = os.path.join(os.path.dirname(__file__), "douban_data.json")


def import_data():
    if not os.path.exists(DATA_PATH):
        print(f"未找到数据文件: {DATA_PATH}")
        print("请先运行 python spider/run_spider.py 抓取数据")
        return

    with open(DATA_PATH, encoding="utf-8") as f:
        movies = json.load(f)

    app = create_app()
    with app.app_context():
        count = 0
        for m in movies:
            # 检查是否已存在
            existing = Movie.query.filter_by(title=m["title"], movie_year=m["year"]).first()
            if existing:
                continue
            movie = Movie(
                douban_id=str(m.get("rank", "")),
                title=m["title"],
                score=m["rating"],
                movie_year=m["year"],
                category=m["category"],
                director=m.get("director", ""),
                actors=m.get("actors", ""),
            )
            db.session.add(movie)
            count += 1

        db.session.commit()
        print(f"成功导入 {count} 部电影到数据库")


if __name__ == "__main__":
    import_data()
