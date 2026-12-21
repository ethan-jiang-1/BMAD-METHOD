#!/usr/bin/env python3
"""BMAD-METHOD 消化层一致性检查。

检查六类问题（对应 _digested/MAINTAINING.md 的维护约定）：
  1. 链接：_digested/ 与 _faq_on_digested/ 内所有 .md 相对链接可解析且不越出仓库
  2. 孤儿页：digest 单页至少被一个索引或其他页面引用
  3. 覆盖：bmad-core 每个 agent 在 _digested/agents/ 有单页且被索引引用
  4. 覆盖：bmad-core 每个 workflow id 在 _digested/workflows/README.md 被提及
  5. FAQ 结构：编号连续、每问含 question.md + answer.md、首页有入口链接
  6. 计数漂移：digest 事实基线（MAINTAINING.md）与源码目录计数一致

用法：python3 _digested/tools/check_docs.py   （退出码 0 = 通过）
"""
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DIGEST = os.path.join(ROOT, "_digested")
FAQ = os.path.join(ROOT, "_faq_on_digested")
CORE = os.path.join(ROOT, "bmad-core")

problems = []
notes = []


def fail(msg):
    print(f"❌ {msg}")
    sys.exit(2)


def read_text(path):
    """读取 UTF-8 文本；读不了按问题记录并返回空串。"""
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except (OSError, UnicodeDecodeError) as exc:
        problems.append(f"[读取] {os.path.relpath(path, ROOT)}: {exc}")
        return ""


def safe_listdir(path):
    """列目录；失败返回空列表（存在性由调用方另行记录）。"""
    try:
        return sorted(os.listdir(path))
    except OSError as exc:
        problems.append(f"[目录] {os.path.relpath(path, ROOT)}: {exc}")
        return []


def resolve_in_repo(base_dir, rel_link):
    """把 markdown 相对链接解析为仓库内绝对路径；越界或异常返回 None。"""
    try:
        target = os.path.normpath(os.path.join(base_dir, rel_link))
    except (ValueError, TypeError):
        return None
    if not target.startswith(ROOT + os.sep):
        return None
    return target


def md_files(base):
    out = []
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in (".git", "node_modules", "tools")]
        for fn in filenames:
            if fn.endswith(".md"):
                out.append(os.path.join(dirpath, fn))
    return sorted(out)


def strip_code(text):
    """去掉围栏代码块与行内代码，避免把示例链接当真链接。"""
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    text = re.sub(r"`[^`\n]*`", "", text)
    return text


def extract_links(path, text):
    links = []
    for m in re.finditer(r"\]\(([^)\s]+)\)", text):
        target = m.group(1)
        if target.startswith(("http://", "https://", "mailto:", "#", "mdc:")):
            continue
        links.append(target.split("#")[0])
    return links


# ---- 1. 链接可解析且在仓库内 ----
digest_files = md_files(DIGEST)
faq_files = md_files(FAQ)
all_files = digest_files + faq_files

texts = {f: strip_code(read_text(f)) for f in all_files}

for f in all_files:
    if os.path.basename(f) == "_TEMPLATE.md":
        continue  # 模板里的示例链接不检查
    for link in extract_links(f, texts[f]):
        target = resolve_in_repo(os.path.dirname(f), link)
        if target is None:
            problems.append(f"[链接] {os.path.relpath(f, ROOT)} -> {link}（越出仓库或非法）")
        elif not os.path.exists(target):
            problems.append(f"[链接] {os.path.relpath(f, ROOT)} -> {link}")

# ---- 2. 孤儿页 ----
index_like = {"README.md", "MAINTAINING.md"}
pages = [
    f
    for f in digest_files
    if os.path.basename(f) not in index_like
    and os.path.sep + "_change_log" + os.path.sep not in f
]
link_text = "\n".join(texts[f] for f in all_files)
for p in pages:
    name = os.path.basename(p)
    if name not in link_text:
        problems.append(f"[孤儿] {os.path.relpath(p, ROOT)} 未被任何页面引用")

# ---- 3. agent 覆盖 ----
agents_dir = os.path.join(CORE, "agents")
if not os.path.isdir(agents_dir):
    problems.append("[覆盖] 缺目录 bmad-core/agents/")
    src_agents = []
else:
    src_agents = [f[:-3] for f in safe_listdir(agents_dir) if f.endswith(".md")]
agents_readme = os.path.join(DIGEST, "agents", "README.md")
readme_text = read_text(agents_readme) if os.path.exists(agents_readme) else ""
for aid in src_agents:
    page = os.path.join(DIGEST, "agents", aid + ".md")
    if not os.path.exists(page):
        problems.append(f"[覆盖] agent {aid} 缺单页 _digested/agents/{aid}.md")
    elif f"(./{aid}.md)" not in readme_text:
        problems.append(f"[索引] agent {aid} 未被 _digested/agents/README.md 引用")

# ---- 4. workflow 覆盖 ----
wf_dir = os.path.join(CORE, "workflows")
wf_readme_path = os.path.join(DIGEST, "workflows", "README.md")
wf_readme = read_text(wf_readme_path) if os.path.exists(wf_readme_path) else ""
for wf in safe_listdir(wf_dir) if os.path.isdir(wf_dir) else []:
    if not wf.endswith((".yaml", ".yml")):
        continue
    m = re.search(r"^\s*id:\s*(\S+)", read_text(os.path.join(wf_dir, wf)), re.M)
    if m and m.group(1) not in wf_readme:
        problems.append(f"[覆盖] workflow {m.group(1)} 未在 _digested/workflows/README.md 提及")

# ---- 5. FAQ 结构 ----
if not os.path.isdir(FAQ):
    problems.append("[FAQ] 缺目录 _faq_on_digested/")
    faq_entries = []
else:
    faq_entries = [d for d in safe_listdir(FAQ) if os.path.isdir(os.path.join(FAQ, d)) and re.match(r"^\d{2}_", d)]
expected = [f"{i:02d}_" for i in range(1, len(faq_entries) + 1)]
for i, d in enumerate(faq_entries):
    if not d.startswith(expected[i]):
        problems.append(f"[FAQ] 编号不连续：{d}（期望 {expected[i]}）")
    for req in ("question.md", "answer.md"):
        if not os.path.exists(os.path.join(FAQ, d, req)):
            problems.append(f"[FAQ] {d} 缺 {req}")
faq_readme_path = os.path.join(FAQ, "README.md")
faq_readme = read_text(faq_readme_path) if os.path.exists(faq_readme_path) else ""
for d in faq_entries:
    if f"(./{d}/answer.md)" not in faq_readme:
        problems.append(f"[FAQ] 首页缺 {d}/answer.md 入口链接")

# ---- 6. 计数漂移（与 MAINTAINING.md 事实基线对照） ----
expected_counts = {"agents": 10, "workflows": 6, "templates": 13, "tasks": 21, "checklists": 6}
for name, want in expected_counts.items():
    d = os.path.join(CORE, name)
    if not os.path.isdir(d):
        problems.append(f"[计数] 缺目录 bmad-core/{name}/")
        continue
    n = len([f for f in safe_listdir(d) if not f.startswith(".") and f != "README.md"])
    if n != want:
        notes.append(
            f"[计数] bmad-core/{name}/ 现为 {n}，MAINTAINING 基线为 {want} —— 若为上游变更，请更新基线并记 change log"
        )

# ---- 汇总 ----
if notes:
    print("\n".join(notes))
if problems:
    print(f"\n❌ {len(problems)} 个问题：")
    print("\n".join(problems))
    sys.exit(1)
print(f"✓ 检查通过：{len(all_files)} 个页面，链接/孤儿/覆盖/FAQ 结构均正常；计数核对 {len(expected_counts)} 项")
