from flask import Blueprint, jsonify, request
from sqlalchemy import text
from extensions import db

movie_bp = Blueprint('movie', __name__)

@movie_bp.route('/', methods=['GET'])
def get_movies():
    try:
        category = request.args.get('category', '')
        
        if category:
            # 查询特定分类的电影 (注意查询的字段与你数据库中的一致)
            result = db.session.execute(
                text("SELECT id, title, score, movie_year, category FROM movie WHERE category = :category ORDER BY score DESC"),
                {"category": category}
            )
        else:
            # 查询所有电影
            result = db.session.execute(
                text("SELECT id, title, score, movie_year, category FROM movie ORDER BY score DESC LIMIT 100")
            )
        
        movies = []
        for row in result:
            movies.append({
                "id": row[0],
                "title": row[1],
                "rating": float(row[2]) if row[2] else 0,
                "year": row[3] if row[3] else "",
                "category": row[4] if row[4] else "未分类"
            })
        return jsonify({"movies": movies, "total": len(movies)})
    except Exception as e:
        # 返回具体的错误信息，方便调试
        return jsonify({"movies": [], "total": 0, "error": str(e)})

@movie_bp.route('/categories', methods=['GET'])
def get_categories():
    """获取所有分类及数量"""
    try:
        result = db.session.execute(
            text("SELECT category, COUNT(*) as count FROM movie WHERE category IS NOT NULL AND category != '' GROUP BY category ORDER BY count DESC")
        )
        categories = [{"name": row[0], "count": row[1]} for row in result]
        return jsonify({"categories": categories})
    except Exception as e:
        return jsonify({"categories": [], "error": str(e)})

@movie_bp.route('/<int:movie_id>', methods=['GET'])
def get_movie(movie_id):
    """获取单个电影的详细信息"""
    try:
        result = db.session.execute(
            text("SELECT id, title, score, movie_year, category FROM movie WHERE id = :id"),
            {"id": movie_id}
        )
        row = result.fetchone()
        if row:
            return jsonify({
                "id": row[0],
                "title": row[1],
                "rating": float(row[2]) if row[2] else 0,
                "year": row[3] if row[3] else "",
                "category": row[4] if row[4] else ""
            })
        return jsonify({"error": "电影不存在"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500
