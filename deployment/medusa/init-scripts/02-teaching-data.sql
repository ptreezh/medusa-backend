-- 教学实训增强 - 学生账户批量创建
-- 用途: 一键创建班级学生账户，用于实训考核
-- 执行: docker-compose exec medusa-server node scripts/create-students.js

-- 学生账户模板数据
INSERT INTO users (id, email, first_name, last_name, password_hash, role, metadata)
VALUES 
  -- 教师账户 (Role: admin)
  ('train-teacher-001', 'teacher@training.local', '张', '老师', '$2a$10$xxx', 'admin', '{"role": "teacher", "class": "电商2024-1班"}'),
  
  -- 学生账户示例 (Role: user + student)
  ('train-student-001', 'student001@training.local', '李', '一', '$2a$10$xxx', 'user', '{"role": "student", "student_id": "2024001", "class": "电商2024-1班", "group": "A组"}'),
  ('train-student-002', 'student002@training.local', '王', '二', '$2a$10$xxx', 'user', '{"role": "student", "student_id": "2024002", "class": "电商2024-1班", "group": "A组"}'),
  ('train-student-003', 'student003@training.local', '赵', '三', '$2a$10$xxx', 'user', '{"role": "student", "student_id": "2024003", "class": "电商2024-1班", "group": "B组"}'),
  ('train-student-004', 'student004@training.local', '钱', '四', '$2a$10$xxx', 'user', '{"role": "student", "student_id": "2024004", "class": "电商2024-1班", "group": "B组"}'),
  ('train-student-005', 'student005@training.local', '孙', '五', '$2a$10$xxx', 'user', '{"role": "student", "student_id": "2024005", "class": "电商2024-1班", "group": "C组"}')
ON CONFLICT (email) DO NOTHING;

-- 教学分组
INSERT INTO customer_groups (id, name, description, metadata)
VALUES 
  ('group-a', 'A组', '店铺运营实训组', '{"task": "store-operation", "teacher_id": "train-teacher-001"}'),
  ('group-b', 'B组', '数据运营实训组', '{"task": "data-operation", "teacher_id": "train-teacher-001"}'),
  ('group-c', 'C组', '营销运营实训组', '{"task": "marketing-operation", "teacher_id": "train-teacher-001"}')
ON CONFLICT (id) DO NOTHING;

-- 实训任务配置
INSERT INTO product_tags (value, metadata)
VALUES 
  ('task-store-operation', '{"task_type": "店铺运营", "difficulty": "beginner", "duration": "2课时", "score": 100}'),
  ('task-order-handling', '{"task_type": "订单处理", "difficulty": "intermediate", "duration": "2课时", "score": 100}'),
  ('task-data-analysis', '{"task_type": "数据分析", "difficulty": "advanced", "duration": "4课时", "score": 150}'),
  ('task-marketing-campaign', '{"task_type": "营销活动", "difficulty": "intermediate", "duration": "3课时", "score": 120}')
ON CONFLICT (value) DO NOTHING;

-- 输出完成
SELECT '教学账户初始化完成' AS status;
