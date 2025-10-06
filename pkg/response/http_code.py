from enum import Enum


class HttpCode(str, Enum):
    """HTTPj基础业务状态码"""
    SUCCESS = "success"  # 成功
    FAIL = "fail"  # 失败
    NOT_FOUND = "not_found"  # 未找到
    UNAUTHORIZED = "unauthorized"  # 无权限
    FORBIDDEN = "forbidden"  # 未授权
    VALIDATE_ERROR = "validate_error"  # 数据验证错误
