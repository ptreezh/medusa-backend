# 电商 AI 实训平台 - CLI 命令系统设计

**版本**: v1.0  
**创建日期**: 2026-03-30  
**状态**: 设计中

---

## 一、命令架构

```
stigmergy eb-edu <模块> <操作> [参数] [选项]

示例:
stigmergy eb-edu auth login --username "wanglaoshi" --password "******" --school-id "school_001"
```

### 1.1 模块分类

| 模块 | 功能 | 主要用户 |
|------|------|---------|
| `auth` | 认证授权 | 所有用户 |
| `school` | 学校管理 | 管理员 |
| `teacher` | 教师管理 | 管理员 |
| `student` | 学生管理 | 管理员/教师 |
| `class` | 班级管理 | 教师/学生 |
| `course` | 课程管理 | 教师/学生 |
| `project` | 实训项目 | 教师/学生 |
| `exam` | 考试管理 | 管理员/教师/学生 |
| `grade` | 成绩管理 | 教师/学生 |
| `medusa` | Medusa 集成 | 所有用户 |
| `notification` | 通知消息 | 所有用户 |
| `report` | 报表统计 | 管理员/教师 |

---

## 二、认证授权模块 (auth)

### 2.1.1 用户注册

```bash
# 管理员注册（创建学校）
stigmergy eb-edu auth register \
  --username "zhang主任" \
  --password "******" \
  --name "张主任" \
  --email "zhang@school.edu.cn" \
  --role "ADMIN" \
  --school-name "广东跨境电商职业学院" \
  --school-code "gd-cross-border-2026"

# 输出:
# ✅ 注册成功
# ├─ 用户 ID: user_001
# ├─ 学校 ID: school_001
# ├─ 角色：ADMIN
# └─ Token: eyJhbGciOiJIUzI1NiIs...
```

### 2.1.2 用户登录

```bash
# 用户名密码登录
stigmergy eb-edu auth login \
  --username "wanglaoshi" \
  --password "******" \
  --school-id "school_001"

# 输出:
# ✅ 登录成功
# ├─ 欢迎：王老师
# ├─ 角色：TEACHER
# ├─ 学校：广东跨境电商职业学院
# └─ Token: eyJhbGciOiJIUzI1NiIs...

# 拼音登录（学生专用）
stigmergy eb-edu auth login-by-pinyin \
  --name "张三" \
  --pinyin "zhangsan" \
  --school-id "school_001"

# 输出:
# ✅ 登录成功
# ├─ 欢迎：张三
# ├─ 学号：2023001
# └─ 班级：电商运营 2301 班
```

### 2.1.3 Token 管理

```bash
# 验证 Token
stigmergy eb-edu auth verify-token \
  --token "eyJhbGciOiJIUzI1NiIs..."

# 刷新 Token
stigmergy eb-edu auth refresh-token \
  --old-token "eyJhbGciOiJIUzI1NiIs..."

# 登出
stigmergy eb-edu auth logout \
  --token "eyJhbGciOiJIUzI1NiIs..."
```

---

## 三、学校管理模块 (school)

### 3.1.1 创建学校

```bash
stigmergy eb-edu school create \
  --name "广东跨境电商职业学院" \
  --code "gd-cross-border-2026" \
  --theme-color "#2563EB" \
  --logo "./logo.png" \
  --banner "./banner.png"

# 输出:
# ✅ 学校创建成功
# ├─ 学校 ID: school_001
# ├─ 名称：广东跨境电商职业学院
# ├─ 代码：gd-cross-border-2026
# └─ 主题色：#2563EB
```

### 3.1.2 学校统计

```bash
stigmergy eb-edu school stats \
  --school-id "school_001" \
  --semester "2026-春季"

# 输出:
# 📊 广东跨境电商职业学院 - 学期统计
# ├─ 教师总数：25 人
# │   ├─ 班主任：8 人
# │   └─ 任课教师：17 人
# ├─ 班级总数：12 个
# ├─ 学生总数：540 人
# ├─ 课程总数：36 门
# ├─ 实训项目：48 个
# └─ 考试安排：24 场
```

### 3.1.3 学校列表

```bash
stigmergy eb-edu school list \
  --page 1 \
  --page-size 20

# 输出:
# 🏫 学校列表
# ├─ 广东跨境电商职业学院 (540 名学生)
# ├─ 深圳电商职业学院 (380 名学生)
# └─ 广州跨境电商学校 (420 名学生)
```

---

## 四、教师管理模块 (teacher)

### 4.1.1 创建教师

```bash
stigmergy eb-edu teacher create \
  --username "wanglaoshi" \
  --password "******" \
  --name "王老师" \
  --email "wang@school.edu.cn" \
  --phone "13800138000" \
  --subject "电商运营实务" \
  --school-id "school_001"

# 输出:
# ✅ 教师创建成功
# ├─ 教师 ID: teacher_001
# ├─ 姓名：王老师
# └─ 任教科目：电商运营实务
```

### 4.1.2 批量导入教师

```bash
stigmergy eb-edu teacher import-batch \
  --school-id "school_001" \
  --file "./teachers_2026.xlsx" \
  --format "姓名，手机号，邮箱，任教科目"

# 输出:
# ✅ 成功导入 25 名教师
# ├─ 王老师 (电商运营) - teacher_001 ✅
# ├─ 李老师 (视觉设计) - teacher_002 ✅
# ├─ 张老师 (客户服务) - teacher_003 ✅
# └─ ... (22 名)
```

### 4.1.3 分配教学任务

```bash
stigmergy eb-edu teacher assign \
  --teacher-id "teacher_001" \
  --subject "电商运营实务" \
  --class-id "class_001" \
  --semester "2026-春季" \
  --hours-per-week 4

# 输出:
# ✅ 教学任务已分配
# ├─ 教师：王老师
# ├─ 课程：电商运营实务
# ├─ 班级：电商运营 2301 班
# └─ 周课时：4 学时
```

---

## 五、学生管理模块 (student)

### 5.1.1 创建学生

```bash
stigmergy eb-edu student create \
  --username "zhangsan2023" \
  --password "******" \
  --name "张三" \
  --pinyin "zhangsan" \
  --email "zhangsan@student.edu.cn" \
  --phone "13900139000" \
  --school-id "school_001"

# 输出:
# ✅ 学生创建成功
# ├─ 学号：2023001
# ├─ 姓名：张三
# └─ 班级：待分配
```

### 5.1.2 批量导入学生

```bash
stigmergy eb-edu student import-batch \
  --school-id "school_001" \
  --file "./students_2023.xlsx" \
  --format "姓名，身份证号，手机号，班级"

# 输出:
# ✅ 成功导入 540 名学生
# ├─ 电商运营 2301 班：45 人 ✅
# ├─ 电商运营 2302 班：45 人 ✅
# ├─ 视觉设计 2301 班：40 人 ✅
# └─ ... (其他班级)
```

### 5.1.3 分配班级

```bash
stigmergy eb-edu student assign-class \
  --student-id "student_001" \
  --class-id "class_001"

# 输出:
# ✅ 已成功分配班级
# ├─ 学生：张三
# ├─ 班级：电商运营 2301 班
# └─ 班主任：王老师
```

---

## 六、班级管理模块 (class)

### 6.1.1 创建班级

```bash
stigmergy eb-edu class create \
  --name "电商运营 2301 班" \
  --grade "2023 级" \
  --school-id "school_001" \
  --teacher-id "teacher_001" \
  --max-students 45 \
  --description "培养跨境电商运营人才"

# 输出:
# ✅ 班级创建成功
# ├─ 班级 ID: class_001
# ├─ 名称：电商运营 2301 班
# ├─ 班主任：王老师
# ├─ 最大人数：45 人
# └─ 当前人数：0 人
```

### 6.1.2 班级列表

```bash
# 教师查看所教班级
stigmergy eb-edu class list \
  --teacher-id "teacher_001"

# 输出:
# 📚 王老师 所教班级
# ├─ 电商运营 2301 班 (班主任) - 45/45 人
# └─ 电商运营 2302 班 (任课教师) - 45/45 人

# 学生查看所在班级
stigmergy eb-edu class list \
  --student-id "student_001"

# 输出:
# 🏫 张三 所在班级
# └─ 电商运营 2301 班 (班主任：王老师)
```

### 6.1.3 班级详情

```bash
stigmergy eb-edu class get \
  --class-id "class_001"

# 输出:
# 📖 班级详情
# ├─ 班级名称：电商运营 2301 班
# ├─ 班主任：王老师
# ├─ 学生人数：45/45 人
# ├─ 课程表：
# │   ├─ 周一：电商运营实务 (王老师)
# │   ├─ 周二：视觉设计基础 (李老师)
# │   └─ ...
# └─ 实训项目：
#     ├─ 商品上架实训 (进行中)
#     └─ 店铺装修实训 (未开始)
```

### 6.1.4 学生加入班级

```bash
stigmergy eb-edu class join \
  --class-id "class_001" \
  --student-id "student_001"

# 输出:
# ✅ 已成功加入班级
# ├─ 班级：电商运营 2301 班
# ├─ 班主任：王老师
# └─ 同学人数：45/45 人
```

---

## 七、实训项目模块 (project)

### 7.1.1 创建实训项目

```bash
stigmergy eb-edu project create \
  --title "商品上架实训 - 跨境电商平台" \
  --class-id "class_001" \
  --teacher-id "teacher_001" \
  --type "individual" \
  --deadline "2026-04-10 23:59" \
  --description "在 Medusa 平台完成 10 件商品上架" \
  --requirements "1. 至少 10 件商品;2. 图片清晰;3. 描述完整" \
  --max-score 100

# 输出:
# ✅ 实训项目已创建
# ├─ 项目 ID: project_001
# ├─ 标题：商品上架实训 - 跨境电商平台
# ├─ 截止日期：2026-04-10 23:59
# ├─ 提交方式：个人提交
# └─ 评分标准：自动评分 + 教师审核
```

### 7.1.2 提交实训成果

```bash
stigmergy eb-edu project submit \
  --project-id "project_001" \
  --student-id "student_001" \
  --files "./submission.zip" \
  --comment "老师，我完成了 10 件商品上架，请查收"

# 输出:
# ✅ 实训成果已提交
# ├─ 提交时间：2026-04-09 20:30
# ├─ 商品数量：10 件
# ├─ 状态：待评分
# └─ 评语：老师，我完成了 10 件商品上架，请查收
```

### 7.1.3 自动评分

```bash
stigmergy eb-edu project auto-grade \
  --project-id "project_001" \
  --criteria "product_count:10,image_quality:yes,description:complete"

# 输出:
# ✅ 自动评分完成
# ├─ 张三：95 分 (10 件商品，图片清晰，描述完整) ✅
# ├─ 李四：88 分 (10 件商品，图片一般) ✅
# └─ 王五：60 分 (8 件商品，逾期) ⚠️
```

### 7.1.4 手动审核

```bash
stigmergy eb-edu project review \
  --project-id "project_001" \
  --student-id "student_001" \
  --score 95 \
  --comment "优秀！商品图片清晰，描述详细。继续保持！"

# 输出:
# ✅ 审核完成
# ├─ 学生：张三
# ├─ 得分：95/100
# └─ 评语：优秀！商品图片清晰，描述详细。继续保持！
```

---

## 八、Medusa 平台集成模块 (medusa)

### 8.1.1 创建商品

```bash
stigmergy eb-edu medusa product create \
  --title "夏季连衣裙" \
  --price 199.00 \
  --category "女装" \
  --images "./dress_001.jpg" \
  --description "夏季新款连衣裙，透气舒适" \
  --sku "DRESS-001" \
  --inventory 100

# 输出:
# ✅ 商品创建成功
# ├─ 商品 ID: prod_001
# ├─ 标题：夏季连衣裙
# ├─ 价格：¥199.00
# └─ 库存：100 件
```

### 8.1.2 批量导入商品

```bash
stigmergy eb-edu medusa product import-batch \
  --file "./products.xlsx" \
  --format "标题，价格，类别，图片，描述，库存"

# 输出:
# ✅ 成功导入 50 件商品
# ├─ 夏季连衣裙 - ¥199.00 ✅
# ├─ 冬季羽绒服 - ¥599.00 ✅
# └─ ... (48 件)
```

### 8.1.3 创建订单

```bash
stigmergy eb-edu medusa order create \
  --customer-id "cust_001" \
  --items "prod_001:2,prod_002:1" \
  --shipping-address "广东省广州市..."

# 输出:
# ✅ 订单创建成功
# ├─ 订单 ID: order_001
# ├─ 商品：夏季连衣裙 x2
# ├─ 总额：¥997.00
# └─ 状态：待发货
```

---

## 九、通知消息模块 (notification)

### 9.1.1 发送通知

```bash
stigmergy eb-edu notification send \
  --class-id "class_001" \
  --type "project_assigned" \
  --message "新的实训任务已发布：商品上架实训，请于 4 月 10 日前完成"

# 输出:
# ✅ 通知已发送
# └─ 已送达：45 名学生
```

### 9.1.2 查看通知

```bash
stigmergy eb-edu notification list \
  --student-id "student_001" \
  --unread-only

# 输出:
# 📬 未读通知
# ├─ [实训] 商品上架实训已发布 (王老师) - 刚刚
# ├─ [考试] 期末考试安排通知 (教务处) - 昨天
# └─ [系统] 系统维护通知 (管理员) - 3 天前
```

---

## 十、报表统计模块 (report)

### 10.1.1 学生成绩报表

```bash
stigmergy eb-edu report student-grade \
  --student-id "student_001" \
  --semester "2026-春季"

# 输出:
# 📊 张三 - 2026 春季学期成绩单
# ├─ 电商运营实务：95 分 ✅
# ├─ 视觉设计基础：88 分 ✅
# ├─ 客户服务实务：92 分 ✅
# └─ 平均分：91.7 分
```

### 10.1.2 班级统计报表

```bash
stigmergy eb-edu report class-stats \
  --class-id "class_001" \
  --semester "2026-春季"

# 输出:
# 📊 电商运营 2301 班 - 学期统计
# ├─ 学生人数：45 人
# ├─ 平均出勤率：96%
# ├─ 平均成绩：87.5 分
# ├─ 实训完成数：48/48
# └─ 优秀率：35%
```

---

## 十一、跨系统 CLI 集成

### 11.1 与 Stigmergy 框架集成

```bash
# 调用其他 CLI 工具
stigmergy qwen "分析这个学生的实训表现" \
  --student-id "student_001" \
  --project-id "project_001"

# 调用 CodeBuddy 生成代码
stigmergy codebuddy "生成商品上架的 Python 脚本" \
  --platform "medusa" \
  --output "./upload_products.py"
```

### 11.2 与外部系统集成

```bash
# 导出到 Excel
stigmergy eb-edu export excel \
  --type "student-list" \
  --class-id "class_001" \
  --output "./students.xlsx"

# 导入从 Excel
stigmergy eb-edu import excel \
  --type "student-list" \
  --file "./students.xlsx" \
  --school-id "school_001"

# API 调用
stigmergy eb-edu api call \
  --endpoint "/api/v1/classes" \
  --method "GET" \
  --params "schoolId=school_001"
```

---

## 十二、错误处理

### 12.1 错误码规范

| 错误码 | 说明 | 处理方式 |
|--------|------|---------|
| `AUTH_001` | 用户名或密码错误 | 检查凭证 |
| `AUTH_002` | Token 过期 | 刷新 Token |
| `AUTH_003` | 权限不足 | 联系管理员 |
| `USER_001` | 用户不存在 | 检查用户 ID |
| `USER_002` | 用户名已存在 | 更换用户名 |
| `CLASS_001` | 班级不存在 | 检查班级 ID |
| `CLASS_002` | 班级已满员 | 联系管理员 |
| `PROJECT_001` | 项目不存在 | 检查项目 ID |
| `PROJECT_002` | 已逾期 | 联系教师 |

### 12.2 错误输出示例

```bash
# 权限不足
❌ 错误：权限不足 [AUTH_003]
   说明：学生无权创建班级
   建议：请联系教师或管理员

# 用户不存在
❌ 错误：用户不存在 [USER_001]
   说明：未找到用户 ID: user_999
   建议：检查用户 ID 是否正确
```

---

## 十三、最佳实践

### 13.1 命令使用规范

```bash
# ✅ 好的做法
stigmergy eb-edu auth login --username "wanglaoshi" --school-id "school_001"

# ❌ 不好的做法（缺少必要参数）
stigmergy eb-edu auth login --username "wanglaoshi"
```

### 13.2 批量操作

```bash
# 使用批量导入而不是单个创建
stigmergy eb-edu student import-batch --file "./students.xlsx"

# 而不是
stigmergy eb-edu student create --name "张三" ...
stigmergy eb-edu student create --name "李四" ...
# ... 重复 540 次
```

### 13.3 错误处理

```bash
# 添加错误处理
stigmergy eb-edu project submit \
  --project-id "project_001" \
  --student-id "student_001" \
  --files "./submission.zip" \
  || echo "提交失败，请检查网络连接"
```

---

**文档版本**: v1.0  
**创建日期**: 2026-03-30  
**维护者**: 电商 AI 实训平台开发团队  
**更新周期**: 每月更新
