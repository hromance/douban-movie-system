from flask import Blueprint, jsonify, request
from sqlalchemy import text
from extensions import db
import jwt
from flask import current_app

favorite_bp = Blueprint('favorite', __name__)

def get_user_id_from_token():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    if not token:
        return None
    try:
        payload = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=['HS256'])
        return payload.get('user_id')
    except:
        return None

@favorite_bp.route('/', methods=['GET'])
def get_favorites():
    user_id = get_user_id_from_token()
    if not user_id:
        return jsonify({'error': '请先登录'}), 401
    
    result = db.session.execute(
        text('''
            SELECT m.id, m.title, m.score, m.movie_year, m.category
            FROM favorite f
            JOIN movie m ON f.movie_id = m.id
            WHERE f.user_id = :user_id
            ORDER BY f.created_at DESC
        '''),
        {'user_id': user_id}
    )
    
    favorites = []
    for row in result:
        favorites.append({
            'id': row[0],
            'title': row[1],
            'rating': float(row[2]) if row[2] else 0,
            'year': row[3] if row[3] else '',
            'category': row[4] if row[4] else '未分类'
        })
    
    return jsonify({'favorites': favorites, 'total': len(favorites)})

@favorite_bp.route('/<int:movie_id>', methods=['POST'])
def add_favorite(movie_id):
    user_id = get_user_id_from_token()
    if not user_id:
        return jsonify({'error': '请先登录'}), 401
    
    movie = db.session.execute(
        text('SELECT id FROM movie WHERE id = :movie_id'),
        {'movie_id': movie_id}
    ).fetchone()
    
    if not movie:
        return jsonify({'error': '电影不存在'}), 404
    
    try:
        db.session.execute(
            text('INSERT INTO favorite (user_id, movie_id) VALUES (:user_id, :movie_id)'),
            {'user_id': user_id, 'movie_id': movie_id}
        )
        db.session.commit()
        return jsonify({'message': '收藏成功！', 'status': 'success'})
    except:
        return jsonify({'message': '已经收藏过了', 'status': 'already'}), 200

@favorite_bp.route('/<int:movie_id>', methods=['DELETE'])
def remove_favorite(movie_id):
    user_id = get_user_id_from_token()
    if not user_id:
        return jsonify({'error': '请先登录'}), 401
    
    result = db.session.execute(
        text('DELETE FROM favorite WHERE user_id = :user_id AND movie_id = :movie_id'),
        {'user_id': user_id, 'movie_id': movie_id}
    )
    db.session.commit()
    
    if result.rowcount > 0:
        return jsonify({'message': '取消收藏成功！', 'status': 'success'})
    else:
        return jsonify({'message': '未找到该收藏'}), 404
