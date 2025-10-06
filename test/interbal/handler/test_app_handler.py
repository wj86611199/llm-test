#!/usr/bin/env python
# -*- coding: utf-8 -*-
import pytest

from pkg.response import HttpCode


class TestAppHandler:
    """测试AppHandler"""

    @pytest.mark.parametrize("query", [None, "你好"])
    def test_completion(self, query, client):
        """测试completion"""
        resp = client.post("/app/completion", json={"query": query})
        assert resp.status_code == 200
        if query is None:
            assert resp.json.get("code") == HttpCode.VALIDATE_ERROR
        else:
            assert resp.json.get("code") == HttpCode.SUCCESS
        print(f"响应内容", resp.json)
