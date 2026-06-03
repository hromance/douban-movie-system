from bs4 import BeautifulSoup

def parse_movie_page(html):
    """
    解析豆瓣电影详情页 HTML
    返回字典
    """
    soup = BeautifulSoup(html, "lxml")

    # 片名
    title_tag = soup.select_one("span[property='v:itemreviewed']")
    title = title_tag.text if title_tag else ""

    # 评分
    score_tag = soup.select_one("strong[property='v:average']")
    score = float(score_tag.text) if score_tag else 0.0

    # 封面
    cover_tag = soup.select_one("#mainpic img")
    cover = cover_tag["src"] if cover_tag else ""

    # 导演
    director_tag = soup.select_one("a[rel='v:directedBy']")
    director = director_tag.text if director_tag else ""

    # 演员
    actors_tags = soup.select("a[rel='v:starring']")
    actors = ",".join([a.text for a in actors_tags]) if actors_tags else ""

    # 上映年份
    year_tag = soup.select_one("#content h1 span.year")
    year = year_tag.text.strip("()") if year_tag else ""

    # 地区 / 类型
    info_tag = soup.select_one("#info")
    region = ""
    category = ""
    summary = ""
    if info_tag:
        info_text = info_tag.get_text()
        # 地区
        try:
            region = info_text.split("制片国家/地区:")[1].split("\n")[0].strip()
        except:
            region = ""
        # 类型
        try:
            category = info_text.split("类型:")[1].split("\n")[0].strip()
        except:
            category = ""
    # 简介
    summary_tag = soup.select_one("span[property='v:summary']")
    summary = summary_tag.text.strip() if summary_tag else ""

    return {
        "title": title,
        "score": score,
        "director": director,
        "actors": actors,
        "cover": cover,
        "year": year,
        "region": region,
        "category": category,
        "summary": summary
    }