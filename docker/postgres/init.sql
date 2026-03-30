-- 数据库初始化脚本
-- 创建扩展
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 创建学校表
CREATE TABLE IF NOT EXISTS schools (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    code VARCHAR(50) UNIQUE NOT NULL,
    logo TEXT,
    banner TEXT,
    theme_color VARCHAR(7) DEFAULT '#2563EB',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 创建初始学校
INSERT INTO schools (id, name, code, logo, banner, theme_color)
VALUES (
    '00000000-0000-0000-0000-000000000001',
    '测试学校',
    'school_001',
    NULL,
    NULL,
    '#2563EB'
) ON CONFLICT (code) DO NOTHING;

-- 创建用户表
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    username VARCHAR(50) NOT NULL,
    password VARCHAR(255) NOT NULL,
    name VARCHAR(100) NOT NULL,
    pinyin VARCHAR(100),
    email VARCHAR(255),
    phone VARCHAR(20),
    role VARCHAR(20) NOT NULL DEFAULT 'STUDENT',
    school_id UUID NOT NULL REFERENCES schools(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(school_id, username)
);

-- 创建班级表
CREATE TABLE IF NOT EXISTS classes (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) NOT NULL,
    grade VARCHAR(20) NOT NULL,
    school_id UUID NOT NULL REFERENCES schools(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(school_id, name)
);

-- 创建班级 - 学生关联表
CREATE TABLE IF NOT EXISTS class_students (
    class_id UUID NOT NULL REFERENCES classes(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    PRIMARY KEY (class_id, user_id)
);

-- 创建索引
CREATE INDEX idx_users_school_id ON users(school_id);
CREATE INDEX idx_users_username ON users(username);
CREATE INDEX idx_classes_school_id ON classes(school_id);

-- 插入测试数据
INSERT INTO users (id, username, password, name, pinyin, email, role, school_id)
VALUES (
    '11111111-1111-1111-1111-111111111111',
    'admin',
    '$2b$10$example_hash', -- 需要替换为实际的 bcrypt 哈希
    '系统管理员',
    'xitongguanliyuan',
    'admin@example.com',
    'ADMIN',
    '00000000-0000-0000-0000-000000000001'
) ON CONFLICT (username) DO NOTHING;
