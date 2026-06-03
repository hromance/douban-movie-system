from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from backend.models.user import User
from backend.extensions import db

from backend.utils.jwt_util import (
    create_token
)


def register_user(
    username,
    password
):

    user = User.query.filter_by(
        username=username
    ).first()

    if user:

        return {
            "code":400,
            "msg":"用户名已存在"
        }

    new_user = User(
        username=username,
        password=generate_password_hash(
            password
        )
    )

    db.session.add(
        new_user
    )

    db.session.commit()

    return {
        "code":200,
        "msg":"注册成功"
    }


def login_user(
    username,
    password
):

    user = User.query.filter_by(
        username=username
    ).first()

    if not user:

        return {
            "code":400,
            "msg":"用户不存在"
        }

    if not check_password_hash(
        user.password,
        password
    ):

        return {
            "code":400,
            "msg":"密码错误"
        }

    token = create_token(
        user.id
    )

    return {
        "code":200,
        "token":token
    }