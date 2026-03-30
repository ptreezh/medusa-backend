# 版本快照管理

## 目录结构

```
.versions/
├── README.md              # 本说明文档
├── v2.0.0/                # v2.0.0 版本快照
│   ├── snapshot.md        # 快照说明
│   ├── files/             # 关键文件副本
│   └── artifacts/         # 构建产物
├── v2.1.0/                # v2.1.0 版本快照
│   └── ...
└── latest/                # 最新版本快捷链接
```

## 快照内容

每个版本快照包含：

### 1. 快照说明 (snapshot.md)

```markdown
# 版本快照 - v2.0.0

## 版本信息
- **版本号**: v2.0.0
- **名称**: 内容质量优化版
- **发布日期**: 2026-03-02
- **Git Commit**: [commit-hash]

## 核心成果
- 15 个技能文档全面优化
- 技能质量标准规范建立
- 技能整合与生态系统文档创建
- 四阶段渐进式教学法建立
- 评估认证体系完善

## 关键文件
- README.md
- ARCHITECTURE.md
- QWEN.md
- soul.md
- EVOLUTION_ROADMAP.md
- CHANGELOG.md

## 已知问题
- 多租户基础设施尚未实现
- Medusa 平台集成未完成
- 教学管理系统对接未实现

## 下一步计划
- v2.1.0: 多租户基础版（2026-04）
```

### 2. 关键文件副本

保存每个版本的关键文件副本，便于：
- 版本对比
- 历史追溯
- 回滚参考

### 3. 构建产物

保存可执行文件、配置文件等构建产物。

---

## 快照创建流程

### 手动创建

```bash
# 1. 创建版本目录
mkdir .versions/v2.0.0

# 2. 复制关键文件
cp README.md .versions/v2.0.0/files/
cp ARCHITECTURE.md .versions/v2.0.0/files/
cp QWEN.md .versions/v2.0.0/files/
# ...

# 3. 创建快照说明
cat > .versions/v2.0.0/snapshot.md << 'EOF'
# 版本快照 - v2.0.0
...
EOF

# 4. 更新 latest 链接
rm -rf .versions/latest
ln -s v2.0.0 .versions/latest
```

### 自动创建（推荐）

使用版本快照脚本：

```bash
# 创建新版本快照
python scripts/create_snapshot.py v2.0.0 "内容质量优化版"

# 查看可用快照
python scripts/list_snapshots.py

# 恢复到历史版本
python scripts/restore_snapshot.py v2.0.0
```

---

## 快照管理命令

### 创建快照

```bash
# 创建当前版本快照
stigmergy snapshot create

# 创建指定版本快照
stigmergy snapshot create v2.0.0

# 创建快照并添加说明
stigmergy snapshot create v2.0.0 --message "内容质量优化完成"
```

### 查看快照

```bash
# 列出所有快照
stigmergy snapshot list

# 查看快照详情
stigmergy snapshot show v2.0.0

# 对比两个版本
stigmergy snapshot diff v2.0.0 v2.1.0
```

### 恢复快照

```bash
# 恢复到历史版本（危险操作，需要确认）
stigmergy snapshot restore v2.0.0

# 恢复到历史版本（仅查看，不实际恢复）
stigmergy snapshot restore v2.0.0 --dry-run
```

### 删除快照

```bash
# 删除旧版本快照
stigmergy snapshot delete v1.0.0

# 批量删除（保留最近 N 个）
stigmergy snapshot prune --keep 5
```

---

## Git 标签管理

### 创建标签

```bash
# 创建带注释的标签
git tag -a v2.0.0 -m "Release v2.0.0 - 内容质量优化版"

# 推送标签到远程
git push origin v2.0.0

# 推送所有标签
git push origin --tags
```

### 查看标签

```bash
# 列出所有标签
git tag -l

# 查看标签详情
git show v2.0.0

# 查看标签的提交
git log -1 --format="%H %s" v2.0.0
```

### 删除标签

```bash
# 删除本地标签
git tag -d v1.0.0

# 删除远程标签
git push origin :refs/tags/v1.0.0
```

---

## 版本对比

### 文件对比

```bash
# 对比两个版本的 README
diff .versions/v2.0.0/files/README.md .versions/v2.1.0/files/README.md

# 使用图形化工具
meld .versions/v2.0.0/files/ .versions/v2.1.0/files/
```

### Git 对比

```bash
# 对比两个标签之间的变更
git diff v2.0.0..v2.1.0

# 对比统计信息
git diff --stat v2.0.0..v2.1.0

# 查看提交历史
git log v2.0.0..v2.1.0 --oneline
```

---

## 版本回滚

### 使用 Git 回滚

```bash
# 查看当前版本
git describe --tags

# 回滚到指定版本
git checkout v2.0.0

# 创建回滚分支
git checkout -b rollback/v2.0.0 v2.0.0
```

### 使用快照回滚

```bash
# 从快照恢复文件
python scripts/restore_snapshot.py v2.0.0 --files README.md ARCHITECTURE.md

# 完全恢复（谨慎使用）
python scripts/restore_snapshot.py v2.0.0 --full
```

---

## 最佳实践

### 1. 定期创建快照

```
✓ 每个版本发布时创建快照
✓ 重大功能完成后创建快照
✓ 架构变更前创建快照
✓ 每月最后一个周五创建月度快照
```

### 2. 快照命名规范

```
✓ 使用语义化版本号：v2.0.0
✓ 添加版本名称：内容质量优化版
✓ 添加日期：2026-03-02
✓ 添加简短说明
```

### 3. 快照存储

```
✓ 本地存储：.versions/ 目录
✓ Git 标签：轻量级版本标记
✓ 远程备份：定期推送到 Git 仓库
✓ 云存储：重要版本备份到云盘
```

### 4. 快照清理

```
✓ 保留最近 10 个版本快照
✓ 保留所有主版本快照（v1.0.0, v2.0.0, ...）
✓ 保留里程碑版本快照
✓ 定期清理临时快照
```

---

## 自动化脚本

### create_snapshot.py

```python
#!/usr/bin/env python3
"""
创建版本快照脚本

用法:
    python create_snapshot.py <version> [name]

示例:
    python create_snapshot.py v2.0.0 "内容质量优化版"
"""

import os
import sys
import shutil
import json
from datetime import datetime
import subprocess

def create_snapshot(version, name=""):
    """创建版本快照"""
    
    # 创建版本目录
    snapshot_dir = f".versions/{version}"
    os.makedirs(f"{snapshot_dir}/files", exist_ok=True)
    os.makedirs(f"{snapshot_dir}/artifacts", exist_ok=True)
    
    # 复制关键文件
    key_files = [
        "README.md",
        "ARCHITECTURE.md",
        "QWEN.md",
        "soul.md",
        "EVOLUTION_ROADMAP.md",
        "CHANGELOG.md",
        "task_plan.md",
        "progress.md"
    ]
    
    for file in key_files:
        if os.path.exists(file):
            shutil.copy2(file, f"{snapshot_dir}/files/")
    
    # 获取 Git 信息
    try:
        commit = subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            stderr=subprocess.DEVNULL
        ).decode().strip()
    except:
        commit = "unknown"
    
    # 创建快照说明
    snapshot_md = f"""# 版本快照 - {version}

## 版本信息
- **版本号**: {version}
- **名称**: {name}
- **创建日期**: {datetime.now().strftime('%Y-%m-%d')}
- **Git Commit**: {commit}

## 核心成果
[填写核心成果]

## 关键文件
{chr(10).join(['- ' + f for f in key_files])}

## 已知问题
[填写已知问题]

## 下一步计划
[填写下一步计划]
"""
    
    with open(f"{snapshot_dir}/snapshot.md", "w") as f:
        f.write(snapshot_md)
    
    # 更新 latest 链接
    if os.path.exists(".versions/latest"):
        os.remove(".versions/latest")
    os.symlink(version, ".versions/latest")
    
    print(f"✓ 快照 {version} 创建成功")
    print(f"  目录：{snapshot_dir}")
    print(f"  Commit: {commit}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法：python create_snapshot.py <version> [name]")
        sys.exit(1)
    
    version = sys.argv[1]
    name = sys.argv[2] if len(sys.argv) > 2 else ""
    create_snapshot(version, name)
```

### list_snapshots.py

```python
#!/usr/bin/env python3
"""
列出所有版本快照

用法:
    python list_snapshots.py
"""

import os
import json
from datetime import datetime

def list_snapshots():
    """列出所有快照"""
    
    versions_dir = ".versions"
    if not os.path.exists(versions_dir):
        print("未找到版本快照目录")
        return
    
    # 获取所有版本目录
    versions = []
    for item in os.listdir(versions_dir):
        item_path = os.path.join(versions_dir, item)
        if os.path.isdir(item_path) and item.startswith("v"):
            versions.append(item)
    
    # 排序
    versions.sort(key=lambda x: x[1:])
    
    # 显示
    print("\n可用版本快照:")
    print("-" * 60)
    for version in versions:
        snapshot_file = f"{versions_dir}/{version}/snapshot.md"
        if os.path.exists(snapshot_file):
            with open(snapshot_file, "r") as f:
                content = f.read()
                # 提取名称
                name = ""
                for line in content.split("\n"):
                    if "**名称**:" in line:
                        name = line.split(":")[1].strip()
                        break
                
                # 提取日期
                date = ""
                for line in content.split("\n"):
                    if "**创建日期**:" in line:
                        date = line.split(":")[1].strip()
                        break
                
                print(f"  {version:12} | {name:20} | {date:12}")
        else:
            print(f"  {version:12} | (无快照说明)")
    
    print("-" * 60)
    print(f"共 {len(versions)} 个版本快照")

if __name__ == "__main__":
    list_snapshots()
```

---

## 版本发布检查清单

每次发布新版本前，确保完成以下检查：

```
□ 代码质量检查
  □ ESLint/Ruff 检查通过
  □ Code Review 完成
  □ 无已知严重 Bug

□ 测试检查
  □ 单元测试通过率 ≥ 90%
  □ 集成测试通过
  □ E2E 测试通过

□ 文档检查
  □ CHANGELOG.md 已更新
  □ README.md 已更新
  □ API 文档已更新

□ 版本标记
  □ 版本号已更新
  □ Git 标签已创建
  □ 快照已创建

□ 发布准备
  □ 发布说明已编写
  □ 部署脚本已准备
  □ 回滚方案已准备
```

---

**文档版本**: v1.0
**创建日期**: 2026 年 3 月 15 日
**维护者**: 首席架构师
**更新周期**: 每季度更新
