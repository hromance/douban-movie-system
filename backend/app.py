from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from extensions import db, jwt
from api.auth import auth_bp
from api.movie import movie_bp
from api.favorite import favorite_bp
from api.statistics import stats_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # 启用 CORS，允许跨域
    CORS(app)

    db.init_app(app)
    jwt.init_app(app)

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(movie_bp, url_prefix='/api/movies')
    app.register_blueprint(favorite_bp, url_prefix='/api/favorites')
    app.register_blueprint(stats_bp, url_prefix='/api/stats')

    @app.route("/")
    def home():
        return jsonify({
            "message": "Welcome to the Movie API!",
            "status": "running"
        })

    @app.route("/api/test")
    def test():
        return jsonify({"message": "API is working!"})

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host='0.0.0.0', debug=True, port=5000)