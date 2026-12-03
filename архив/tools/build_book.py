"""Собирает все документы проекта в один файл ВСЯ-ИГРА.md."""
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "ВСЯ-ИГРА.md")

def clean(text):
    # ссылки на .md -> просто текст
    text = re.sub(r"\[([^\]]+)\]\(([^)]+\.md)(#[^)]*)?\)", r"\1", text)
    return text

def demote(text, levels):
    """понижает заголовки на levels, чтобы вложиться в одну иерархию"""
    out = []
    for line in text.split("\n"):
        m = re.match(r"^(#{1,6}) (.*)$", line)
        if m:
            n = min(6, len(m.group(1)) + levels)
            out.append("#" * n + " " + m.group(2))
        else:
            out.append(line)
    return "\n".join(out)

parts = []          # (заголовок части, текст)
toc = []

# 1. Читай меня первым
p = os.path.join(ROOT, "README.md")
if os.path.exists(p):
    parts.append(("Читай меня первым", clean(open(p).read())))

# 2. План прототипа
p = os.path.join(ROOT, "ПЛАН-ПРОТОТИП.md")
if os.path.exists(p):
    parts.append(("План прототипа (единый документ)", clean(open(p).read())))

# 3. docs по номерам
files = sorted(glob.glob(os.path.join(ROOT, "docs", "*.md")))
for f in files:
    name = os.path.basename(f)
    num = name.split("-")[0]
    text = clean(open(f).read())
    first = re.search(r"^#\s+(.*)$", text, re.M)
    title = first.group(1) if first else name
    title = re.sub(r"^(\d+[а-яА-Яa-zA-Z]*[-–]?[а-яА-Яa-zA-Z]*\.\s*)+", "", title)
    parts.append((f"{num}. {title}", text))

# сборка
lines = []
lines.append("# ВСЯ ИГРА — «Имя и Кость»")
lines.append("")
lines.append("Единый документ: план прототипа, механики, лор, прогрессия.")
lines.append(f"Собран из {len(parts)} файлов. Оглавление — ниже.")
lines.append("")
lines.append("---")
lines.append("")
lines.append("## Оглавление")
lines.append("")
for i, (title, _) in enumerate(parts, 1):
    anchor = re.sub(r"[^\wа-яё\s\-]", "", title.lower()).strip().replace(" ", "-")
    lines.append(f"{i}. [{title}](#{i})")
lines.append("")
lines.append("---")

for i, (title, text) in enumerate(parts, 1):
    lines.append("")
    lines.append('<a id="%d"></a>' % i)
    lines.append("")
    lines.append("=" * 60)
    lines.append("")
    lines.append(f"# ЧАСТЬ {i}. {title[0].upper() + title[1:]}")
    lines.append("")
    lines.append(demote(text, 1))
    lines.append("")
    lines.append("---")

# приложение: инструменты
tools = sorted(glob.glob(os.path.join(ROOT, "tools", "*.py")))
if tools:
    lines.append("")
    lines.append("# ПРИЛОЖЕНИЕ. Инструменты проверки")
    lines.append("")
    lines.append("Симуляции на Python 3 без зависимостей — каждая проверяет числа в соответствующей части.")
    lines.append("")
    lines.append("| Файл | Что проверяет |")
    lines.append("|---|---|")
    for t in tools:
        base = os.path.basename(t)
        doc = open(t).read().split('"""')
        desc = doc[1].strip().split("\n")[0] if len(doc) > 2 else ""
        lines.append(f"| `tools/{base}` | {desc} |")
    lines.append("")
    lines.append("Запуск: `python3 tools/sim_alpha.py`")

open(OUT, "w").write("\n".join(lines))
print(f"{OUT}: {os.path.getsize(OUT)//1024} КБ, частей {len(parts)}, инструментов {len(tools)}")
