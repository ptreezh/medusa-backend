/**
 * 批量学生账户导入脚本
 * 用途: 教师一键导入班级学生，自动创建账户、分配分组、初始化店铺
 * 使用: node scripts/import-students.js --file students.csv --teacher teacher@training.local
 */

const { Medusa } = require('@medusajs/medusa');
const { User, Customer } = require('@medusajs/medusa/dist/models');
const bcrypt = require('bcryptjs');
const fs = require('fs');
const path = require('path');

const DEFAULT_PASSWORD = 'Training@123'; // 默认密码

/**
 * 批量导入学生
 * @param {string} csvFile - CSV文件路径
 * @param {string} teacherId - 教师ID
 * @returns {Promise<{success: number, failed: number}>}
 */
async function importStudents(csvFile, teacherId) {
  const data = parseCSV(csvFile);
  const results = { success: 0, failed: 0 };
  
  for (const student of data) {
    try {
      // 1. 创建用户账户
      const user = await createUser({
        email: student.email,
        firstName: student.firstName,
        lastName: student.lastName,
        role: 'user',
        metadata: {
          role: 'student',
          studentId: student.studentId,
          class: student.class,
          group: student.group
        }
      });
      
      // 2. 创建客户记录(用于店铺绑定)
      const customer = await createCustomer({
        email: student.email,
        firstName: student.firstName,
        lastName: student.lastName,
        metadata: {
          studentId: student.studentId,
          group: student.group,
          teacherId
        }
      });
      
      // 3. 分配到分组
      await assignToGroup(customer.id, student.group);
      
      // 4. 创建实训店铺(可选)
      if (student.createStore === 'true') {
        await createStudentStore(customer.id, student.group);
      }
      
      results.success++;
      console.log(`✓ ${student.email}`);
    } catch (error) {
      results.failed++;
      console.error(`✗ ${student.email}: ${error.message}`);
    }
  }
  
  return results;
}

/**
 * 创建用户
 */
async function createUser(data) {
  const userRepo = app.manager.getRepository(User);
  const hashedPassword = await bcrypt.hash(DEFAULT_PASSWORD, 10);
  
  const user = userRepo.create({
    email: data.email,
    first_name: data.firstName,
    last_name: data.lastName,
    password_hash: hashedPassword,
    role: data.role,
    metadata: data.metadata
  });
  
  return userRepo.save(user);
}

/**
 * 创建客户
 */
async function createCustomer(data) {
  const customerRepo = app.manager.getRepository(Customer);
  
  const customer = customerRepo.create({
    email: data.email,
    first_name: data.firstName,
    last_name: data.lastName,
    metadata: data.metadata
  });
  
  return customerRepo.save(customer);
}

/**
 * 分配到教学分组
 */
async function assignToGroup(customerId, groupName) {
  const groupRepo = app.manager.getRepository(CustomerGroup);
  
  let group = await groupRepo.findOne({ where: { name: groupName } });
  if (!group) {
    group = groupRepo.create({
      name: groupName,
      description: `教学分组: ${groupName}`,
      metadata: { isTeaching: true }
    });
    group = await groupRepo.save(group);
  }
  
  // 关联客户到分组
  return group;
}

/**
 * 为学生创建实训店铺
 */
async function createStudentStore(customerId, groupName) {
  const storeRepo = app.manager.getRepository(Store);
  
  const store = storeRepo.create({
    name: `实训店铺-${groupName}`,
    owner_id: customerId,
    metadata: {
      type: 'training',
      group: groupName,
      status: 'training'
    }
  });
  
  return storeRepo.save(store);
}

/**
 * 解析CSV文件
 */
function parseCSV(filePath) {
  const content = fs.readFileSync(filePath, 'utf-8');
  const lines = content.split('\n').filter(line => line.trim());
  
  const headers = lines[0].split(',').map(h => h.trim());
  
  return lines.slice(1).map(line => {
    const values = line.split(',');
    const obj = {};
    headers.forEach((header, i) => {
      obj[header] = values[i]?.trim();
    });
    return obj;
  });
}

module.exports = { importStudents };