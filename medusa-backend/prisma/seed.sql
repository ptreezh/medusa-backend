-- 种子用户数据
-- 用于初始测试的用户账号

-- 注意：密码需要使用 bcrypt 加密
-- 以下是加密后的密码哈希（密码为：Admin@123）
-- $2b$10$example_hash_here

-- 插入超级管理员
INSERT INTO users (id, username, password, name, pinyin, email, role, school_id, created_at, updated_at)
VALUES (
    '11111111-1111-1111-1111-111111111111',
    'admin',
    '$2b$10$example_hash_here',
    '系统管理员',
    'xitongguanliyuan',
    'admin@example.com',
    'ADMIN',
    '00000000-0000-0000-0000-000000000001',
    NOW(),
    NOW()
) ON CONFLICT (username) DO NOTHING;

-- 插入测试学校管理员
INSERT INTO users (id, username, password, name, pinyin, email, role, school_id, created_at, updated_at)
VALUES (
    '22222222-2222-2222-2222-222222222222',
    'school_admin',
    '$2b$10$example_hash_here',
    '学校管理员',
    'xuexiaoguanliyuan',
    'school@example.com',
    'SCHOOL_ADMIN',
    '00000000-0000-0000-0000-000000000001',
    NOW(),
    NOW()
) ON CONFLICT (username) DO NOTHING;

-- 插入测试教师
INSERT INTO users (id, username, password, name, pinyin, email, role, school_id, created_at, updated_at)
VALUES (
    '33333333-3333-3333-3333-333333333333',
    'teacher',
    '$2b$10$example_hash_here',
    '张老师',
    'zhanglaoshi',
    'teacher@example.com',
    'TEACHER',
    '00000000-0000-0000-0000-000000000001',
    NOW(),
    NOW()
) ON CONFLICT (username) DO NOTHING;

-- 插入测试学生
INSERT INTO users (id, username, password, name, pinyin, email, role, school_id, created_at, updated_at)
VALUES (
    '44444444-4444-4444-4444-444444444444',
    'student',
    '$2b$10$example_hash_here',
    '李学生',
    'lixuesheng',
    'student@example.com',
    'STUDENT',
    '00000000-0000-0000-0000-000000000001',
    NOW(),
    NOW()
) ON CONFLICT (username) DO NOTHING;

-- 插入测试班级
INSERT INTO classes (id, name, grade, school_id, created_at, updated_at)
VALUES (
    '55555555-5555-5555-5555-555555555555',
    '电商 1 班',
    '2023 级',
    '00000000-0000-0000-0000-000000000001',
    NOW(),
    NOW()
) ON CONFLICT (school_id, name) DO NOTHING;

-- 关联学生到班级
INSERT INTO class_students (class_id, user_id)
VALUES (
    '55555555-5555-5555-5555-555555555555',
    '44444444-4444-4444-4444-444444444444'
) ON CONFLICT (class_id, user_id) DO NOTHING;
