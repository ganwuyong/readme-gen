#!/usr/bin/env python3
"""
GitHub README 生成器 - 自动生成专业的 README.md
用法: python gen.py
"""

def generate_badge(logo_text, color="blue"):
    """生成 SVG 徽章"""
    colors = {
        "blue": "007EC6",
        "green": "2EA44F",
        "red": "DC3845",
        "yellow": "FBCA04",
        "purple": "9B59B6",
        "orange": "FF7F00"
    }
    c = colors.get(color, "007EC6")
    return f"![{logo_text}](https://img.shields.io/badge/{logo_text.replace(' ', '%20')}-{c}?style=flat-square)"

def generate_toc(items):
    """生成目录"""
    toc = "\n## 目录\n\n"
    for item in items:
        slug = item.lower().replace(" ", "-").replace(".", "")
        toc += f"- [{item}](#{slug})\n"
    return toc

def generate_feature_card(features):
    """生成功能卡片"""
    cards = "\n## 功能特点\n\n"
    emojis = ["🎮", "⚔️", "🛡️", "💎", "🎯", "🚀", "🔧", "✨"]
    for i, f in enumerate(features):
        emoji = emojis[i % len(emojis)]
        cards += f"- {emoji} **{f}**\n"
    return cards

def generate_installation(steps):
    """生成安装说明"""
    inst = "\n## 安装\n\n"
    inst += "```bash\n"
    for step in steps:
        inst += f"{step}\n"
    inst += "```\n"
    return inst

def generate_contribution():
    """生成贡献指南"""
    return """
## 贡献

欢迎提交 Pull Request 或创建 Issue！

1. Fork 本仓库
2. 创建分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. 推送分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request
"""

def generate_license(license_type):
    """生成许可证说明"""
    licenses = {
        "MIT": "MIT License - 详见 [LICENSE](LICENSE) 文件",
        "Apache": "Apache License 2.0 - 详见 [LICENSE](LICENSE) 文件",
        "GPL": "GNU General Public License v3.0 - 详见 [LICENSE](LICENSE) 文件",
        "BSD": "BSD License - 详见 [LICENSE](LICENSE) 文件",
        "None": "本项目未采用任何许可证"
    }
    return f"\n## 许可证\n\n{licenses.get(license_type, licenses['MIT'])}\n"

def generate_readme():
    """交互式生成 README"""
    print("=" * 50)
    print("GitHub README 生成器")
    print("=" * 50)
    print()

    project_name = input("项目名称: ").strip()
    description = input("项目描述: ").strip()

    print("\n功能列表 (输入时用 | 分隔，回车跳过):")
    features_input = input("例如: 角色移动|战斗系统|存档功能: ").strip()
    features = [f.strip() for f in features_input.split("|")] if features_input else []

    print("\n安装步骤 (输入时用 | 分隔):")
    steps_input = input("例如: git clone https://github.com/...|cd project|npm install: ").strip()
    steps = [s.strip() for s in steps_input.split("|")] if steps_input else []

    print("\n许可证: MIT / Apache / GPL / BSD / None")
    license_type = input("选择许可证 (直接回车=MIT): ").strip() or "MIT"

    # 生成 badges
    badges = f"{generate_badge(project_name, 'blue')} "
    badges += f"{generate_badge('Python', 'yellow')}"
    if features:
        badges += f" {generate_badge(f'{len(features)} Features', 'green')}"

    # 组装 README
    readme = f"# {project_name}\n\n"
    readme += f"{badges}\n\n"
    readme += f"## 简介\n\n{description}\n\n"

    if features:
        readme += generate_feature_card(features)

    if steps:
        readme += generate_installation(steps)

    if features:
        readme += generate_toc(features)

    readme += generate_license(license_type)
    readme += generate_contribution()

    # 写文件
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)

    print()
    print("=" * 50)
    print("README.md 生成成功！")
    print("=" * 50)
    print()
    print(readme)

if __name__ == "__main__":
    generate_readme()
