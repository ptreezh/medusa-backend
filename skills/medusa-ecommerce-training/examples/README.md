# Medusa电商培训技能 - 使用示例

## 示例1: 课程体系设计

```python
# 电商培训课程体系
class CourseCurriculum:
    """课程体系设计"""
    
    LEVELS = {
        'beginner': {
            'name': '电商入门',
            'duration': '1周',
            'prerequisites': [],
            'modules': [
                {'name': '电商基础概念', 'hours': 4},
                {'name': '平台规则解读', 'hours': 4},
                {'name': '商品上架实操', 'hours': 8},
                {'name': '基础客服话术', 'hours': 4}
            ]
        },
        'intermediate': {
            'name': '电商进阶',
            'duration': '2周',
            'prerequisites': ['beginner'],
            'modules': [
                {'name': '流量获取技巧', 'hours': 8},
                {'name': '转化率优化', 'hours': 8},
                {'name': '数据分析入门', 'hours': 8},
                {'name': '客户服务升级', 'hours': 8}
            ]
        },
        'advanced': {
            'name': '电商高阶',
            'duration': '3周',
            'prerequisites': ['intermediate'],
            'modules': [
                {'name': '品牌建设', 'hours': 8},
                {'name': '全渠道运营', 'hours': 12},
                {'name': '数据化运营', 'hours': 12},
                {'name': '团队管理', 'hours': 8}
            ]
        }
    }
    
    def create_learning_path(self, student_level, goal):
        """创建学习路径"""
        path = []
        current_level = student_level
        
        while current_level:
            level_data = self.LEVELS[current_level]
            path.append({
                'level': current_level,
                'name': level_data['name'],
                'duration': level_data['duration'],
                'modules': level_data['modules'],
                'estimated_hours': sum(m['hours'] for m in level_data['modules'])
            })
            
            # 根据目标推荐下一阶段
            current_level = self._get_next_level(current_level, goal)
        
        return path
    
    def generate_course_content(self, module):
        """生成课程内容"""
        
        content = {
            'title': module['name'],
            'objectives': self._generate_objectives(module['name']),
            'lessons': self._create_lessons(module['hours']),
            'exercises': self._generate_exercises(module['name']),
            'assessment': self._create_assessment(module['name'])
        }
        
        return content
```

## 示例2: 实战项目设计

```python
# 电商实战项目
class EcommerceProject:
    """实战项目设计"""
    
    PROJECTS = {
        'store_setup': {
            'name': '店铺搭建实战',
            'duration': '1周',
            'objectives': [
                '完成店铺基础设置',
                '设计店铺装修风格',
                '配置支付物流'
            ],
            'tasks': [
                {
                    'day': 1,
                    'task': '市场调研与选品',
                    'output': '选品报告'
                },
                {
                    'day': 2,
                    'task': '注册店铺并认证',
                    'output': '营业执照等资质'
                },
                {
                    'day': 3-4,
                    'task': '商品上架与优化',
                    'output': '10个优化listing'
                },
                {
                    'day': 5,
                    'task': '营销活动设置',
                    'output': '活动策划案'
                }
            ],
            'evaluation': {
                'task_completion': 0.4,
                'output_quality': 0.4,
                'time_management': 0.2
            }
        },
        
        'marketing_campaign': {
            'name': '营销活动策划',
            'duration': '2周',
            'objectives': [
                '制定营销策略',
                '执行推广活动',
                '分析活动效果'
            ],
            'tasks': [
                {
                    'week': 1,
                    'task': '市场分析与目标设定',
                    'output': '营销策划案'
                },
                {
                    'week': 2,
                    'task': '活动执行与优化',
                    'output': '执行报告与数据分析'
                }
            ]
        },
        
        'data_analysis': {
            'name': '数据分析实战',
            'duration': '1周',
            'objectives': [
                '掌握数据指标',
                '搭建数据看板',
                '输出优化建议'
            ]
        }
    }
    
    def assign_project(self, student_id, project_type):
        """分配实战项目"""
        project = self.PROJECTS[project_type]
        
        assignment = {
            'student_id': student_id,
            'project': project,
            'start_date': datetime.now(),
            'due_date': datetime.now() + timedelta(days=self._parse_duration(project['duration'])),
            'status': 'in_progress',
            'milestones': self._create_milestones(project)
        }
        
        return assignment
```

## 示例3: 培训评估体系

```python
# 培训效果评估
class TrainingAssessment:
    """培训评估"""
    
    def assess_student(self, student_id, course_id):
        """评估学员"""
        
        # 理论考核
        theory_score = self._get_theory_score(student_id, course_id)
        
        # 实操考核
        practice_score = self._get_practice_score(student_id, course_id)
        
        # 项目考核
        project_score = self._get_project_score(student_id, course_id)
        
        # 平时表现
        participation_score = self._get_participation_score(student_id, course_id)
        
        # 综合评分
        assessment = {
            'student_id': student_id,
            'course_id': course_id,
            'scores': {
                'theory': theory_score,
                'practice': practice_score,
                'project': project_score,
                'participation': participation_score
            },
            'weights': {
                'theory': 0.3,
                'practice': 0.4,
                'project': 0.2,
                'participation': 0.1
            },
            'final_score': (
                theory_score * 0.3 +
                practice_score * 0.4 +
                project_score * 0.2 +
                participation_score * 0.1
            )
        }
        
        # 能力雷达图数据
        assessment['capabilities'] = self._generate_capability_radar(student_id)
        
        return assessment
    
    def generate_certificate(self, student_id, course_id):
        """生成证书"""
        assessment = self.assess_student(student_id, course_id)
        
        if assessment['final_score'] >= 60:
            certificate = {
                'student_name': self._get_student_name(student_id),
                'course_name': self._get_course_name(course_id),
                'score': assessment['final_score'],
                'issue_date': datetime.now(),
                'certificate_id': self._generate_cert_id(),
                'level': self._determine_level(assessment['final_score'])
            }
            return certificate
        else:
            return {'status': 'failed', 'message': '未通过考核'}
```

## 示例4: 教学互动设计

```python
# 教学互动系统
class InteractiveLearning:
    """教学互动"""
    
    def create_quiz(self, topic, difficulty='medium'):
        """创建测验"""
        
        questions = {
            'easy': [
                {
                    'type': 'choice',
                    'question': '电商平台的核心指标有哪些？',
                    'options': ['PV、UV', 'ROI、转化率', 'GMV、客单价', '以上都是'],
                    'answer': 3
                }
            ],
            'medium': [
                {
                    'type': 'case',
                    'question': '某店铺转化率为1%，低于行业平均3%，请分析原因？',
                    'analysis_framework': [
                        '流量质量分析',
                        '页面体验分析',
                        '价格竞争力分析',
                        '客服响应分析'
                    ],
                    'sample_answer': '需要从...'
                }
            ],
            'hard': [
                {
                    'type': 'simulation',
                    'scenario': '新品上线30天，GMV未达预期，请制定翻盘策略',
                    'deliverable': '完整运营方案',
                    'evaluation_criteria': [
                        {'criterion': '数据诊断', 'weight': 0.2},
                        {'criterion': '策略设计', 'weight': 0.3},
                        {'criterion': '执行计划', 'weight': 0.3},
                        {'criterion': '风险控制', 'weight': 0.2}
                    ]
                }
            ]
        }
        
        return questions.get(difficulty, [])
    
    def setup_live_qa(self, session_id):
        """设置直播问答"""
        
        qa_session = {
            'session_id': session_id,
            'status': 'waiting',
            'questions': [],
            'answered': [],
            'upvotes': {}
        }
        
        return qa_session
    
    def generate_feedback(self, student_id, assessment):
        """生成个性化反馈"""
        
        strengths = []
        weaknesses = []
        suggestions = []
        
        if assessment['scores']['practice'] > 80:
            strengths.append('实操能力强')
        if assessment['scores']['theory'] < 60:
            weaknesses.append('理论基础薄弱')
            suggestions.append('建议复习电商基础理论')
        
        return {
            'summary': f"整体表现{'良好' if assessment['final_score'] >= 60 else '需加强'}",
            'strengths': strengths,
            'weaknesses': weaknesses,
            'suggestions': suggestions,
            'next_steps': self._recommend_next_steps(assessment)
        }
```
