from dataclasses import field, dataclass
from typing import Any

from flask import jsonify

from .http_code import HttpCode


@dataclass
class Response:
    code: HttpCode = HttpCode.SUCCESS
    message: str = ""
    data: Any = field(default_factory=dict)


def json(data: Response = None):
    """基础的响应接口"""
    return jsonify(data), 200


def success_json(data: Any = None):
    return json(Response(code=HttpCode.SUCCESS, message="", data=data))


def fail_json(data: Any = None):
    return json(Response(code=HttpCode.FAIL, message="", data=data))


def validate_error_json(errors: dict = None):
    first_key = next(iter(errors))
    if first_key is not None:
        msg = errors[first_key][0]
    else:
        msg = ""
    return json(Response(code=HttpCode.VALIDATE_ERROR, message=msg, data=errors))


def message(code: HttpCode = None, msg: str = ''):
    """基础的消息响应"""
    return json(Response(code=code, message=msg))


def success_message(msg: str = ''):
    return message(HttpCode.SUCCESS, msg)


def fail_message(msg: str = ''):
    return message(HttpCode.FAIL, msg)


def not_found_message(msg: str = ''):
    return message(HttpCode.NOT_FOUND, msg)


def unauthorized_message(msg: str = ''):
    return message(HttpCode.UNAUTHORIZED, msg)


def forbidden_message(msg: str = ''):
    return message(HttpCode.FORBIDDEN, msg)
