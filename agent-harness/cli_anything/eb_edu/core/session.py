# -*- coding: utf-8 -*-
"""
eb_edu Session Manager
电商教学平台 CLI 会话管理器
"""

from __future__ import annotations

import os
import json
from typing import Optional


class Session:
    """CLI会话管理器"""

    def __init__(self, config_dir: str = None):
        self.config_dir = config_dir or os.path.join(os.path.expanduser("~"), ".eb_edu")
        self.config_path = os.path.join(self.config_dir, "config.json")
        self.token_path = os.path.join(self.config_dir, ".token")
        self._config: dict = {}
        self._token: Optional[str] = None
        self._undo_stack: list = []
        self._redo_stack: list = []
        self._undo_desc: list = []
        self._redo_desc: list = []
        self._ensure_config_dir()
        self._config = self._load_config()
        self._token = self._load_token()

    def _ensure_config_dir(self):
        os.makedirs(self.config_dir, exist_ok=True)

    def _load_config(self) -> dict:
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return {}
        return {}

    def _save_config(self):
        try:
            with open(self.config_path, "w", encoding="utf-8") as f:
                json.dump(self._config, f, ensure_ascii=False, indent=2)
        except IOError as e:
            print(f"警告：保存配置失败: {e}")

    def _load_token(self) -> Optional[str]:
        if os.path.exists(self.token_path):
            try:
                with open(self.token_path, "r", encoding="utf-8") as f:
                    return f.read().strip()
            except IOError:
                return None
        return None

    def _save_token(self, token: str):
        with open(self.token_path, "w", encoding="utf-8") as f:
            f.write(token)

    def _remove_token(self):
        if os.path.exists(self.token_path):
            os.remove(self.token_path)

    def get_api_url(self) -> str:
        return self._config.get(
            "api_url", os.environ.get("EB_EDU_API_URL", "http://localhost:9000/api/v1")
        )

    def set_api_url(self, url: str):
        self._config["api_url"] = url
        self._save_config()

    def get_token(self) -> Optional[str]:
        return self._token

    def set_token(self, token: str):
        self._token = token
        self._save_token(token)

    def clear_token(self):
        self._token = None
        self._remove_token()

    def is_authenticated(self) -> bool:
        return self._token is not None and len(self._token) > 0

    def get_user_info(self) -> dict:
        return self._config.get("user", {})

    def set_user_info(self, user: dict):
        self._config["user"] = user
        self._save_config()

    def get_school_id(self) -> Optional[str]:
        return self._config.get("school_id")

    def set_school_id(self, school_id: str):
        self._config["school_id"] = school_id
        self._save_config()

    def snapshot(self, description: str, data: dict = None):
        self._undo_stack.append(data)
        self._undo_desc.append(description)
        self._redo_stack.clear()
        self._redo_desc.clear()
        if len(self._undo_stack) > 50:
            self._undo_stack.pop(0)
            self._undo_desc.pop(0)

    def undo(self) -> Optional[str]:
        if not self._undo_stack:
            return None
        self._undo_stack.pop()
        return self._undo_desc.pop()

    def redo(self) -> Optional[str]:
        if not self._redo_stack:
            return None
        self._redo_stack.pop()
        return self._redo_desc.pop()

    def can_undo(self) -> bool:
        return len(self._undo_stack) > 0

    def can_redo(self) -> bool:
        return len(self._redo_stack) > 0

    def status(self) -> dict:
        return {
            "authenticated": self.is_authenticated(),
            "api_url": self.get_api_url(),
            "school_id": self.get_school_id(),
            "user": self.get_user_info(),
        }
