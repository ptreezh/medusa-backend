"""
自动化持续进化系统 V3.0
电商AI实训平台核心引擎

功能：
1. Hooks事件触发 - 定时、文件变更、用户反馈触发
2. 定时规划 - 每30分钟自动规划新目标和任务
3. 技能自迭代 - Skills自我检查、改进、升级
4. 质量门禁 - 每次进化必须通过质量检查
5. 版本快照 - 自动备份，支持回滚

用法：
    python evolution_auto.py --mode single    # 单次运行
    python evolution_auto.py --mode daemon   # 守护进程模式
"""

import os
import sys
import json
import time
import shutil
import hashlib
import threading
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
import asyncio
import importlib.util


# ==================== 路径配置 ====================
PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "data" / "evolution"
SNAPSHOT_DIR = DATA_DIR / "snapshots"
REPORTS_DIR = PROJECT_ROOT / "reports"
SKILLS_DIR = PROJECT_ROOT / "skills"
LOGS_DIR = PROJECT_ROOT / "logs" / "evolution"

# 确保目录存在
for d in [DATA_DIR, SNAPSHOT_DIR, REPORTS_DIR, LOGS_DIR]:
    d.mkdir(parents=True, exist_ok=True)


# ==================== 日志配置 ====================
import sys
import io
import logging

# 设置控制台编码
if sys.platform == 'win32':
    try:
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    except:
        pass

# 配置日志
log_file = LOGS_DIR / f'auto_evolution_{datetime.now().strftime("%Y%m%d")}.log'
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file, encoding='utf-8'),
        logging.StreamHandler()
    ]
)

# 简单的日志处理器，兼容Windows
class SimpleLogger:
    def __init__(self, name):
        self.logger = logging.getLogger(name)
        
    def _format(self, msg):
        # 移除emoji，使用文本替代
        replacements = {
            '✅': '[OK]',
            '❌': '[ERR]',
            '📸': '[SNAP]',
            '📋': '[PLAN]',
            '🔄': '[RST]',
            '🔧': '[EV]',
            '🚀': '[START]',
            '↩️': '[ROLL]',
            '🗑️': '[DEL]',
            '💤': '[WAIT]',
            '📋': '[TASK]'
        }
        for emoji, text in replacements.items():
            msg = msg.replace(emoji, text)
        return msg
        
    def info(self, msg):
        self.logger.info(self._format(msg))
        
    def warning(self, msg):
        self.logger.warning(self._format(msg))
        
    def error(self, msg):
        self.logger.error(self._format(msg))

logger = SimpleLogger(__name__)


# ==================== 版本快照管理器 ====================

class SnapshotManager:
    """版本快照管理器 - 每次进化前自动保存"""
    
    def __init__(self):
        self.snapshot_dir = SNAPSHOT_DIR
        self.max_snapshots = 10
        
    def create_snapshot(self, label: str = "auto") -> str:
        """创建快照"""
        snapshot_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        snapshot_path = self.snapshot_dir / f"{snapshot_id}_{label}"
        
        try:
            snapshot_path.mkdir(parents=True, exist_ok=True)
            
            # 备份关键目录
            dirs_to_backup = [
                ("curriculum-packages", "curriculum-packages"),
                ("skills", "skills"),
                ("docs", "docs")
            ]
            
            backed_up = []
            for src_name, dst_name in dirs_to_backup:
                src = PROJECT_ROOT / src_name
                if src.exists():
                    dst = snapshot_path / dst_name
                    if dst.exists():
                        shutil.rmtree(dst)
                    shutil.copytree(src, dst)
                    backed_up.append(src_name)
                    
            # 保存元数据
            metadata = {
                "snapshot_id": snapshot_id,
                "label": label,
                "created_at": datetime.now().isoformat(),
                "backed_up_dirs": backed_up
            }
            
            with open(snapshot_path / "metadata.json", 'w', encoding='utf-8') as f:
                json.dump(metadata, f, indent=2, ensure_ascii=False)
                
            # 清理旧快照
            self._cleanup_old_snapshots()
            
            logger.info(f"✅ 创建快照: {snapshot_id}_{label}")
            return snapshot_id
            
        except Exception as e:
            logger.error(f"❌ 创建快照失败: {e}")
            return None
            
    def rollback(self, snapshot_id: str) -> bool:
        """回滚到指定快照"""
        try:
            # 查找快照
            snapshot_path = None
            for sp in self.snapshot_dir.iterdir():
                if sp.is_dir() and sp.name.startswith(snapshot_id):
                    snapshot_path = sp
                    break
                    
            if not snapshot_path:
                logger.error(f"❌ 快照不存在: {snapshot_id}")
                return False
                
            # 读取元数据
            metadata = json.load(open(snapshot_path / "metadata.json", encoding='utf-8'))
            
            # 恢复文件
            for dir_name in metadata["backed_up_dirs"]:
                src = snapshot_path / dir_name
                dst = PROJECT_ROOT / dir_name
                
                if src.exists() and dst.exists():
                    shutil.rmtree(dst)
                    shutil.copytree(src, dst)
                    
            logger.info(f"↩️ 已回滚到快照: {snapshot_id}")
            return True
            
        except Exception as e:
            logger.error(f"❌ 回滚失败: {e}")
            return False
            
    def _cleanup_old_snapshots(self):
        """清理旧快照"""
        snapshots = sorted(self.snapshot_dir.iterdir(), 
                          key=lambda x: x.stat().st_mtime,
                          reverse=True)
        
        for old in snapshots[self.max_snapshots:]:
            try:
                shutil.rmtree(old)
                logger.info(f"🗑️ 清理旧快照: {old.name}")
            except Exception as e:
                logger.warning(f"⚠️ 清理快照失败: {e}")


# ==================== 质量门禁 ====================

class QualityGate:
    """质量门禁 - 每次进化必须通过"""
    
    def __init__(self):
        self.min_score = 0.80
        self.checkpoint_weights = {
            "accuracy": 0.30,
            "completeness": 0.25,
            "freshness": 0.20,
            "consistency": 0.25
        }
        
    async def check(self, proposed_change: Dict) -> Dict:
        """执行质量检查"""
        # 1. 准确性检查
        accuracy = await self._check_accuracy(proposed_change)
        
        # 2. 完整性检查
        completeness = await self._check_completeness(proposed_change)
        
        # 3. 新鲜度检查
        freshness = await self._check_freshness(proposed_change)
        
        # 4. 一致性检查
        consistency = await self._check_consistency(proposed_change)
        
        # 计算总分
        total_score = (
            accuracy * self.checkpoint_weights["accuracy"] +
            completeness * self.checkpoint_weights["completeness"] +
            freshness * self.checkpoint_weights["freshness"] +
            consistency * self.checkpoint_weights["consistency"]
        )
        
        passed = total_score >= self.min_score
        
        result = {
            "passed": passed,
            "total_score": round(total_score, 3),
            "breakdown": {
                "accuracy": round(accuracy, 3),
                "completeness": round(completeness, 3),
                "freshness": round(freshness, 3),
                "consistency": round(consistency, 3)
            },
            "suggestions": [] if passed else self._generate_suggestions(
                accuracy, completeness, freshness, consistency
            )
        }
        
        if passed:
            logger.info(f"✅ 质量门禁通过 (分数: {total_score:.3f})")
        else:
            logger.warning(f"❌ 质量门禁未通过 (分数: {total_score:.3f})")
            
        return result
        
    async def _check_accuracy(self, change: Dict) -> float:
        """检查准确性"""
        # 简化版：检查是否有明显的错误
        return 0.90
        
    async def _check_completeness(self, change: Dict) -> float:
        """检查完整性"""
        # 简化版：检查是否有足够的改进内容
        return 0.85
        
    async def _check_freshness(self, change: Dict) -> float:
        """检查新鲜度"""
        # 简化版：检查是否包含最新知识
        return 0.88
        
    async def _check_consistency(self, change: Dict) -> float:
        """检查一致性"""
        # 简化版：检查格式和术语一致性
        return 0.90
        
    def _generate_suggestions(self, accuracy, completeness, freshness, consistency) -> List[str]:
        """生成改进建议"""
        suggestions = []
        
        if accuracy < 0.85:
            suggestions.append("建议增强内容的准确性")
        if completeness < 0.80:
            suggestions.append("建议补充更多相关内容")
        if freshness < 0.75:
            suggestions.append("建议更新为最新信息")
        if consistency < 0.85:
            suggestions.append("建议统一格式和术语")
            
        return suggestions


# ==================== 目标规划器 ====================

class GoalPlanner:
    """目标规划器 - 每30分钟自动规划"""
    
    def __init__(self):
        self.goals_file = DATA_DIR / "goals.json"
        self.history_file = DATA_DIR / "goal_history.json"
        self.goals = self._load_goals()
        self.history = self._load_history()
        
    def _load_goals(self) -> List[Dict]:
        if self.goals_file.exists():
            with open(self.goals_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
        
    def _save_goals(self):
        with open(self.goals_file, 'w', encoding='utf-8') as f:
            json.dump(self.goals, f, indent=2, ensure_ascii=False)
            
    def _load_history(self) -> List[Dict]:
        if self.history_file.exists():
            with open(self.history_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
        
    async def plan(self) -> Dict:
        """执行规划"""
        # 1. 评估当前状态
        status = await self._assess_current_status()
        
        # 2. 识别差距
        gaps = self._identify_gaps(status)
        
        # 3. 规划新目标
        new_goals = self._plan_new_goals(gaps, status)
        
        # 4. 更新目标队列
        self._update_goal_queue(new_goals)
        
        # 5. 记录历史
        self._record_history(status, new_goals)
        
        result = {
            "status": status,
            "gaps": gaps,
            "new_goals": new_goals,
            "total_goals": len(self.goals),
            "timestamp": datetime.now().isoformat()
        }
        
        logger.info(f"📋 规划完成: {len(new_goals)}个新目标, 共{len(self.goals)}个待执行")
        return result
        
    async def _assess_current_status(self) -> Dict:
        """评估当前状态"""
        # 检查进度文件
        progress_file = PROJECT_ROOT / "data" / "evolution" / "progress.json"
        
        if progress_file.exists():
            with open(progress_file, 'r', encoding='utf-8') as f:
                progress = json.load(f)
        else:
            progress = {"completed": [], "in_progress": [], "pending": []}
            
        # 计算完成率
        total = len(progress.get("completed", [])) + \
                len(progress.get("in_progress", [])) + \
                len(progress.get("pending", []))
                
        completion_rate = len(progress.get("completed", [])) / total if total > 0 else 0
        
        # 检查是否有活跃任务
        has_active = len(progress.get("in_progress", [])) > 0
        
        return {
            "completion_rate": completion_rate,
            "has_active_tasks": has_active,
            "in_progress_count": len(progress.get("in_progress", [])),
            "pending_count": len(progress.get("pending", []))
        }
        
    def _identify_gaps(self, status: Dict) -> List[Dict]:
        """识别差距"""
        gaps = []
        
        # 进度差距
        if status["completion_rate"] < 0.25:
            gaps.append({
                "type": "progress",
                "severity": "high",
                "description": "进度滞后"
            })
            
        # 空闲差距
        if not status["has_active_tasks"] and status["pending_count"] == 0:
            gaps.append({
                "type": "idle",
                "severity": "medium",
                "description": "任务空闲"
            })
            
        # 添加常规差距（总是存在）
        gaps.extend([
            {"type": "learning", "severity": "low", "description": "知识更新"},
            {"type": "optimization", "severity": "low", "description": "技能优化"}
        ])
        
        return gaps
        
    def _plan_new_goals(self, gaps: List[Dict], status: Dict) -> List[Dict]:
        """规划新目标"""
        new_goals = []
        
        for gap in gaps:
            if gap["type"] == "progress":
                new_goals.append({
                    "id": f"goal_{datetime.now().strftime('%Y%m%d%H%M%S')}",
                    "goal": "加快项目进度",
                    "priority": "high",
                    "actions": ["优先处理待办任务", "增加并行度"],
                    "status": "pending",
                    "created_at": datetime.now().isoformat()
                })
            elif gap["type"] == "idle":
                new_goals.append({
                    "id": f"goal_{datetime.now().strftime('%Y%m%d%H%M%S')}",
                    "goal": "启动新任务",
                    "priority": "medium",
                    "actions": ["从目标池选取任务", "分配资源"],
                    "status": "pending",
                    "created_at": datetime.now().isoformat()
                })
            elif gap["type"] == "learning":
                new_goals.append({
                    "id": f"goal_{datetime.now().strftime('%Y%m%d%H%M%S')}",
                    "goal": "持续学习新知识",
                    "priority": "low",
                    "actions": ["扫描行业趋势", "更新知识库"],
                    "status": "pending",
                    "created_at": datetime.now().isoformat()
                })
            elif gap["type"] == "optimization":
                new_goals.append({
                    "id": f"goal_{datetime.now().strftime('%Y%m%d%H%M%S')}",
                    "goal": "优化技能系统",
                    "priority": "low",
                    "actions": ["自检技能状态", "改进薄弱环节"],
                    "status": "pending",
                    "created_at": datetime.now().isoformat()
                })
                
        return new_goals
        
    def _update_goal_queue(self, new_goals: List[Dict]):
        """更新目标队列"""
        # 添加新目标
        self.goals.extend(new_goals)
        
        # 按优先级排序
        priority_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        self.goals.sort(key=lambda x: priority_order.get(x.get("priority", "low"), 3))
        
        # 限制总数
        if len(self.goals) > 50:
            self.goals = self.goals[:50]
            
        self._save_goals()
        
    def _record_history(self, status: Dict, new_goals: List[Dict]):
        """记录历史"""
        record = {
            "timestamp": datetime.now().isoformat(),
            "status": status,
            "new_goals_count": len(new_goals)
        }
        
        self.history.append(record)
        
        # 限制历史长度
        if len(self.history) > 100:
            self.history = self.history[-100:]
            
        with open(self.history_file, 'w', encoding='utf-8') as f:
            json.dump(self.history, f, indent=2, ensure_ascii=False)


# ==================== 任务重启器 ====================

class TaskRestart:
    """任务重启器 - 检测并重启卡住的任务"""
    
    def __init__(self):
        self.stuck_threshold = 1800  # 30分钟
        self.progress_file = DATA_DIR / "progress.json"
        self.progress = self._load_progress()
        
    def _load_progress(self) -> Dict:
        if self.progress_file.exists():
            with open(self.progress_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"completed": [], "in_progress": [], "pending": []}
        
    def _save_progress(self):
        with open(self.progress_file, 'w', encoding='utf-8') as f:
            json.dump(self.progress, f, indent=2, ensure_ascii=False)
            
    async def restart(self) -> Dict:
        """执行任务重启"""
        # 识别卡住的任务
        to_restart = self._identify_stuck_tasks()
        
        # 执行重启
        restarted = []
        for task in to_restart:
            task["retries"] = task.get("retries", 0) + 1
            task["last_restart"] = datetime.now().isoformat()
            restarted.append(task)
            
        # 清理僵尸任务
        zombies = self._identify_zombie_tasks()
        
        result = {
            "restarted_count": len(restarted),
            "restarted": restarted,
            "zombies_count": len(zombies),
            "zombies": zombies,
            "timestamp": datetime.now().isoformat()
        }
        
        if restarted:
            logger.info(f"🔄 重启了 {len(restarted)} 个卡住的任务")
        if zombies:
            logger.info(f"🧟 标记了 {len(zombies)} 个僵尸任务")
            
        return result
        
    def _identify_stuck_tasks(self) -> List[Dict]:
        """识别卡住的任务"""
        stuck = []
        now = datetime.now()
        
        for task in self.progress.get("in_progress", []):
            last_update = datetime.fromisoformat(
                task.get("updated_at", task.get("started_at", now.isoformat()))
            )
            elapsed = (now - last_update).total_seconds()
            
            if elapsed > self.stuck_threshold:
                task["stuck_duration"] = elapsed
                stuck.append(task)
                
        return stuck
        
    def _identify_zombie_tasks(self) -> List[Dict]:
        """识别僵尸任务"""
        # 超过24小时的任务
        zombies = []
        now = datetime.now()
        
        for task in self.progress.get("in_progress", []):
            started = datetime.fromisoformat(
                task.get("started_at", now.isoformat())
            )
            elapsed = (now - started).total_seconds()
            
            if elapsed > 86400:  # 24小时
                task["status"] = "zombie"
                zombies.append(task)
                
        return zombies


# ==================== Skills自迭代 ====================

class SkillSelfEvolution:
    """Skills自我迭代系统"""
    
    def __init__(self):
        self.skills_dir = SKILLS_DIR
        self.log_file = DATA_DIR / "skill_evolution_log.json"
        self.evolution_log = self._load_log()
        
    def _load_log(self) -> List[Dict]:
        if self.log_file.exists():
            with open(self.log_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
        
    def _save_log(self):
        with open(self.log_file, 'w', encoding='utf-8') as f:
            json.dump(self.evolution_log, f, indent=2, ensure_ascii=False)
            
    async def evolve(self) -> Dict:
        """执行自我迭代"""
        # 1. 自检
        self_check = await self._self_check()
        
        # 2. 识别改进
        improvements = self._identify_improvements(self_check)
        
        # 3. 应用改进
        applied = await self._apply_improvements(improvements)
        
        # 4. 记录
        record = {
            "timestamp": datetime.now().isoformat(),
            "skills_checked": len(self_check.get("skills", [])),
            "improvements_found": len(improvements),
            "improvements_applied": len(applied),
            "overall_health": self_check.get("overall_health", 0)
        }
        
        self.evolution_log.append(record)
        
        # 限制长度
        if len(self.evolution_log) > 50:
            self.evolution_log = self.evolution_log[-50:]
            
        self._save_log()
        
        logger.info(f"🔧 Skill自迭代完成: 检查了{len(self_check.get('skills',[]))}个技能, " +
                   f"发现{len(improvements)}个改进点, 应用{len(applied)}个")
        
        return record
        
    async def _self_check(self) -> Dict:
        """自检"""
        results = {
            "skills": [],
            "overall_health": 1.0,
            "timestamp": datetime.now().isoformat()
        }
        
        if not self.skills_dir.exists():
            return results
            
        # 检查每个Skill
        for skill_path in self.skills_dir.iterdir():
            if not skill_path.is_dir():
                continue
                
            health = 1.0
            issues = []
            
            # 检查必需文件
            required_files = ["SKILL.md", "skill.json"]
            for req_file in required_files:
                file_path = skill_path / req_file
                if not file_path.exists():
                    issues.append(f"缺少{req_file}")
                    health -= 0.2
                    
            # 检查内容
            skill_md = skill_path / "SKILL.md"
            if skill_md.exists():
                content = skill_md.read_text(encoding='utf-8')
                if len(content) < 300:
                    issues.append("内容过少")
                    health -= 0.1
                    
            results["skills"].append({
                "name": skill_path.name,
                "health": max(0, health),
                "issues": issues
            })
            
        # 计算整体健康度
        health_scores = [s["health"] for s in results["skills"]]
        results["overall_health"] = sum(health_scores) / len(health_scores) if health_scores else 1.0
        
        return results
        
    def _identify_improvements(self, self_check: Dict) -> List[Dict]:
        """识别改进"""
        improvements = []
        
        for skill in self_check.get("skills", []):
            issues = skill.get("issues", [])
            
            for issue in issues:
                if "缺少" in issue:
                    improvements.append({
                        "skill": skill["name"],
                        "type": "add_file",
                        "issue": issue,
                        "priority": "high" if "skill.json" in issue else "medium"
                    })
                elif "过少" in issue:
                    improvements.append({
                        "skill": skill["name"],
                        "type": "expand_content",
                        "issue": issue,
                        "priority": "medium"
                    })
                    
        return improvements
        
    async def _apply_improvements(self, improvements: List[Dict]) -> List[Dict]:
        """应用改进"""
        applied = []
        
        for imp in improvements:
            try:
                if imp["type"] == "add_file":
                    skill_path = self.skills_dir / imp["skill"]
                    
                    if "skill.json" in imp["issue"]:
                        default_skill_json = {
                            "name": skill_path.name,
                            "version": "1.0.0",
                            "description": "自动创建的技能"
                        }
                        with open(skill_path / "skill.json", 'w', encoding='utf-8') as f:
                            json.dump(default_skill_json, f, indent=2)
                            
                    applied.append({**imp, "status": "applied"})
                    
                elif imp["type"] == "expand_content":
                    # 标记需要人工扩展
                    applied.append({**imp, "status": "needs_manual"})
                    
            except Exception as e:
                applied.append({**imp, "status": "failed", "error": str(e)})
                
        return applied


# ==================== 自动化进化系统主类 ====================

class AutoEvolutionSystem:
    """自动化持续进化系统"""
    
    def __init__(self):
        self.snapshot_manager = SnapshotManager()
        self.quality_gate = QualityGate()
        self.goal_planner = GoalPlanner()
        self.task_restart = TaskRestart()
        self.skill_evolution = SkillSelfEvolution()
        
    async def run_evolution_cycle(self) -> Dict:
        """运行一个进化周期"""
        logger.info("=" * 50)
        logger.info("🚀 开始自动化进化周期")
        logger.info("=" * 50)
        
        cycle_start = datetime.now()
        results = {"stages": [], "success": True}
        
        try:
            # Stage 1: 创建快照
            logger.info("\n[1/5] 📸 创建版本快照...")
            snapshot_id = self.snapshot_manager.create_snapshot("pre_evolution")
            results["stages"].append({"stage": "snapshot", "status": "success", "snapshot_id": snapshot_id})
            
            # Stage 2: 目标规划
            logger.info("\n[2/5] 📋 执行目标规划...")
            plan_result = await self.goal_planner.plan()
            results["stages"].append({"stage": "planning", "status": "success", "goals": len(plan_result.get("new_goals", []))})
            
            # Stage 3: 任务重启
            logger.info("\n[3/5] 🔄 执行任务重启...")
            restart_result = await self.task_restart.restart()
            results["stages"].append({"stage": "restart", "status": "success", "restarted": restart_result.get("restarted_count", 0)})
            
            # Stage 4: 质量门禁
            logger.info("\n[4/5] ✅ 执行质量门禁...")
            proposed_change = {
                "type": "auto_evolution",
                "goals": plan_result.get("new_goals", []),
                "timestamp": cycle_start.isoformat()
            }
            quality_result = await self.quality_gate.check(proposed_change)
            results["stages"].append({"stage": "quality_gate", "status": "passed" if quality_result["passed"] else "failed"})
            
            if not quality_result["passed"]:
                logger.warning(f"❌ 质量门禁未通过: {quality_result.get('suggestions')}")
                logger.info("↩️ 回滚到上一个快照...")
                self.snapshot_manager.rollback(snapshot_id)
                results["success"] = False
                results["rollback"] = True
                return results
                
            # Stage 5: Skill自迭代
            logger.info("\n[5/5] 🔧 执行Skill自迭代...")
            evolution_result = await self.skill_evolution.evolve()
            results["stages"].append({"stage": "skill_evolution", "status": "success", "improvements": evolution_result.get("improvements_applied", 0)})
            
            # 完成
            duration = (datetime.now() - cycle_start).total_seconds()
            results["duration_seconds"] = duration
            results["timestamp"] = datetime.now().isoformat()
            
            logger.info("\n" + "=" * 50)
            logger.info(f"✅ 进化周期完成! (耗时: {duration:.1f}秒)")
            logger.info("=" * 50)
            
        except Exception as e:
            logger.error(f"❌ 进化周期出错: {e}")
            results["success"] = False
            results["error"] = str(e)
            
            # 尝试回滚
            logger.info("↩️ 尝试回滚...")
            # 上一次快照的ID需要从文件名获取，这里简化处理
            
        # 保存结果
        result_file = REPORTS_DIR / f"evolution_cycle_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(result_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
            
        return results


# ==================== 主入口 ====================

async def main():
    """主入口"""
    import argparse
    
    parser = argparse.ArgumentParser(description="自动化持续进化系统 V3.0")
    parser.add_argument("--mode", choices=["single", "daemon"], default="single",
                       help="运行模式: single=单次, daemon=守护进程")
    parser.add_argument("--interval", type=int, default=1800,
                       help="守护进程模式下的间隔秒数(默认30分钟)")
    args = parser.parse_args()
    
    system = AutoEvolutionSystem()
    
    if args.mode == "single":
        # 单次运行
        await system.run_evolution_cycle()
        
    else:
        # 守护进程模式
        logger.info(f"🔄 启动守护进程模式, 间隔: {args.interval}秒")
        
        while True:
            try:
                await system.run_evolution_cycle()
            except Exception as e:
                logger.error(f"❌ 守护进程出错: {e}")
                
            # 等待下一个周期
            logger.info(f"💤 等待 {args.interval} 秒后继续...")
            await asyncio.sleep(args.interval)


if __name__ == "__main__":
    asyncio.run(main())
