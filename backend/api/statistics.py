from flask import Blueprint, jsonify, request
from sqlalchemy import text
from extensions import db

stats_bp = Blueprint('statistics', __name__)

@stats_bp.route('/', methods=['GET'])
def get_stats():
    try:
        # 统计电影总数
        total_movies = db.session.execute(text("SELECT COUNT(*) FROM movie")).fetchone()[0]
        
        # 统计用户总数
        try:
            total_users = db.session.execute(text("SELECT COUNT(*) FROM user")).fetchone()[0]
        except:
            total_users = 0
        
        # 统计收藏总数
        try:
            total_favorites = db.session.execute(text("SELECT COUNT(*) FROM favorite")).fetchone()[0]
        except:
            total_favorites = 0
        
        # 统计高分电影
        high_score_movies = db.session.execute(
            text("SELECT COUNT(*) FROM movie WHERE score >= 9.0")
        ).fetchone()[0]
        
        # 统计各分数段电影数量
        score_distribution = {
            "9.0以上": high_score_movies,
            "8.0-9.0": db.session.execute(text("SELECT COUNT(*) FROM movie WHERE score >= 8.0 AND score < 9.0")).fetchone()[0],
            "7.0-8.0": db.session.execute(text("SELECT COUNT(*) FROM movie WHERE score >= 7.0 AND score < 8.0")).fetchone()[0],
            "7.0以下": db.session.execute(text("SELECT COUNT(*) FROM movie WHERE score < 7.0")).fetchone()[0]
        }
        
        # 统计分类分布（用于饼图）
        category_result = db.session.execute(
            text("SELECT category, COUNT(*) as count FROM movie WHERE category IS NOT NULL AND category != '' GROUP BY category ORDER BY count DESC")
        )
        category_distribution = {}
        for row in category_result:
            category_distribution[row[0]] = row[1]
        
        # 统计最近年份电影
        recent_movies = db.session.execute(
            text("SELECT COUNT(*) FROM movie WHERE movie_year >= 2000 AND movie_year != ''")
        ).fetchone()[0]
        
        # 最高分电影
        top_movie = db.session.execute(
            text("SELECT title, score FROM movie ORDER BY score DESC LIMIT 1")
        ).fetchone()
        
        # 平均分
        avg_score = db.session.execute(
            text("SELECT AVG(score) FROM movie")
        ).fetchone()[0]
        
        return jsonify({
            "total_movies": total_movies,
            "total_users": total_users,
            "total_favorites": total_favorites,
            "high_score_movies": high_score_movies,
            "recent_movies": recent_movies,
            "avg_score": round(avg_score, 2) if avg_score else 0,
            "top_movie": {
                "title": top_movie[0] if top_movie else "无",
                "score": float(top_movie[1]) if top_movie else 0
            },
            "score_distribution": score_distribution,
            "category_distribution": category_distribution
        })
    except Exception as e:
        return jsonify({
            "total_movies": 0,
            "total_users": 0,
            "total_favorites": 0,
            "error": str(e)
        })

@stats_bp.route('/by-year', methods=['GET'])
def get_stats_by_year():
    try:
        result = db.session.execute(
            text("SELECT movie_year, COUNT(*) as count FROM movie WHERE movie_year IS NOT NULL AND movie_year != '' GROUP BY movie_year ORDER BY movie_year DESC LIMIT 15")
        )
        data = [{"year": row[0], "count": row[1]} for row in result]
        return jsonify({"data": data})
    except Exception as e:
        return jsonify({"error": str(e), "data": []})

@stats_bp.route('/top-rated', methods=['GET'])
def get_top_rated():
    limit = request.args.get('limit', 10, type=int)
    try:
        result = db.session.execute(
            text("SELECT id, title, score, movie_year FROM movie ORDER BY score DESC LIMIT :limit"),
            {"limit": limit}
        )
        movies = [{"id": row[0], "title": row[1], "score": float(row[2]), "year": row[3]} for row in result]
        return jsonify({"movies": movies})
    except Exception as e:
        return jsonify({"error": str(e), "movies": []})
