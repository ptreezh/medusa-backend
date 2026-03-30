# -*- coding: utf-8 -*-
"""
eb_edu API Client
REST API client for eb-edu teaching platform
"""

from __future__ import annotations

import os
import json
import requests
from typing import Any, Optional


class APIError(Exception):
    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(f"[{status_code}] {message}")


class UnauthorizedError(APIError):
    def __init__(self, message: str = "未认证，请先登录"):
        super().__init__(message, 401)


class ForbiddenError(APIError):
    def __init__(self, message: str = "权限不足"):
        super().__init__(message, 403)


class ValidationError(APIError):
    def __init__(self, message: str, errors: list = None):
        super().__init__(message, 400)
        self.errors = errors or []


class APIClient:
    """电商教学平台 API 客户端"""

    def __init__(
        self,
        base_url: Optional[str] = None,
        token: Optional[str] = None,
        timeout: int = 30,
    ):
        self.base_url = base_url or os.environ.get(
            "EB_EDU_API_URL", "http://localhost:9000/api/v1"
        )
        self.token = token
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def _auth_header(self) -> dict:
        if self.token:
            return {"Authorization": f"Bearer {self.token}"}
        return {}

    def _handle_response(self, resp: requests.Response) -> Any:
        if resp.status_code == 401:
            raise UnauthorizedError("未认证，请先运行: eb-edu auth login")
        if resp.status_code == 403:
            raise ForbiddenError("权限不足")
        if not resp.ok:
            try:
                data = resp.json()
                error_msg = data.get("error", resp.text)
                if resp.status_code == 400 and "errors" in data:
                    raise ValidationError(error_msg, data["errors"])
                raise APIError(error_msg, resp.status_code)
            except (APIError, ValueError):
                raise
            except Exception:
                raise APIError(resp.text, resp.status_code)
        try:
            data = resp.json()
        except Exception:
            return resp.text
        if isinstance(data, dict):
            if not data.get("success", True):
                raise APIError(data.get("error", "未知错误"))
            return data.get("data", data)
        return data

    # ── 认证 ────────────────────────────────────────────────

    def register(
        self,
        username: str,
        password: str,
        name: str,
        role: str,
        school_id: str,
        email: str = None,
        phone: str = None,
    ) -> dict:
        """用户注册"""
        payload = {
            "username": username,
            "password": password,
            "name": name,
            "role": role,
            "schoolId": school_id,
        }
        if email:
            payload["email"] = email
        if phone:
            payload["phone"] = phone
        resp = self.session.post(
            f"{self.base_url}/auth/register", json=payload, timeout=self.timeout
        )
        return self._handle_response(resp)

    def login(self, username: str, password: str, school_id: str = None) -> dict:
        """用户登录"""
        payload = {"username": username, "password": password}
        if school_id:
            payload["schoolId"] = school_id
        resp = self.session.post(
            f"{self.base_url}/auth/login", json=payload, timeout=self.timeout
        )
        return self._handle_response(resp)

    def login_by_pinyin(self, pinyin: str, name: str, school_id: str = None) -> dict:
        """学生拼音登录"""
        payload = {"pinyin": pinyin, "name": name}
        if school_id:
            payload["schoolId"] = school_id
        resp = self.session.post(
            f"{self.base_url}/auth/login-by-pinyin", json=payload, timeout=self.timeout
        )
        return self._handle_response(resp)

    # ── 学校管理 ────────────────────────────────────────────

    def get_schools(self) -> list:
        """获取学校列表"""
        resp = self.session.get(
            f"{self.base_url}/schools",
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    def get_school(self, school_id: str) -> dict:
        """获取学校详情"""
        resp = self.session.get(
            f"{self.base_url}/schools/{school_id}",
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    def create_school(
        self,
        name: str,
        code: str,
        logo: str = None,
        banner: str = None,
        theme_color: str = None,
    ) -> dict:
        """创建学校"""
        payload = {"name": name, "code": code}
        if logo:
            payload["logo"] = logo
        if banner:
            payload["banner"] = banner
        if theme_color:
            payload["themeColor"] = theme_color
        resp = self.session.post(
            f"{self.base_url}/schools",
            json=payload,
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    def update_school(
        self,
        school_id: str,
        name: str = None,
        logo: str = None,
        banner: str = None,
        theme_color: str = None,
    ) -> dict:
        """更新学校"""
        payload = {}
        if name:
            payload["name"] = name
        if logo:
            payload["logo"] = logo
        if banner:
            payload["banner"] = banner
        if theme_color:
            payload["themeColor"] = theme_color
        resp = self.session.put(
            f"{self.base_url}/schools/{school_id}",
            json=payload,
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    def delete_school(self, school_id: str) -> dict:
        """删除学校"""
        resp = self.session.delete(
            f"{self.base_url}/schools/{school_id}",
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    # ── 班级管理 ────────────────────────────────────────────

    def get_classes(self, school_id: str = None) -> list:
        """获取班级列表"""
        params = {}
        if school_id:
            params["schoolId"] = school_id
        resp = self.session.get(
            f"{self.base_url}/classes",
            params=params,
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    def get_class(self, class_id: str) -> dict:
        """获取班级详情"""
        resp = self.session.get(
            f"{self.base_url}/classes/{class_id}",
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    def create_class(self, name: str, grade: str, school_id: str) -> dict:
        """创建班级"""
        resp = self.session.post(
            f"{self.base_url}/classes",
            json={"name": name, "grade": grade, "schoolId": school_id},
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    def update_class(self, class_id: str, name: str = None, grade: str = None) -> dict:
        """更新班级"""
        payload = {}
        if name:
            payload["name"] = name
        if grade:
            payload["grade"] = grade
        resp = self.session.put(
            f"{self.base_url}/classes/{class_id}",
            json=payload,
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    def delete_class(self, class_id: str) -> dict:
        """删除班级"""
        resp = self.session.delete(
            f"{self.base_url}/classes/{class_id}",
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    def add_students_to_class(self, class_id: str, student_ids: list) -> dict:
        """添加学生到班级"""
        resp = self.session.post(
            f"{self.base_url}/classes/{class_id}/students",
            json={"studentIds": student_ids},
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    # ── 用户管理 ────────────────────────────────────────────

    def get_users(
        self, school_id: str = None, role: str = None, page: int = 1, limit: int = 20
    ) -> dict:
        """获取用户列表"""
        params = {"page": page, "limit": limit}
        if school_id:
            params["schoolId"] = school_id
        if role:
            params["role"] = role
        resp = self.session.get(
            f"{self.base_url}/users",
            params=params,
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    def get_user(self, user_id: str) -> dict:
        """获取用户详情"""
        resp = self.session.get(
            f"{self.base_url}/users/{user_id}",
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    def create_user(
        self,
        username: str,
        password: str,
        name: str,
        role: str,
        school_id: str,
        email: str = None,
        phone: str = None,
    ) -> dict:
        """创建用户"""
        payload = {
            "username": username,
            "password": password,
            "name": name,
            "role": role,
            "schoolId": school_id,
        }
        if email:
            payload["email"] = email
        if phone:
            payload["phone"] = phone
        resp = self.session.post(
            f"{self.base_url}/users",
            json=payload,
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    def import_students(
        self, file_path: str, class_id: str = None, school_id: str = None
    ) -> dict:
        """批量导入学生 (Excel文件)"""
        from requests_toolbelt import MultipartEncoder

        with open(file_path, "rb") as f:
            fields = {
                "file": (
                    os.path.basename(file_path),
                    f.read(),
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            }
            if class_id:
                fields["classId"] = class_id
            if school_id:
                fields["schoolId"] = school_id
            encoder = MultipartEncoder(fields=fields)
            resp = self.session.post(
                f"{self.base_url}/users/students/import",
                data=encoder,
                headers={
                    **self._auth_header(),
                    "Content-Type": encoder.content_type,
                },
                timeout=self.timeout * 3,
            )
        return self._handle_response(resp)

    def update_user(
        self, user_id: str, name: str = None, email: str = None, phone: str = None
    ) -> dict:
        """更新用户"""
        payload = {}
        if name:
            payload["name"] = name
        if email:
            payload["email"] = email
        if phone:
            payload["phone"] = phone
        resp = self.session.put(
            f"{self.base_url}/users/{user_id}",
            json=payload,
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    def delete_user(self, user_id: str) -> dict:
        """删除用户"""
        resp = self.session.delete(
            f"{self.base_url}/users/{user_id}",
            headers=self._auth_header(),
            timeout=self.timeout,
        )
        return self._handle_response(resp)

    # ── 系统 ────────────────────────────────────────────────

    def health(self) -> dict:
        """健康检查"""
        try:
            resp = self.session.get(f"{self.base_url}/health", timeout=5)
            return resp.json() if resp.ok else {"status": "unavailable"}
        except Exception:
            return {"status": "unavailable"}
