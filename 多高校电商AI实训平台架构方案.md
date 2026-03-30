# 多高校电商AI实训平台架构方案

## 一，系统架构总览

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        平台超级管理端（Platform）                        │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  │
│  │ 高校管理   │  │ 平台配置   │  │ 超级统计   │  │ 系统运维   │  │
│  │ 高校入驻  │  │ 全局设置   │  │ 数据大盘   │  │ 监控运维   │  │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘  │
└────────────────────────────────┬────────────────────────────────────────┘
                                 │
        ┌─────────────────────────┼─────────────────────────┐
        │                         │                         │
   ┌────▼─────┐            ┌────▼─────┐            ┌────▼─────┐
   │ 高校A    │            │ 高校B    │            │ 高校C    │
   │ 实训平台 │            │ 实训平台 │            │ 实训平台 │
   └────┬─────┘            └────┬─────┘            └────┬─────┘
        │                        │                        │
   ┌────▼────────────┐    ┌────▼────────────┐    ┌────▼────────────┐
   │  电商学院       │    │  国际商务学院   │    │  经济管理学院   │
   │  ┌──────────┐  │    │  ┌──────────┐  │    │  ┌──────────┐  │
   │  │ 电商1班  │  │    │  │ 跨境电商1班│  │    │  │ 电商2班  │  │
   │  │ 电商2班  │  │    │  │ 跨境电商2班│  │    │  │ 国商1班  │  │
   │  └──────────┘  │    │  └──────────┘  │    │  └──────────┘  │
   └─────────────────┘    └─────────────────┘    └─────────────────┘
```

---

## 二，技术选型

| 层级 | 技术选型 | 说明 |
|------|----------|------|
| 核心电商引擎 | Medusa V2 | 开源免费，模块化架构 |
| 数据库 | PostgreSQL | 支持多Schema数据隔离 |
| 缓存/队列 | Redis | 内置支持 |
| 前端Admin | React (Medusa UI) | 可扩展 |
| 自定义Module | TypeScript | 无创扩展 |
| 工作流 | Medusa Workflows | 自动化 |
| 部署 | Docker | 教学环境 |

---

## 三，核心功能

### 3.1 多高校管理

- 高校入驻审核
- 配额管理（学生数/班级数/存储空间）
- 数据隔离（Schema级）
- 独立域名/主题定制

### 3.2 多教学班级

- 班级创建/配置
- 学期管理（开课/结课）
- 教师分配
- 学生批量导入

### 3.3 多商户（每个学生独立店铺）

- 批量创建学生+Store
- 店铺模板复制
- 批量冻结/解冻
- 毕业移出监控

### 3.4 任务布置系统

- 任务类型：商品上架/订单处理/客服对话/营销活动/数据分析/考试
- 批量发布到班级/专业/学院
- 自动检查+人工评分
- 评分细则配置

### 3.5 成绩管理

- 成绩录入/批量评分
- 加权总分计算
- GPA计算
- 成绩导出（Excel/PDF）
- 成绩分析统计

---

## 四，数据模型

### 4.1 高校（University）

```typescript
interface University {
  id: string;
  code: string;                    // 高校代码
  name: string;                     // 高校名称
  short_name: string;               // 简称
  logo?: string;                    // 校徽
  domain: string;                   // 独立域名
  status: 'pending' | 'active' | 'suspended';
  
  quotas: {
    max_students: number;           // 最大学生数
    max_teachers: number;           // 最大教师数
    max_classes: number;            // 最大班级数
    max_concurrent: number;         // 最大并发数
    storage_gb: number;             // 存储空间GB
  };
  
  config: {
    sso_enabled: boolean;           // 是否启用SSO
    sso_provider?: string;          // SSO提供商
    custom_domain?: string;         // 自定义域名
    theme_color: string;            // 主题色
  };
}
```

### 4.2 班级（TeachingClass）

```typescript
interface TeachingClass {
  id: string;
  university_id: string;             // 所属高校
  college_id?: string;              // 所属学院
  major_id?: string;                // 所属专业
  
  name: string;                     // 班级名称
  academic_year: string;             // 学年
  semester: string;                 // 学期
  
  course_id: string;                // 关联课程
  teacher_ids: string[];            // 主讲教师
  
  start_date: Date;                 // 开课日期
  end_date: Date;                   // 结课日期
  
  status: 'draft' | 'open' | 'active' | 'completed' | 'archived';
}
```

### 4.3 学生（Student）

```typescript
interface Student {
  id: string;
  university_id: string;             // 所属高校
  class_id: string;                  // 所属班级
  
  student_number: string;            // 学号
  name: string;                      // 姓名
  email: string;                     // 邮箱
  
  store_id: string;                 // Medusa Store ID
  
  account: {
    status: 'active' | 'frozen' | 'graduated' | 'expelled';
    freeze_reason?: string;
    freeze_date?: Date;
    graduation_date?: Date;
  };
  
  monitor: {
    enabled: boolean;                // 是否在教学监控中
    alert_threshold?: number;        // 预警阈值
    last_activity?: Date;
  };
}
```

### 4.4 实训任务（TrainingTask）

```typescript
interface TrainingTask {
  id: string;
  university_id: string;
  course_id: string;
  
  title: string;                     // 任务标题
  description: string;               // 任务描述
  
  type: 
    | 'product_listing'              // 商品上架
    | 'order_handling'               // 订单处理
    | 'customer_service'             // 客服对话
    | 'marketing_campaign'           // 营销活动
    | 'data_analysis'               // 数据分析
    | 'store_setup'                  // 店铺搭建
    | 'competition'                  // 竞赛任务
    | 'exam'                         // 考试
    | 'custom';                      // 自定义
  
  criteria: {
    required: boolean;                // 是否必做
    weight: number;                  // 权重%
    passing_score: number;           // 及格分
    max_score: number;               // 最高分
  };
  
  schedule: {
    start_at: Date;                  // 开始时间
    end_at: Date;                    // 截止时间
    allow_late: boolean;             // 是否允许迟交
    late_penalty?: number;           // 迟交扣分%/天
  };
  
  status: 'draft' | 'published' | 'active' | 'completed';
}
```

---

## 五，核心API

### 5.1 平台管理端

| API | 功能 | 权限 |
|-----|------|------|
| POST /admin/platform/universities | 创建高校 | 平台管理员 |
| GET /admin/platform/universities | 高校列表 | 平台管理员 |
| PUT /admin/platform/universities/:id/quotas | 修改配额 | 平台管理员 |
| POST /admin/platform/universities/:id/suspend | 停用高校 | 平台管理员 |

### 5.2 高校管理端

| API | 功能 | 权限 |
|-----|------|------|
| POST /admin/university/teachers | 创建教师 | 高校管理员 |
| POST /admin/university/classes | 创建班级 | 高校管理员 |
| POST /admin/university/students/batch | 批量导入学生 | 高校管理员 |
| GET /admin/university/stats | 高校统计 | 高校管理员 |

### 5.3 教学任务API

| API | 功能 | 权限 |
|-----|------|------|
| POST /admin/courses/:id/tasks | 创建任务 | 教师 |
| POST /admin/tasks/:id/publish | 发布任务 | 教师 |
| POST /admin/tasks/:id/assign | 分配任务 | 教师 |
| GET /admin/tasks/:id/submissions | 查看提交 | 教师 |
| POST /admin/tasks/:id/submissions/:sid/grade | 评分 | 教师 |
| POST /admin/tasks/batch-grade | 批量评分 | 教师 |

### 5.4 成绩管理API

| API | 功能 | 权限 |
|-----|------|------|
| GET /admin/classes/:id/grades | 班级成绩 | 教师 |
| GET /admin/students/:id/grades | 学生成绩 | 教师/学生 |
| POST /admin/classes/:id/grades/finalize | 确认最终成绩 | 教师 |
| GET /admin/classes/:id/grades/export | 导出成绩单 | 教师 |

---

## 六，批量操作

### 6.1 批量创建学生+店铺

```typescript
POST /admin/education/batch-create-students
{
  "class_id": "cls_001",
  "students": [
    {"student_number": "2024001", "name": "张三", "email": "zhangsan@stu.edu.cn"},
    {"student_number": "2024002", "name": "李四", "email": "lisi@stu.edu.cn"}
  ],
  "store_template": {
    "include_products": true,
    "include_orders": false
  }
}
```

### 6.2 CSV导入

支持CSV格式批量导入学生：

```csv
student_number,name,email,class_name
2024001,张三,zhangsan@stu.edu.cn,电商2024-1
2024002,李四,lisi@stu.edu.cn,电商2024-1
2024003,王五,wangwu@stu.edu.cn,跨境2024-1
```

### 6.3 批量冻结/解冻

```typescript
// 批量冻结
POST /admin/education/batch-freeze-students
{
  "student_ids": ["stu_001", "stu_002"],
  "reason": "学期结束批量冻结"
}

// 批量移出监控（毕业）
POST /admin/education/batch-remove-monitor
{
  "student_ids": ["stu_001", "stu_002"],
  "graduation_date": "2025-06-30"
}
```

---

## 七，工作流自动化

### 7.1 学期开课工作流

1. 创建班级
2. 分配教师
3. 批量创建学生和店铺
4. 复制店铺模板
5. 发送欢迎邮件

### 7.2 布置任务工作流

1. 获取任务
2. 获取目标学生
3. 创建任务分配记录
4. 更新任务统计
5. 发送通知

### 7.3 学期结束归档工作流

1. 导出所有店铺数据
2. 打包存档
3. 批量冻结/毕业处理
4. 移出教学监控
5. 通知教师

---

## 八，用户角色权限

| 角色 | 平台管理 | 高校管理 | 班级管理 | 任务管理 | 成绩管理 | 店铺管理 |
|------|----------|----------|----------|----------|----------|----------|
| 平台超级管理员 | 全部 | - | - | - | - | - |
| 高校管理员 | 只读 | 全部 | 全部 | 全部 | 全部 | 查看 |
| 院长/系主任 | - | 查看 | 全部 | 全部 | 全部 | - |
| 主讲教师 | - | - | 管理 | 全部 | 全部 | 查看 |
| 助教 | - | - | 协助 | 查看/批改 | 查看 | - |
| 学生 | - | - | 查看任务 | 提交 | 查看自己 | 运营自己的 |

---

## 九，数据隔离方案

```
                    ┌────────────────────────┐
                    │   Platform Schema      │
                    │   (平台配置)           │
                    └───────────┬────────────┘
                                │
        ┌───────────────────────┼───────────────────────┐
        │                       │                       │
   ┌────▼─────┐           ┌────▼─────┐           ┌────▼─────┐
   │ hdu_db   │           │ zju_db   │           │ njue_db  │
   │ 杭电     │           │ 浙大     │           │ 南审     │
   │ Schema   │           │ Schema   │           │ Schema   │
   └────┬─────┘           └────┬─────┘           └────┬─────┘
        │                       │                       │
   ┌────▼────────────┐    ┌────▼────────────┐    ┌────▼────────────┐
   │ university_id=1 │    │ university_id=2 │    │ university_id=3 │
   ├─────────────────┤    ├─────────────────┤    ├─────────────────┤
   │ 电商学院        │    │ 国际商学院      │    │ 经济学院        │
   │ ├─ 电商1班     │    │ ├─ 跨境电商1班  │    │ ├─ 电商1班     │
   │ └─ 电商2班     │    │ └─ 国商1班      │    │ └─ 国商1班     │
   └─────────────────┘    └─────────────────┘    └─────────────────┘
```

---

## 十，功能模块清单

### 10.1 平台管理端

- 高校管理（入驻审核/配额/配置/统计）
- 平台配置（全局参数/主题/功能开关）
- 超级统计（高校排行/总数/健康度）
- 系统运维（监控/日志/备份）

### 10.2 高校管理端

- 教师管理（账号/批量导入/权限）
- 班级管理（创建/配置/学期）
- 课程管理（模板/任务库）
- 学生管理（学籍/冻结/毕业）
- 数据统计（成绩分布/完成率/工作负载）

### 10.3 教学端（教师）

- 我的班级（概览/学生/店铺监控）
- 任务管理（创建/模板/发布/统计）
- 批改中心（待批改/批量评分/评分标准）
- 成绩管理（录入/确认/导出/分析）
- 通讯中心（通知/邮件）

### 10.4 学习端（学生）

- 任务大厅（我的任务/可接任务/排行榜）
- 任务执行（详情/提交/查看反馈）
- 我的店铺（管理/商品/订单/分析）
- 成绩单（查询/评语/排名）
- 个人中心（设置/信息）

---

## 十一，实施计划

| 阶段 | 时间 | 内容 |
|------|------|------|
| 阶段一 | 3周 | 基础平台：高校/班级/学生CRUD，基础权限 |
| 阶段二 | 2周 | 任务系统：任务创建/发布/提交 |
| 阶段三 | 2周 | 成绩系统：评分/汇总/导出 |
| 阶段四 | 1周 | 工作流自动化/通知/归档 |
| 阶段五 | 2周 | 多校隔离：Schema级数据隔离 |
| 阶段六 | 2周 | SSO/教务系统对接 |
| 阶段七 | 1周 | 性能优化/UI美化/测试 |

---

## 十二，部署架构

```
┌─────────────────────────────────────────────────────────────────┐
│                        负载均衡                                  │
│                      (Nginx/云LB)                               │
└───────────────────────────┬─────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
   ┌────▼─────┐       ┌────▼─────┐       ┌────▼─────┐
   │ App 1    │       │ App 2    │       │ App 3    │
   │ (容器)   │       │ (容器)   │       │ (容器)   │
   └────┬─────┘       └────┬─────┘       └────┬─────┘
        │                   │                   │
        └───────────────────┼───────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
   ┌────▼─────┐       ┌────▼─────┐       ┌────▼─────┐
   │Primary   │       │Replica   │       │Replica   │
   │PostgreSQL│◄────►│PostgreSQL│       │PostgreSQL│
   │ (主库)   │ 同步  │ (从库1)   │       │ (从库2)   │
   └──────────┘       └──────────┘       └──────────┘
                            │
                     ┌──────▼──────┐
                     │   Redis     │
                     │  缓存/队列  │
                     └─────────────┘
```

---

## 十三，成本估算

### 13.1 单高校部署（30人班级）

| 项目 | 规格 | 月成本 |
|------|------|--------|
| 云服务器 | 4核8G | 约150元 |
| 数据库 | PostgreSQL云 | 约100元 |
| 存储 | 50GB | 约50元 |
| 带宽 | 100Mbps | 约100元 |
| **合计** | | **约400元/月** |

### 13.2 多高校平台部署

| 项目 | 规格 | 月成本 |
|------|------|--------|
| 云服务器 | 8核16G | 约300元 |
| 数据库 | PostgreSQL集群 | 约300元 |
| Redis | 集群 | 约150元 |
| 对象存储 | 100GB | 约100元 |
| 带宽 | 200Mbps | 约200元 |
| **合计** | | **约1050元/月** |

---

## 十四，总结

本方案基于Medusa V2构建，采用无创扩展方式，通过自定义Module和Admin扩展实现教学管理功能，完全满足：

- ✅ 多高校独立管理
- ✅ 多教学班级创建
- ✅ 多商户（每个学生独立Store）
- ✅ 任务布置与自动分发
- ✅ 成绩汇总与考核
- ✅ 批量冻结/毕业移出监控
- ✅ 数据Schema级隔离

---

*文档版本：v1.0*  
*生成时间：2026-02-26*
