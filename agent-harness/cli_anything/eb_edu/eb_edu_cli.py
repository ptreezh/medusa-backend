# -*- coding: utf-8 -*-
"""
eb_edu CLI - 电商教学平台管理命令行工具
"""

from __future__ import annotations

import os
import json
import sys
import click
from typing import Optional

from cli_anything.eb_edu.core.api_client import APIClient, APIError, UnauthorizedError
from cli_anything.eb_edu.core.session import Session

_session: Optional[Session] = None
_json_output = False
_repl_mode = False


def get_session() -> Session:
    global _session
    if _session is None:
        _session = Session()
    return _session


def get_client() -> APIClient:
    sess = get_session()
    return APIClient(base_url=sess.get_api_url(), token=sess.get_token())


def output(data, message: str = ""):
    if _json_output:
        click.echo(json.dumps(data, ensure_ascii=False, indent=2, default=str))
    else:
        if message:
            click.secho(message, fg="green")
        if isinstance(data, dict):
            for k, v in data.items():
                if isinstance(v, (dict, list)):
                    click.echo(f"  {k}:")
                    _print_val(v, 2)
                else:
                    click.echo(f"  {k}: {v}")
        elif isinstance(data, list):
            for i, item in enumerate(data):
                label = f"[{i + 1}]"
                if isinstance(item, str):
                    click.echo(f"{label} {item}")
                else:
                    click.echo(label)
                    if isinstance(item, dict):
                        for k, v in item.items():
                            if isinstance(v, (dict, list)):
                                _print_val(v, 4)
                            else:
                                click.echo(f"      {k}: {v}")


def _print_val(v, indent):
    prefix = " " * indent
    if isinstance(v, dict):
        for k, val in v.items():
            if isinstance(val, (dict, list)):
                click.echo(f"{prefix}{k}:")
                _print_val(val, indent + 2)
            else:
                click.echo(f"{prefix}{k}: {val}")
    elif isinstance(v, list):
        for item in v:
            if isinstance(item, dict):
                _print_val(item, indent)
            else:
                click.echo(f"{prefix}- {item}")


def handle_error(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except UnauthorizedError as e:
            click.secho(f"错误: {e.message}", fg="red")
            click.secho("请先登录: eb-edu auth login", fg="yellow")
            if not _repl_mode:
                sys.exit(1)
        except APIError as e:
            click.secho(f"API错误: {e.message}", fg="red")
            if not _repl_mode:
                sys.exit(1)
        except Exception as e:
            click.secho(f"错误: {e}", fg="red")
            if not _repl_mode:
                sys.exit(1)

    wrapper.__name__ = func.__name__
    wrapper.__doc__ = func.__doc__
    return wrapper


# ═══════════════════════════════════════════════════════
# 主CLI组
# ═══════════════════════════════════════════════════════


@click.group(invoke_without_command=True)
@click.option("--json", "use_json", is_flag=True, help="以JSON格式输出")
@click.option("--url", "api_url", default=None, help="API服务器地址")
@click.pass_context
def cli(ctx, use_json, api_url):
    """eb-edu - 电商教学平台管理命令行工具

    直接运行进入交互模式。
    """
    global _json_output, _session
    _json_output = use_json
    if _session is None:
        _session = Session()
    if api_url:
        _session.set_api_url(api_url)
    ctx.ensure_object(dict)
    ctx.obj["session"] = _session
    if ctx.invoked_subcommand is None:
        ctx.invoke(repl)


# ═══════════════════════════════════════════════════════
# 认证组
# ═══════════════════════════════════════════════════════


@cli.group("auth")
def auth():
    """认证管理"""
    pass


@auth.command("login")
@click.option("--username", "-u", required=True, help="用户名")
@click.option("--password", "-p", prompt=True, hide_input=True, help="密码")
@click.option("--school-id", "-s", default=None, help="学校ID")
@handle_error
def auth_login(username, password, school_id):
    """登录系统"""
    client = APIClient(base_url=get_session().get_api_url())
    result = client.login(username, password, school_id=school_id)
    token = result.get("token") or result.get("accessToken")
    if not token:
        if "data" in result and isinstance(result["data"], dict):
            token = result["data"].get("token")
    if not token:
        raise APIError("登录响应中未找到令牌")
    get_session().set_token(token)

    user = result.get("user")
    if not user and "data" in result:
        user = result["data"].get("user")
    if user:
        get_session().set_user_info(user)
        school_id_val = user.get("schoolId") or user.get("school", {}).get("id")
        if school_id_val:
            get_session().set_school_id(school_id_val)
        click.secho(
            f"登录成功: {user.get('name', username)} ({user.get('role', 'N/A')})",
            fg="green",
        )
    else:
        click.secho("登录成功!", fg="green")


@auth.command("login-pinyin")
@click.option("--pinyin", "-p", required=True, help="姓名拼音")
@click.option("--name", "-n", required=True, help="姓名")
@click.option("--school-id", "-s", default=None, help="学校ID")
@handle_error
def auth_login_pinyin(pinyin, name, school_id):
    """学生拼音登录"""
    client = APIClient(base_url=get_session().get_api_url())
    result = client.login_by_pinyin(pinyin, name, school_id=school_id)
    token = result.get("token") or result.get("accessToken")
    if not token and "data" in result:
        token = result["data"].get("token")
    if not token:
        raise APIError("登录响应中未找到令牌")
    get_session().set_token(token)

    user = result.get("user")
    if not user and "data" in result:
        user = result["data"].get("user")
    if user:
        get_session().set_user_info(user)
        click.secho(f"登录成功: {user.get('name', name)} (学生)", fg="green")


@auth.command("register")
@click.option("--username", "-u", required=True, help="用户名")
@click.option("--password", "-p", prompt=True, hide_input=True, help="密码")
@click.option("--name", "-n", required=True, help="姓名")
@click.option(
    "--role",
    "-r",
    required=True,
    type=click.Choice(["ADMIN", "SCHOOL_ADMIN", "TEACHER", "STUDENT"]),
    help="角色",
)
@click.option("--school-id", "-s", required=True, help="学校ID")
@click.option("--email", "-e", default=None, help="邮箱")
@handle_error
def auth_register(username, password, name, role, school_id, email):
    """注册用户"""
    client = APIClient(base_url=get_session().get_api_url())
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    result = client.register(username, password, name, role, school_id, email=email)
    output(result, "用户注册成功:")
    click.secho(f"  用户ID: {result.get('id')}", fg="cyan")


@auth.command("logout")
def auth_logout():
    """登出系统"""
    get_session().clear_token()
    click.secho("已登出", fg="green")


@auth.command("status")
def auth_status():
    """查看登录状态"""
    sess = get_session()
    if sess.is_authenticated():
        user = sess.get_user_info()
        if user:
            click.secho("已登录", fg="green")
            click.echo(f"  用户: {user.get('name', 'N/A')}")
            click.echo(f"  角色: {user.get('role', 'N/A')}")
            school_id = sess.get_school_id()
            if school_id:
                click.echo(f"  学校ID: {school_id}")
        else:
            click.secho("已登录 (用户信息未缓存)", fg="yellow")
    else:
        click.secho("未登录", fg="red")
        click.echo("请运行: eb-edu auth login")


# ═══════════════════════════════════════════════════════
# 学校组
# ═══════════════════════════════════════════════════════


@cli.group("school")
def school():
    """学校管理"""
    pass


@school.command("list")
@handle_error
def school_list():
    """列出学校"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    result = client.get_schools()
    output(result, f"学校列表 (共{len(result)}所):")


@school.command("get")
@click.argument("school_id")
@handle_error
def school_get(school_id):
    """获取学校详情"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    result = client.get_school(school_id)
    output(result, f"学校详情 ({school_id}):")


@school.command("create")
@click.option("--name", "-n", required=True, help="学校名称")
@click.option("--code", "-c", required=True, help="学校代码")
@click.option("--logo", "-l", default=None, help="Logo URL")
@click.option("--banner", "-b", default=None, help="Banner URL")
@click.option("--theme-color", "-t", default=None, help="主题色")
@handle_error
def school_create(name, code, logo, banner, theme_color):
    """创建学校"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    result = client.create_school(
        name, code, logo=logo, banner=banner, theme_color=theme_color
    )
    output(result, "学校创建成功:")
    click.secho(f"  学校ID: {result.get('id')}", fg="cyan")


@school.command("update")
@click.argument("school_id")
@click.option("--name", "-n", help="学校名称")
@click.option("--logo", "-l", default=None, help="Logo URL")
@click.option("--banner", "-b", default=None, help="Banner URL")
@click.option("--theme-color", "-t", default=None, help="主题色")
@handle_error
def school_update(school_id, name, logo, banner, theme_color):
    """更新学校"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    result = client.update_school(
        school_id, name=name, logo=logo, banner=banner, theme_color=theme_color
    )
    output(result, "学校更新成功:")


@school.command("delete")
@click.argument("school_id")
@handle_error
def school_delete(school_id):
    """删除学校"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    result = client.delete_school(school_id)
    click.secho("学校删除成功", fg="green")


# ═══════════════════════════════════════════════════════
# 班级组
# ═══════════════════════════════════════════════════════


@cli.group("class")
def class_grp():
    """班级管理"""
    pass


@class_grp.command("list")
@click.option("--school-id", "-s", default=None, help="学校ID")
@handle_error
def class_list(school_id):
    """列出班级"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    if not school_id:
        school_id = get_session().get_school_id()
    result = client.get_classes(school_id=school_id)
    output(result, f"班级列表 (共{len(result)}个):")


@class_grp.command("get")
@click.argument("class_id")
@handle_error
def class_get(class_id):
    """获取班级详情"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    result = client.get_class(class_id)
    output(result, f"班级详情 ({class_id}):")


@class_grp.command("create")
@click.option("--name", "-n", required=True, help="班级名称")
@click.option("--grade", "-g", required=True, help="年级")
@click.option("--school-id", "-s", required=True, help="学校ID")
@handle_error
def class_create(name, grade, school_id):
    """创建班级"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    result = client.create_class(name, grade, school_id)
    output(result, "班级创建成功:")
    click.secho(f"  班级ID: {result.get('id')}", fg="cyan")


@class_grp.command("update")
@click.argument("class_id")
@click.option("--name", "-n", help="班级名称")
@click.option("--grade", "-g", help="年级")
@handle_error
def class_update(class_id, name, grade):
    """更新班级"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    result = client.update_class(class_id, name=name, grade=grade)
    output(result, "班级更新成功:")


@class_grp.command("delete")
@click.argument("class_id")
@handle_error
def class_delete(class_id):
    """删除班级"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    result = client.delete_class(class_id)
    click.secho("班级删除成功", fg="green")


@class_grp.command("add-students")
@click.argument("class_id")
@click.option("--student-ids", "-i", required=True, help="学生ID列表(逗号分隔)")
@handle_error
def class_add_students(class_id, student_ids):
    """添加学生到班级"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    ids = [s.strip() for s in student_ids.split(",")]
    result = client.add_students_to_class(class_id, ids)
    output(result, "学生已添加到班级:")


# ═══════════════════════════════════════════════════════
# 用户组
# ═══════════════════════════════════════════════════════


@cli.group("user")
def user():
    """用户管理"""
    pass


@user.command("list")
@click.option("--school-id", "-s", default=None, help="学校ID")
@click.option("--role", "-r", default=None, help="角色")
@click.option("--page", "-p", default=1, type=int, help="页码")
@click.option("--limit", "-l", default=20, type=int, help="每页数量")
@handle_error
def user_list(school_id, role, page, limit):
    """列出用户"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    if not school_id:
        school_id = get_session().get_school_id()
    result = client.get_users(school_id=school_id, role=role, page=page, limit=limit)
    output(result, "用户列表:")
    if isinstance(result, dict) and "total" in result:
        click.echo(f"  共 {result['total']} 条记录")


@user.command("get")
@click.argument("user_id")
@handle_error
def user_get(user_id):
    """获取用户详情"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    result = client.get_user(user_id)
    output(result, f"用户详情 ({user_id}):")


@user.command("create")
@click.option("--username", "-u", required=True, help="用户名")
@click.option("--password", "-p", prompt=True, hide_input=True, help="密码")
@click.option("--name", "-n", required=True, help="姓名")
@click.option(
    "--role",
    "-r",
    required=True,
    type=click.Choice(["ADMIN", "SCHOOL_ADMIN", "TEACHER", "STUDENT"]),
    help="角色",
)
@click.option("--school-id", "-s", required=True, help="学校ID")
@click.option("--email", "-e", default=None, help="邮箱")
@click.option("--phone", "--ph", default=None, help="手机号")
@handle_error
def user_create(username, password, name, role, school_id, email, phone):
    """创建用户"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    result = client.create_user(
        username, password, name, role, school_id, email=email, phone=phone
    )
    output(result, "用户创建成功:")
    click.secho(f"  用户ID: {result.get('id')}", fg="cyan")


@user.command("import-students")
@click.option("--file", "-f", required=True, help="Excel文件路径(.xlsx)")
@click.option("--class-id", "-c", default=None, help="班级ID")
@click.option("--school-id", "-s", default=None, help="学校ID")
@handle_error
def user_import_students(file, class_id, school_id):
    """批量导入学生(Excel)"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    if not os.path.exists(file):
        raise APIError(f"文件不存在: {file}")
    if not school_id:
        school_id = get_session().get_school_id()
    try:
        result = client.import_students(file, class_id=class_id, school_id=school_id)
        output(result, "导入完成:")
        click.secho(f"  成功: {result.get('imported', '?')}", fg="green")
        click.secho(f"  失败: {result.get('failed', '?')}", fg="red")
    except Exception as e:
        raise APIError(f"导入失败: {e}")


@user.command("delete")
@click.argument("user_id")
@handle_error
def user_delete(user_id):
    """删除用户"""
    client = get_client()
    if not get_session().is_authenticated():
        raise UnauthorizedError()
    result = client.delete_user(user_id)
    click.secho("用户删除成功", fg="green")


# ═══════════════════════════════════════════════════════
# 管理组
# ═══════════════════════════════════════════════════════


@cli.group("admin")
def admin():
    """系统管理"""
    pass


@admin.command("health")
@handle_error
def admin_health():
    """健康检查"""
    client = APIClient(base_url=get_session().get_api_url())
    result = client.health()
    status = result.get("status", "unknown")
    if status in ("ok", "available"):
        click.secho("服务正常", fg="green")
    else:
        click.secho(f"服务状态: {status}", fg="yellow")
    if _json_output:
        output(result)


# ═══════════════════════════════════════════════════════
# REPL模式
# ═══════════════════════════════════════════════════════


@cli.command()
def repl():
    """进入交互REPL模式"""
    global _repl_mode
    _repl_mode = True

    click.secho("═" * 48, fg="cyan")
    click.secho("  eb-edu CLI - 交互模式", fg="cyan", bold=True)
    click.secho("═" * 48, fg="cyan")

    sess = get_session()
    if sess.is_authenticated():
        click.secho("已登录 - 可使用所有命令", fg="green")
    else:
        click.secho("未登录 - 请运行: auth login -u <用户名> -p", fg="yellow")

    examples = [
        "auth login -u admin -p",
        "school list",
        "class create -n 电商1班 -g 2024 -s <school_id>",
        "user list --role STUDENT",
        "admin health",
        "help",
        "quit",
    ]

    while True:
        try:
            prompt = "eb-edu> " if sess.is_authenticated() else "eb-edu(guest)> "
            line = input(prompt).strip()
            if not line:
                continue
            if line.lower() in ("quit", "exit", "q"):
                click.secho("再见!", fg="cyan")
                break
            if line.lower() in ("help", "?"):
                click.secho("可用命令示例:", fg="cyan")
                for ex in examples:
                    click.echo(f"  {ex}")
                continue
            parts = line.split()
            try:
                from click.testing import CliRunner

                runner = CliRunner()
                ctx = click.Context(cli)
                cli.main(parts, standalone_mode=False, ctx=ctx)
            except SystemExit:
                pass
            except Exception as e:
                click.secho(f"执行错误: {e}", fg="red")
        except (EOFError, KeyboardInterrupt):
            click.secho("\n再见!", fg="cyan")
            break
    _repl_mode = False


def main():
    cli(obj={})


if __name__ == "__main__":
    main()
