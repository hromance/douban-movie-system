from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import text
from extensions import db
import jwt
import datetime
from flask import current_app

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({'message': '用户名和密码不能为空'}), 400
    
    # 检查用户是否已存在
    result = db.session.execute(text("SELECT id FROM user WHERE username = :username"), {"username": username})
    if result.fetchone():
        return jsonify({'message': '用户名已存在'}), 400
    
    # 加密密码
    hashed_password = generate_password_hash(password)
    
    # 创建新用户
    db.session.execute(
        text("INSERT INTO user (username, password) VALUES (:username, :password)"),
        {"username": username, "password": hashed_password}
    )
    db.session.commit()
    
    return jsonify({'message': '注册成功', 'status': 'success'}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({'message': '用户名和密码不能为空'}), 400
    
    # 查询用户
    result = db.session.execute(
        text("SELECT id, username, password FROM user WHERE username = :username"),
        {"username": username}
    )
    user = result.fetchone()
    
    if not user or not check_password_hash(user[2], password):
        return jsonify({'message': '用户名或密码错误'}), 401
    
    # 生成 JWT token
    token = jwt.encode(
        {
            'user_id': user[0],
            'username': user[1],
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
        },
        current_app.config['SECRET_KEY'],
        algorithm='HS256'
    )
    
    return jsonify({
        'message': '登录成功',
        'token': token,
        'user': {'id': user[0], 'username': user[1]}
    }), 200

@auth_bp.route('/profile', methods=['GET'])
def get_profile():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    if not token:
        return jsonify({'message': '未提供token'}), 401
    
    try:
        payload = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=['HS256'])
        return jsonify({
            'user_id': payload['user_id'],
            'username': payload['username']
        })
    except jwt.ExpiredSignatureError:
        return jsonify({'message': 'token已过期'}), 401
    except jwt.InvalidTokenError:
        return jsonify({'message': '无效的token'}), 401

@auth_bp.route('/test', methods=['GET'])
def test():
    return jsonify({'message': 'Auth blueprint is working!'})
