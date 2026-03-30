# 变更日志

所有重要的项目变更都将记录在此文件中。

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)，
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/) 规范。

---

## [2.0.0] - 2026-03-02

### 新增

- **技能体系完善**
  - 新增 AI 客户服务技能 (ai-customer-service)
  - 新增跨境物流管理技能 (cross-border-logistics)
  - 新增社交电商运营技能 (social-commerce-operation)
  - 新增直播电商运营技能 (live-streaming-ecommerce)
  - 新增私域流量运营技能 (private-traffic-operation)
  - 新增 AI 智能营销技能 (ai-marketing-operation)
  - 新增 Medusa 网络营销技能 (medusa-marketing)
  - 新增 Medusa 电商实战培训技能 (medusa-ecommerce-training)

- **标准文档**
  - 创建技能质量标准规范 (SKILL_QUALITY_STANDARD.md)
  - 创建技能整合与生态系统文档 (SKILL_INTEGRATION_AND_ECOSYSTEM.md)
  - 创建课件设计标准 (COURSEWARE_DESIGN.md)
  - 创建学习路径体系 (LEARNING_PATH.md)
  - 创建战略进化规划 (STRATEGIC_EVOLUTION_PLAN.md)
  - 创建首席架构师角色定义 (soul.md)

- **课程体系**
  - 完善基础课程包 (ecommerce-basics)
  - 完善实践课程包 (store-operation, data-operation 等 10 个模块)
  - 建立四阶段渐进式教学法
  - 建立技能评估认证体系

### 优化

- **技能文档质量**
  - 15 个技能目录的 README.md 文档全面重写
  - 所有文档遵循统一的 SKILL_QUALITY_STANDARD 标准
  - 每个文档包含：技能概述、核心能力、技术架构、学习目标、课程模块、教学体系、评估标准、示例代码
  - 补充完整的示例代码和实战案例

- **项目文档**
  - 更新 README.md 反映最新优化成果
  - 更新 ARCHITECTURE.md 完善架构设计
  - 更新 DEPLOYMENT.md 完善部署指南
  - 创建 QWEN.md 开发指南

### 修复

- 修复技能目录结构不一致问题
- 修复文档中的错误链接
- 修复课程映射关系错误

---

## [1.1.0] - 2026-02-27

### 新增

- **功能清单**
  - 创建 feature_list.json
  - 定义 6 个核心功能特性
  - 明确功能优先级和依赖关系

- **课程体系**
  - 创建课程包目录结构 (foundation, practical, professional)
  - 创建电商基础课程包 (ecommerce-basics)
  - 创建 10 个实践课程包
  - 创建案例库目录 (cases)

- **技能系统**
  - 创建 medusa-store-operation 技能
  - 创建 medusa-data-operation 技能
  - 创建 e-commerce-scraper 技能
  - 创建 evolution 自动化进化系统

### 优化

- 更新 task_plan.md 增加多租户需求
- 更新 progress.md 记录详细开发进度
- 创建 THEORY_MAPPING.md 课程理论映射表

---

## [1.0.0] - 2026-02-26

### 新增

- **项目初始化**
  - 创建项目目录结构
  - 创建 README.md 项目说明
  - 创建 ARCHITECTURE.md 架构设计
  - 创建 DEPLOYMENT.md 部署指南

- **顶层设计**
  - 完成平台整体架构设计
  - 完成技能体系设计（核心 4 个 + 专业 12 个）
  - 完成课程包结构设计
  - 完成课时总量规划（240 学时）
  - 完成实施路径规划（6 阶段约 15 周）
  - 完成商业模式设计（3 版本定价策略）

- **多租户架构设计 (V2)**
  - 租户类型定义（超级管理员/学校/院系/教师/学生）
  - 租户隔离方案（数据库级隔离）
  - 学校入口自动生成（域名规则）
  - Banner 风格自动适配（主题配置）
  - 学号导入功能设计（Excel/CSV/JSON）
  - 初始密码规则（姓名拼音）
  - 批发市场对接方案（1688 平台）
  - 运营模式设计（模拟/真实/竞赛）

### 技术选型

- **前端**: Vue3 + Element Plus
- **后端**: Python FastAPI + MySQL / Node.js + Express
- **电商平台**: Medusa (首选) + WooCommerce + PrestaShop
- **部署**: Docker + Kubernetes
- **AI**: Stigmergy 框架 + qwen/codebuddy

---

## 版本规划

### [2.1.0] - 多租户基础版（计划：2026-04）

- 用户认证系统（多租户）
- 租户管理后台
- 主题系统开发
- 教学管理对接

### [2.2.0] - 电商核心功能版（计划：2026-05）

- Medusa 平台集成
- 店铺运营功能
- 批发市场对接
- 支付物流集成

### [2.3.0] - AI 技能增强版（计划：2026-06）

- AI 技能优化升级
- Stigmergy 深度集成
- 智能教学功能
- 教师助手系统

### [2.4.0] - 数据运营版（计划：2026-07）

- 数据收集系统
- 数据分析平台
- 数据可视化
- 数据驱动优化

### [3.0.0] - 商业化发布版（计划：2026-09）

- 商业化功能
- 性能优化
- 安全加固
- 完整文档体系

---

## 变更类型说明

### 新增 (Added)
新功能、新特性、新文档的添加。

### 优化 (Changed)
现有功能的改进、性能优化、体验优化。

### 修复 (Fixed)
Bug 修复、错误修正、文档勘误。

### 弃用 (Deprecated)
即将移除的功能、过时的 API。

### 移除 (Removed)
已移除的功能、废弃的 API。

### 安全 (Security)
安全相关的修复和改进。

---

**更新频率**: 每次版本发布时更新
**维护者**: 首席架构师
**最后更新**: 2026 年 3 月 2 日
