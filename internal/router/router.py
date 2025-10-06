from dataclasses import dataclass

from flask import Flask, Blueprint
from injector import inject

from internal.handler import AppHandler


@inject
@dataclass
class Router:
    app_handler: AppHandler

    def register_router(self, app: Flask):
        bg = Blueprint("llmops", __name__, url_prefix="")
        bg.add_url_rule("/ping", view_func=self.app_handler.ping)
        bg.add_url_rule("/app/<id>", view_func=self.app_handler.get_app)
        bg.add_url_rule("/app/<id>", methods=["POST"], view_func=self.app_handler.update_app)
        bg.add_url_rule("/app/<id>/delete", methods=["POST"], view_func=self.app_handler.delete_app)
        bg.add_url_rule("/app", methods=["POST"], view_func=self.app_handler.create_app)
        bg.add_url_rule("/app/completion", methods=["POST"], view_func=self.app_handler.completion)
        app.register_blueprint(bg)
