# 电商 AI 实训平台 - 认证与交互设计

**版本**: v2.0 (对标顶级 Agent Skills)  
**创建日期**: 2026-03-30  
**参考系统**: LangChain Agents, AutoGen Skills, MCP

---

## 一、认证架构设计

### 1.1 统一认证中心

```
┌─────────────────────────────────────────────────────────────────┐
│  Stigmergy Auth Hub (统一认证中心)                               │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  认证接口                                                │   │
│  │  - 用户名密码认证                                        │   │
│  │  - OAuth 2.0 (可选)                                      │   │
│  │  - SSO (可选)                                            │   │
│  └─────────────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  Token 管理                                              │   │
│  │  - 加密存储 (~/.stigmergy/auth/tokens.json)             │   │
│  │  - 自动刷新 (过期前 7 天)                                 │   │
│  │  - 多 CLI 共享 (qwen/claude/codebuddy 等)                │   │
│  └─────────────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  权限管理                                                │   │
│  │  - RBAC 角色控制                                         │   │
│  │  - Skill 级权限                                          │   │
│  │  - 审计日志                                              │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

### 1.2 认证流程

```bash
# 1. 首次认证（一次性操作）
stigmergy auth login \
    --username "wanglaoshi" \
    --password "******" \
    --school-id "school_001"

# 输出:
# ✅ 认证成功
# ├─ 用户：王老师
# ├─ 角色：TEACHER
# ├─ 学校：广东跨境电商职业学院
# ├─ Token: eyJhbGciOiJIUzI1NiIs... (加密存储)
# ├─ 过期时间：2026-04-06 (7 天)
# └─ 自动刷新：已启用

# 2. Token 存储
~/.stigmergy/auth/
├── tokens.json          # 加密存储 (AES-256)
│   {
│     "access_token": "eyJhbGciOiJIUzI1NiIs...",
│     "refresh_token": "dGhpcyBpcyBhIHRlc3Q...",
│     "expires_at": "2026-04-06T23:59:59",
│     "user_info": {
│       "user_id": "user_001",
│       "username": "wanglaoshi",
│       "role": "TEACHER",
│       "school_id": "school_001"
│     }
│   }
├── refresh_tokens.json  # 刷新 Token
└── config.json          # 用户配置
    {
      "default_school_id": "school_001",
      "default_class_id": "class_001",
      "auto_refresh": true,
      "remember_me": true
    }

# 3. 所有 AI CLI 自动共享认证
qwen "帮我创建一个实训"           # ✅ 自动使用 Token
claude "批改张三的作业"           # ✅ 自动使用 Token
codebuddy "上架 10 件商品"         # ✅ 自动使用 Token
opencode "查看班级统计"           # ✅ 自动使用 Token
kilocode "导出成绩"              # ✅ 自动使用 Token
```

### 1.3 Token 自动刷新

```python
def get_token() -> str:
    """获取 Token（自动刷新）"""
    tokens = load_tokens()
    
    # 检查是否过期
    expires_at = datetime.fromisoformat(tokens['expires_at'])
    now = datetime.now()
    
    if now >= expires_at:
        # 已过期，刷新
        print("⚠️ Token 已过期，正在刷新...")
        refresh_token()
        return get_token()
    
    # 即将过期（<7 天），提前刷新
    if (expires_at - now).days < 7:
        print("⚠️ Token 即将过期，后台刷新...")
        background_refresh_token()
    
    return tokens['access_token']
```

---

## 二、参数提取优化设计

### 2.1 混合模式架构

```
用户输入
   ↓
┌─────────────────────────────────────┐
│ LLM 参数提取                         │
│ - 意图识别                          │
│ - 参数提取                          │
│ - 置信度评分 (0.0-1.0)              │
└──────────────┬──────────────────────┘
               │
               ▼
        置信度 >= 0.7?
          │         │
         是        否
          │         │
          ▼         ▼
    ┌─────────┐ ┌─────────────────────┐
    │ 直接执行 │ │ 多轮对话补全        │
    │ Skill   │ │ - 缺失参数提示      │
    └─────────┘ │ - 智能推荐          │
                │ - 用户确认          │
                └──────────┬──────────┘
                           │
                           ▼
                    ┌─────────────┐
                    │ 执行 Skill  │
                    └─────────────┘
```

### 2.2 置信度分级处理

```python
def process_by_confidence(extraction_result: dict):
    """根据置信度分级处理"""
    
    confidence = extraction_result['confidence']
    params = extraction_result['params']
    missing = extraction_result['missing']
    
    if confidence >= 0.8:
        # 高置信度 → 直接执行
        print("✅ 参数完整，直接执行")
        return execute_skill(params)
    
    elif confidence >= 0.5:
        # 中等置信度 → 快速确认
        print("⚠️ 请确认以下参数：")
        print(json.dumps(params, indent=2, ensure_ascii=False))
        
        confirm = input("确认吗？(Y/n): ")
        if confirm.lower() != 'n':
            return execute_skill(params)
        else:
            # 用户不确认，进入补全流程
            return complete_missing_params(missing, params)
    
    else:
        # 低置信度 → 完整补全
        print("❓ 参数不完整，请补充：")
        return complete_missing_params(missing, {})
```

### 2.3 智能推荐

```python
def recommend_params(schema: dict, user_context: dict) -> dict:
    """
    智能推荐参数
    
    基于:
    1. 用户历史行为
    2. 当前上下文
    3. 默认值
    4. 教学进度
    """
    recommendations = {}
    
    # 1. 历史行为分析
    history = load_user_history(user_context['user_id'])
    if history:
        recent_params = history[-1]  # 最近一次
        
        for param in schema.get('required', []):
            if param in recent_params:
                recommendations[param] = {
                    'value': recent_params[param],
                    'source': '历史记录',
                    'confidence': 0.7
                }
    
    # 2. 上下文推断
    if 'time' in user_context:
        # 根据时间推断
        if user_context['time'].hour >= 18:
            recommendations['deadline'] = {
                'value': (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d 23:59'),
                'source': '时间推断 (晚上布置，7 天后截止)',
                'confidence': 0.6
            }
    
    # 3. 默认值
    for param, prop in schema.get('properties', {}).items():
        if 'default' in prop and param not in recommendations:
            recommendations[param] = {
                'value': prop['default'],
                'source': '默认值',
                'confidence': 0.5
            }
    
    # 4. 教学进度
    teaching_progress = get_teaching_progress(user_context['school_id'])
    if teaching_progress:
        current_topic = teaching_progress.get('current_topic')
        if current_topic:
            recommendations['title'] = {
                'value': f'{current_topic}实训',
                'source': '教学进度',
                'confidence': 0.8
            }
    
    return recommendations
```

### 2.4 多轮对话示例

```
用户： "帮我创建一个实训"

AI Agent:
{
  "intent": "create_project",
  "confidence": 0.3,
  "missing": ["title", "deadline"],
  "response": """
好的！请告诉我：

1. **实训标题**：是什么主题的实训？
   例如：商品上架实训、店铺装修实训

2. **截止时间**：什么时候截止？
   例如：4 月 10 日、下周五、7 天后

3. **实训要求**：有什么具体要求？（可选）
   例如：完成 10 件商品上架
"""
}

用户： "商品上架实训，4 月 10 日截止，要求完成 10 件商品"

AI Agent:
{
  "intent": "create_project",
  "confidence": 0.95,
  "params": {
    "title": "商品上架实训",
    "deadline": "2026-04-10 23:59",
    "requirements": "完成 10 件商品上架"
  },
  "response": """
✅ 参数已完整！

**确认信息**:
- 标题：商品上架实训
- 截止：2026-04-10 23:59
- 要求：完成 10 件商品上架
- 满分：100 分 (默认)

是否创建？(Y/n)
"""
}

用户： "Y"

AI Agent:
✅ 实训项目已创建
- 项目 ID: project_001
- 标题：商品上架实训
- 截止日期：2026-04-10 23:59
```

---

## 三、错误处理优化设计

### 3.1 分层错误处理架构

```
┌─────────────────────────────────────────────────────────────────┐
│  错误处理层                                                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Level 1: 网络层错误                                            │
│  - 超时 → 指数退避重试                                          │
│  - 连接失败 → 切换备用节点                                      │
│  - DNS 错误 → 使用备用 DNS                                       │
│                                                                 │
│  Level 2: 认证层错误                                            │
│  - Token 过期 → 自动刷新                                        │
│  - Token 无效 → 引导重新认证                                    │
│  - 权限不足 → 申请权限                                          │
│                                                                 │
│  Level 3: 参数层错误                                            │
│  - 参数缺失 → 多轮对话补全                                      │
│  - 参数格式错误 → LLM 重新提取                                   │
│  - 参数冲突 → 用户确认                                          │
│                                                                 │
│  Level 4: 业务层错误                                            │
│  - 资源不存在 → 引导创建                                        │
│  - 状态冲突 → 说明原因                                          │
│  - 操作限制 → 提供替代方案                                      │
│                                                                 │
│  Level 5: 系统层错误                                            │
│  - 服务器错误 → 记录日志 + 稍后重试                             │
│  - 未知错误 → 友好提示 + 人工客服                               │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### 3.2 智能重试机制

```python
async def execute_with_smart_retry(skill_name, params, max_retries=3):
    """智能重试机制"""
    
    last_error = None
    retry_count = 0
    
    while retry_count < max_retries:
        try:
            result = await execute_skill(skill_name, params)
            
            if result.success:
                return result
            
            # 分析错误类型
            error_type = analyze_error_type(result.error)
            
            # 根据错误类型决定重试策略
            if error_type == "NETWORK_TIMEOUT":
                # 网络超时 → 指数退避
                wait_time = 2 ** retry_count
                print(f"⏳ 网络超时，{wait_time}秒后重试... ({retry_count + 1}/{max_retries})")
                await asyncio.sleep(wait_time)
                retry_count += 1
                continue
            
            elif error_type == "TOKEN_EXPIRED":
                # Token 过期 → 刷新后重试
                print("🔄 Token 过期，正在刷新...")
                await refresh_token()
                retry_count += 1
                continue
            
            elif error_type == "PARAM_MISSING":
                # 参数缺失 → 补全后重试
                missing_params = extract_missing_params(result.error)
                print(f"❓ 缺少参数：{missing_params}")
                
                # 尝试自动补全
                completed_params = await auto_complete_params(missing_params)
                params.update(completed_params)
                retry_count += 1
                continue
            
            elif error_type == "RESOURCE_NOT_FOUND":
                # 资源不存在 → 引导创建
                resource_type = extract_resource_type(result.error)
                print(f"❌ {resource_type} 不存在")
                print(f"💡 建议：先创建{resource_type}")
                print(f"   执行：stigmergy {resource_type} create")
                return result  # 不重试
            
            elif error_type == "PERMISSION_DENIED":
                # 权限不足 → 引导认证
                print("❌ 权限不足")
                print("💡 建议：请先认证")
                print("   执行：stigmergy auth login")
                return result  # 不重试
            
            else:
                # 其他错误 → 直接返回
                return result
                
        except Exception as e:
            last_error = str(e)
            retry_count += 1
            
            if retry_count >= max_retries:
                break
    
    # 所有重试失败
    return {
        "success": False,
        "error": last_error,
        "retry_count": retry_count,
        "suggestion": "多次重试失败，请稍后重试或联系管理员"
    }
```

### 3.3 友好的错误输出

```markdown
## ❌ Skill 执行失败

### 错误信息

**错误类型**: Token 已过期

**错误详情**: 
认证令牌已于 2026-03-29 23:59:59 过期

**影响范围**: 
- 无法创建新的实训项目
- 无法批改学生作业
- 无法查看班级统计

### 建议操作

**推荐** (一键修复):
```bash
stigmergy auth refresh
```

**或者** (重新认证):
```bash
stigmergy auth login \
  --username "wanglaoshi" \
  --school-id "school_001"
```

### 自动重试状态

正在自动刷新 Token... (1/3)
⏳ 等待响应...
✅ Token 刷新成功！

正在重试执行 Skill...
✅ Skill 执行成功！

---

## ⚠️ 参数确认

以下参数未识别：

| 参数 | 状态 | 建议值 |
|------|------|--------|
| title | ❓ 缺失 | 商品上架实训 |
| deadline | ❓ 缺失 | 2026-04-10 (7 天后) |
| type | ✅ 默认 | individual |

**智能推荐**:
根据教学进度，建议创建 **商品上架实训**，截止时间 **7 天后**。

请补充参数：
title: 商品上架实训
deadline: 2026-04-10 23:59

✅ 参数已确认，正在执行...
```

---

## 四、完整执行流程

### 4.1 时序图

```
用户                AI CLI              Skill Executor        Auth Hub         Backend
 │                    │                      │                    │                │
 │──自然语言────────▶│                      │                    │                │
 │   "创建实训"      │                      │                    │                │
 │                    │──LLM 提取──────────▶│                    │                │
 │                    │   参数 + 置信度      │                    │                │
 │                    │                      │──检查 Token──────▶│                │
 │                    │                      │                    │                │
 │                    │                      │◀─Token 有效───────│                │
 │                    │                      │                    │                │
 │◀─确认提示─────────│                      │                    │                │
 │   "请确认参数"    │                      │                    │                │
 │                    │                      │                    │                │
 │──确认───────────▶│                      │                    │                │
 │   "是的"         │                      │                    │                │
 │                    │──执行 Skill───────▶│                    │                │
 │                    │                      │──CLI 命令────────▶│                │
 │                    │                      │                    │──API 请求─────▶│
 │                    │                      │                    │                │
 │                    │                      │                    │◀─响应─────────│
 │                    │                      │◀─结果─────────────│                │
 │◀─格式化输出───────│                      │                    │                │
 │   "✅ 创建成功"   │                      │                    │                │
```

### 4.2 状态机

```
┌─────────────────────────────────────────────────────────────────┐
│  Skill 执行状态机                                                │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  [初始] ──▶ [等待输入] ──▶ [LLM 提取] ──▶ [置信度检查]          │
│                              │                                  │
│                              ▼                                  │
│                        [置信度 >= 0.7?]                        │
│                          │         │                           │
│                         是        否                           │
│                          │         │                           │
│                          ▼         ▼                           │
│                    [直接执行]  [多轮对话补全]                   │
│                          │         │                           │
│                          │         ▼                           │
│                          │    [用户确认]                       │
│                          │         │                           │
│                          └────┬────┘                           │
│                               │                                 │
│                               ▼                                 │
│                        [执行 Skill]                             │
│                               │                                 │
│                               ▼                                 │
│                        [错误检查]                               │
│                          │         │                           │
│                         是        否                           │
│                          │         │                           │
│                          ▼         ▼                           │
│                    [智能重试]  [返回结果]                       │
│                          │                                      │
│                          ▼                                      │
│                    [最大重试？]                                 │
│                      │         │                               │
│                     是        否                               │
│                      │         │                               │
│                      ▼         ▼                               │
│                [返回错误]   [重试执行]                          │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 五、实现清单

### 5.1 已实现

- [x] 统一认证中心设计
- [x] Token 自动刷新机制
- [x] 多 CLI 共享认证
- [x] LLM 参数提取（带置信度）
- [x] 置信度分级处理
- [x] 智能参数推荐
- [x] 分层错误处理
- [x] 智能重试机制
- [x] 友好错误输出

### 5.2 待实现

- [ ] 增强版 Skill 执行器（完整测试）
- [ ] 多轮对话管理器
- [ ] 用户历史数据分析
- [ ] 教学进度集成
- [ ] 备用节点切换
- [ ] 审计日志系统

---

**设计版本**: v2.0  
**参考系统**: LangChain Agents, AutoGen Skills, MCP  
**创建日期**: 2026-03-30  
**状态**: 设计完成，开发中
