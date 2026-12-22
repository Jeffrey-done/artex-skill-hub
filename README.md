# ARTEX Skill Hub

ARTEX 的外置技能仓库。把技能放在这里，通过 GitHub 分发；ARTEX 主程序不再需要把大体积技能包塞进发布 zip。

## 目录结构

```text
skills/                 每个子目录一个技能（含 SKILL.md）
skills.json             技能清单（id / name / description / path / files）
.github/workflows/ci.yml 轻量校验：SKILL.md frontmatter、名称、目录一致性
```

当前收录 23 个精选技能（17 个安全方法论 + 原有 `api-recon` / `playwright-cli` / `scopesentry` + 3 个二开精选：`waf-bypass` / `exploit-chain` / `command-doctrine`）。

## 在 ARTEX 里拉取

1. 登录 ARTEX → **系统 → 技能库**。
2. 在「从 GitHub 拉取技能」填写：
   - 仓库：`your-account/artex-skill-hub`
   - 分支：`main`（留空 = 默认分支）
   - 子目录：`skills`
   - Token：私有仓库或触发 GitHub 限流时填写，公开仓库通常留空
3. 点击「拉取并安装」。ARTEX 会通过 GitHub API 下载 zipball，把 `skills/` 下每个含 `SKILL.md` 的目录安装到自己的 `skills/`，然后到 **系统 → Skill** 给指定 Agent 打开可见性。

也可以只拉取某个技能：把子目录写成 `skills/<name>`。仓库内同名技能会跳过，除非勾选「覆盖同名技能」。

## 推送到 GitHub

```bash
cd artex-skill-hub
git init -b main
git add .
git commit -m "Initialize ARTEX skill hub"
git remote add origin https://github.com/<your-account>/artex-skill-hub.git
git push -u origin main
```

## 新增技能

```text
skills/<skill-id>/SKILL.md
```

`SKILL.md` 开头必须是 YAML frontmatter，且 `name:` 与目录名一致：

```markdown
---
name: my-skill
description: One-line description used by the Skill router.
---

# my-skill
...
```

不要在目录里放符号链接、`node_modules` 或超过单文件 20MB 的二进制大文件；单个技能不得超过 100MB / 4000 个文件（ARTEX 导入限制）。

## 与 L10 知识库的关系

L10 的 37MB 武器/Payload/Nuclei/MSF 数据不放进本仓库的 `skills/`，也不默认打进 ARTEX 二进制。若需要，单独放在 GitHub Releases 或其他数据仓库，按需下载到 ARTEX 的 `assets/kb/` 使用；主程序未安装知识库不影响破甲、技能路由、WAF 回灌和日常测试。
