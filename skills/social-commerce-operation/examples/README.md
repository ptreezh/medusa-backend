# 社交电商运营技能 - 使用示例

## 示例1: 小红书种草笔记

```python
# 小红书种草内容生成
class XiaohongshuContentGenerator:
    """小红书内容生成器"""
    
    def generate_product_post(self, product):
        """生成产品种草笔记"""
        
        # 标题模板
        title_templates = [
            "{adj}！{product}使用一个月真实感受",
            "姐妹们！{product}真的绝绝子",
            "入手{product}半年后，我后悔了...",
            "{adj}！{product}使用报告",
            "{$topic}必看！{product}选购指南"
        ]
        
        # 正文结构
        content_structure = {
            'hook': [
                "姐妹们！今天必须给你们安利这个{product}！",
                "上次分享了{product}，评论区都在问...",
                "用了半年的{product}，今天来交作业了！"
            ],
            'body': [
                "📍 使用场景：{scenes}",
                "✨ 亮点：{highlights}",
                "📝 真实使用感受：{experience}",
                "💰 性价比：{value}"
            ],
            'cta': [
                "❤️ 喜欢的话点个赞再走~",
                "📎 链接在评论区，自取不谢！",
                "有问题评论区见！"
            ]
        }
        
        # 生成内容
        title = random.choice(title_templates).format(
            adj=self._generate_adj(product),
            product=product['name'],
            topic=product.get('topic', '')
        )
        
        body = '\n\n'.join([
            random.choice(content_structure['hook']).format(**product),
            random.choice(content_structure['body']).format(**product),
            random.choice(content_structure['cta'])
        ])
        
        # 生成标签
        tags = self._generate_tags(product)
        
        return {
            'title': title,
            'content': body,
            'tags': tags,
            'images': self._select_images(product)
        }
    
    def optimize_for_algorithm(self, content):
        """算法优化"""
        # 检查关键词密度
        keywords = self._extract_keywords(content)
        
        # 优化建议
        suggestions = []
        
        if len(content['title']) < 20:
            suggestions.append('标题可增加关键词提升搜索曝光')
        
        if len(content['tags']) < 5:
            suggestions.append('建议添加更多相关标签')
        
        if not any(emoji in content['content'] for emoji in ['📍', '✨', '💰']):
            suggestions.append('正文增加emoji可提升互动率')
        
        return {
            'keywords': keywords,
            'suggestions': suggestions,
            'score': self._calculate_algorithm_score(content)
        }
```

## 示例2: 抖音短视频脚本

```python
# 抖音短视频脚本生成
class DouyinScriptGenerator:
    """抖音脚本生成"""
    
    def generate_script(self, product, duration=60):
        """生成短视频脚本"""
        
        # 黄金3秒开头
        hooks = [
            "别划走！这个{product}你一定没见过的",
            "3秒内必有惊喜！{product}了解一下",
            "不会吧不会吧，还有人不知道{product}？"
        ]
        
        # 内容模块
        modules = [
            {
                'type': 'show',
                'duration': duration * 0.3,
                'content': '产品展示/开箱'
            },
            {
                'type': 'demo', 
                'duration': duration * 0.4,
                'content': '功能演示/使用场景'
            },
            {
                'type': 'review',
                'duration': duration * 0.2,
                'content': '用户评价/口碑'
            },
            {
                'type': 'cta',
                'duration': duration * 0.1,
                'content': '引导购买'
            }
        ]
        
        script = {
            'hook': random.choice(hooks).format(product=product['name']),
            'modules': modules,
            'bgm': self._select_bgm(product['category']),
            'text_overlay': self._generate_overlay_text(modules),
            'hashtags': self._generate_hashtags(product)
        }
        
        return script
    
    def generate_live_script(self, product, duration=3600):
        """生成直播话术脚本"""
        
        segments = [
            {
                'time': '0-5分钟',
                'purpose': '开场留人',
                'script': "欢迎进来的宝宝们，点个关注不迷路！今天给大家带来的是{product}，绝对超值！"
            },
            {
                'time': '5-15分钟',
                'purpose': '痛点挖掘',
                'script': "大家有没有遇到过{pain_point}的问题？我之前也是，直到遇到了{product}..."
            },
            {
                'time': '15-30分钟',
                'purpose': '产品展示',
                'script': "来，给大家看一下这个{product}，{features}..."
            },
            {
                'time': '30-45分钟',
                'purpose': '价格博弈',
                'script': "今天直播间价格是{price}，原价{original_price}，砍掉一半！"
            },
            {
                'time': '45-55分钟',
                'purpose': '催单逼单',
                'script': "最后50单，拍完就没了！3-2-1，上链接！"
            },
            {
                'time': '55-60分钟',
                'purpose': '结尾引导',
                'script': "感谢宝宝们，下播前点个关注，明天同一时间不见不散！"
            }
        ]
        
        return segments
```

## 示例3: 社群团购运营

```python
# 社群团购系统
class GroupBuyingOperator:
    """社群团购运营"""
    
    def create_group_buy(self, product, config):
        """创建团购活动"""
        
        group = {
            'product': product,
            'pricing': {
                'single_price': product['price'],
                'group_price': product['price'] * config['discount'],
                'min_members': config['min_members'],
                'max_members': config.get('max_members', 100)
            },
            'timeline': {
                'start': config['start_time'],
                'end': config['end_time'],
                'delivery': config['delivery_time']
            },
            'rewards': {
                'leader': config.get('leader_reward', '10%'),  # 团长奖励
                'referral': config.get('referral_reward', '5%')  # 引荐奖励
            },
            'status': 'pending'
        }
        
        return group
    
    def manage_group_status(self, group_id):
        """管理团购状态"""
        group = self._get_group(group_id)
        members = self._get_members(group_id)
        
        # 检查成团条件
        if len(members) >= group['pricing']['min_members']:
            group['status'] = 'success'
            self._notify_success(group)
        elif datetime.now() > group['timeline']['end']:
            group['status'] = 'failed'
            self._refund_all(group)
        
        self._save_group(group)
        return group
    
    def calculate_commission(self, group_id, member_id):
        """计算佣金"""
        group = self._get_group(group_id)
        member = self._get_member(member_id)
        
        # 团长佣金
        if member['is_leader']:
            commission = group['product']['price'] * float(group['rewards']['leader'])
        # 成员佣金
        else:
            commission = group['product']['price'] * float(group['rewards']['referral'])
        
        return commission
```

## 示例4: 社交分销体系

```python
# 社交分销系统
class SocialDistributionSystem:
    """社交分销"""
    
    def create_distributor_profile(self, user_id):
        """创建分销商档案"""
        
        profile = {
            'user_id': user_id,
            'level': 'starter',
            'performance': {
                'total_sales': 0,
                'team_size': 0,
                'this_month': 0
            },
            'commission': {
                'self_sales': 0.10,  # 自购返利
                'level1_team': 0.05,  # 一级团队
                'level2_team': 0.02   # 二级团队
            },
            'qualifications': []
        }
        
        return profile
    
    def calculate_team_performance(self, distributor_id):
        """计算团队业绩"""
        team = self._get_team(distributor_id)
        
        performance = {
            'direct_sales': sum(m['sales'] for m in team['direct']),
            'level1_sales': sum(m['sales'] for m in team['level1']),
            'level2_sales': sum(m['sales'] for m in team['level2']),
            'total_team_sales': 0
        }
        
        performance['total_team_sales'] = (
            performance['direct_sales'] * 1.0 +
            performance['level1_sales'] * 0.5 +
            performance['level2_sales'] * 0.2
        )
        
        return performance
    
    def upgrade_distributor(self, distributor_id):
        """升级分销商等级"""
        profile = self._get_distributor(distributor_id)
        perf = self.calculate_team_performance(distributor_id)
        
        # 升级规则
        upgrades = [
            {'level': 'silver', 'team_sales': 10000, 'team_size': 10},
            {'level': 'gold', 'team_sales': 50000, 'team_size': 50},
            {'level': 'platinum', 'team_sales': 200000, 'team_size': 200}
        ]
        
        for upgrade in upgrades:
            if (perf['total_team_sales'] >= upgrade['team_sales'] and 
                perf['team_size'] >= upgrade['team_size']):
                profile['level'] = upgrade['level']
        
        self._save_distributor(profile)
        return profile
```
