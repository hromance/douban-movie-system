#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
豆瓣电影 Top250 爬虫 - 独立版
不需要 Flask / MySQL / Redis / Docker
爬取结果保存到 douban_data.json
"""

import json
import os
import random
import re
import sys
import time

import requests
from bs4 import BeautifulSoup

# 输出文件路径（放在当前文件所在目录）
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "douban_data.json")


def crawl_douban():
    print("=" * 50)
    print("豆瓣电影 Top250 爬虫 (独立版)")
    print("=" * 50)

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        "Referer": "https://www.douban.com/",
    }

    all_movies = []

    for start in range(0, 250, 25):
        url = f"https://movie.douban.com/top250?start={start}"
        print(f"\n访问: {url}")

        delay = random.uniform(3, 7)
        print(f"  等待 {delay:.1f} 秒...")
        time.sleep(delay)

        try:
            response = requests.get(url, headers=headers, timeout=15)
            print(f"  状态码: {response.status_code}")

            if response.status_code == 403:
                print("  被反爬拦截，等待 30 秒后继续...")
                time.sleep(30)
                continue
            if response.status_code != 200:
                continue

            soup = BeautifulSoup(response.text, "html.parser")
            items = soup.select(".item")
            print(f"  找到 {len(items)} 部电影")

            for item in items:
                em = item.select_one("em")
                rank = int(em.text) if em else 0

                title_elem = item.select_one(".title")
                title = title_elem.text.strip() if title_elem else ""

                rating_elem = item.select_one(".rating_num")
                rating = float(rating_elem.text) if rating_elem else 0.0

                info_elem = item.select_one(".bd p")
                info_text = info_elem.text if info_elem else ""

                year_match = re.search(r"(\d{4})", info_text)
                year = year_match.group(1) if year_match else ""

                director_match = re.search(r"导演: (.+)", info_text)
                director = director_match.group(1).strip() if director_match else ""

                actors_match = re.search(r"主演: (.+)", info_text)
                actors = actors_match.group(1).strip() if actors_match else ""

                # 分类判断
                if "喜剧" in info_text:
                    category = "喜剧"
                elif "爱情" in info_text:
                    category = "爱情"
                elif "悬疑" in info_text or "惊悚" in info_text:
                    category = "悬疑"
                elif "科幻" in info_text:
                    category = "科幻"
                elif "动画" in info_text:
                    category = "动画"
                elif "动作" in info_text:
                    category = "动作"
                elif "犯罪" in info_text:
                    category = "犯罪"
                elif "恐怖" in info_text:
                    category = "恐怖"
                else:
                    category = "剧情"

                all_movies.append({
                    "rank": rank,
                    "title": title,
                    "rating": rating,
                    "year": year,
                    "director": director,
                    "actors": actors,
                    "category": category,
                })
                print(f"    [{rank}] {title} - {rating}分 ({year}) [{category}]")

        except Exception as e:
            print(f"  抓取出错: {e}")
            continue

    if all_movies:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            json.dump(all_movies, f, ensure_ascii=False, indent=2)
        print(f"\n爬取完成！共 {len(all_movies)} 部电影")
        print(f"已保存到: {OUTPUT_PATH}")

        # 分类统计
        stats = {}
        for m in all_movies:
            stats[m["category"]] = stats.get(m["category"], 0) + 1
        print("\n分类统计:")
        for cat, cnt in sorted(stats.items(), key=lambda x: -x[1]):
            print(f"  {cat}: {cnt} 部")
    else:
        print("\n未获取到任何数据")


if __name__ == "__main__":
    crawl_douban()
