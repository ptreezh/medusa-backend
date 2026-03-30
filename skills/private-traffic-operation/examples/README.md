# 私域流量运营技能 - 使用示例

## 示例1: 微信社群运营

```python
# 微信社群运营系统
class WeChatCommunityManager:
    """微信社群管理器"""
    
    def __init__(self, webhook_url):
        self.webhook_url = webhook_url
    
    def create_welcome_sequence(self, user_id):
        """创建欢迎序列"""
        sequence = [
            {
                'delay': 0,
                'action': 'send_message',
                'content': '🎉 欢迎加入我们的大家庭！我是小助手，很高兴认识你~'
            },
            {
                'delay': 300,  # 5分钟后
                'action': 'send_message', 
                'content': '💡 这里是我们的精华内容区，可以先看看哦~'
            },
            {
                'delay': 3600,  # 1小时后
                'action': 'send_message',
                'content': '📚 欢迎礼来啦！点击领取：xxxx'
            },
            {
                'delay': 86400,  # 1天后
                'action': 'send_survey',
                'content': '为了更好地服务你，请告诉我你的需求~'
            }
        ]
        
        # 启动序列
        for step in sequence:
            self._schedule_action(user_id, step)
        
        return sequence
    
    def send_daily_content(self, community_id, content_type='value'):
        """发送每日内容"""
        content_library = {
            'value': [
                '📖 今日行业资讯：...',
                '💡 运营干货：...',
                '🔧 工具推荐：...'
            ],
            'interaction': [
                '❓ 今日问答：...',
                '🎯 投票：...',
                '📢 话题讨论：...'
            ],
            'promotion': [
                '🎁 限时优惠：...',
                '🔥 热销产品：...',
                '⭐ 用户评价：...'
            ]
        }
        
        messages = content_library.get(content_type, [])
        message = random.choice(messages)
        
        return self._send_to_community(community_id, message)
```

## 示例2: 会员体系设计

```python
# 私域会员体系
class MembershipSystem:
    """会员体系"""
    
    TIERS = {
        '普通会员': {
            '门槛': 0,
            '权益': ['基础折扣', '生日礼券'],
            '积分倍率': 1
        },
        '银卡会员': {
            '门槛': 1000,
            '权益': ['9折优惠', '专属客服', '优先发货'],
            '积分倍率': 1.5
        },
        '金卡会员': {
            '门槛': 5000,
            '权益': ['8.5折', '1对1服务', '免费配送', '专属活动'],
            '积分倍率': 2
        },
        '黑卡会员': {
            '门槛': 20000,
            '权益': ['7折', '终身质保', '新品优先', '线下聚会'],
            '积分倍率': 3
        }
    }
    
    def calculate_points(self, amount, tier='普通会员'):
        """计算积分"""
        rate = self.TIERS[tier]['积分倍率']
        points = int(amount * rate)
        return points
    
    def upgrade_tier(self, user_id, total_spent):
        """升级会员等级"""
        current_tier = self._get_current_tier(user_id)
        
        for tier, config in self.TIERS.items():
            if config['门槛'] <= total_spent:
                current_tier = tier
            else:
                break
        
        if current_tier != self._get_current_tier(user_id):
            self._update_tier(user_id, current_tier)
            self._send_upgrade_notification(user_id, current_tier)
        
        return current_tier
```

## 示例3: 裂变活动设计

```python
# 裂变活动系统
class FissionCampaign:
    """裂变活动"""
    
    def create_fission(self, config):
        """创建裂变活动"""
        campaign = {
            'name': config['name'],
            'reward': config['reward'],  # 奖励配置
            'rules': {
                'invite_count': config.get('invite_threshold', 3),
                'reward_tiers': [
                    {'invites': 3, 'reward': '10元券'},
                    {'invites': 5, 'reward': '30元券'},
                    {'invites': 10, 'reward': '100元券'}
                ],
                'max_rewards': config.get('max_rewards', 5)
            },
            'tracking': self._init_tracking(config['id'])
        }
        
        return campaign
    
    def track_invite(self, campaign_id, inviter_id, invitee_id):
        """追踪邀请"""
        # 记录邀请关系
        self._save_relationship(inviter_id, invitee_id)
        
        # 检查奖励资格
        invite_count = self._count_invites(inviter_id, campaign_id)
        reward = self._check_reward(campaign_id, invite_count)
        
        if reward:
            self._send_reward(inviter_id, reward)
        
        return {
            'inviter': inviter_id,
            'invitee': invitee_id,
            'total_invites': invite_count,
            'reward': reward
        }
```

## 示例4: 企微客户运营

```python
# 企业微信客户运营
class WeComOperator:
    """企业微信运营"""
    
    def tag_customer(self, user_id, tags):
        """打标签"""
        wecom = WeComClient()
        
        for tag in tags:
            wecom.add_tag(user_id, tag)
        
        return {'status': 'success', 'tags': tags}
    
    def send_segmented_message(self, segment, template):
        """发送消息"""
        users = self._get_segment_users(segment)
        
        results = []
        for user in users:
            # 个性化内容
            content = self._personalize(template, user)
            result = self._send_template(user['id'], content)
            results.append(result)
        
        return {
            'segment': segment,
            'total': len(users),
            'sent': len([r for r in results if r['code'] == 0])
        }
    
    def create_customer_profile(self, user_id):
        """创建客户画像"""
        behavior = self._get_behavior(user_id)
        purchase = self._get_purchase_history(user_id)
        interaction = self._get_interaction_history(user_id)
        
        profile = {
            'basic': self._get_basic_info(user_id),
            'behavior': {
                'active_days': behavior['active_days'],
                'avg_ response_time': behavior['avg_response_time'],
                'content_preference': behavior['preference']
            },
            'purchase': {
                'total_spent': purchase['total'],
                'avg_order': purchase['avg'],
                'favorite_category': purchase['category']
            },
            'lifecycle': self._calculate_lifecycle(behavior, purchase)
        }
        
        return profile
```
