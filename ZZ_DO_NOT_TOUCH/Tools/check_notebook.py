#!/usr/bin/env python3
"""
check_notebook.py - NOTES_RULEBOOK.md ke rules ko automatically check karta hai.

Sirf Python standard library use hoti hai (kuch install nahi karna).

Use karne ka tarika (repo ki root folder se):
    python ZZ_DO_NOT_TOUCH/Tools/check_notebook.py "01_Python Basic/008_Lists.ipynb"
    python ZZ_DO_NOT_TOUCH/Tools/check_notebook.py --wip "01_Basic_Python/004_Data_Types.ipynb"   # kaam ke dauran (adhuri notebook)
    python ZZ_DO_NOT_TOUCH/Tools/check_notebook.py --all          # saari notebooks
    python ZZ_DO_NOT_TOUCH/Tools/check_notebook.py --readme       # README ka tracker/links bhi check
    python ZZ_DO_NOT_TOUCH/Tools/check_notebook.py --all --readme

Result:
    ❌ Error   = rulebook ka rule toota (fix zaroori)
    ⚠️ Warning = suggestion / chhoti gadbad (dekh lo)
Exit code 1 aata hai agar koi Error mile (AI ke liye "kaam complete" ka signal).
"""
import argparse
import ast
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]   # repo root (ZZ_DO_NOT_TOUCH/Tools/ se 2 level upar)
COURSE_DIR = re.compile(r"^\d{2}_")                 # sirf 01_..., 02_... folders course folders hain
DEVANAGARI = re.compile(r"[\u0900-\u097F]")
H2 = re.compile(r"^##\s+(\d+)\.\s+(.*?)\s*$", re.M)
FILENAME_OK = re.compile(r"^\d{3}_[A-Z][A-Za-z0-9]*(_[A-Za-z0-9]+)*\.ipynb$")


def src(cell):
    s = cell.get("source", "")
    return "".join(s) if isinstance(s, list) else s


def norm_title(t):
    """Heading ka naam compare karne ke liye: emojis/backticks/extra spaces hatao."""
    t = re.sub(r"[`*_]", "", t)
    t = re.sub(r"[^\w&\s]", "", t, flags=re.UNICODE)
    return re.sub(r"\s+", " ", t).strip().lower()


def strip_magics(code):
    return "\n".join(
        ("pass" if l.lstrip().startswith(("%", "!")) else l) for l in code.split("\n")
    )


class Report:
    def __init__(self, name):
        self.name = name
        self.errors = []
        self.warnings = []

    def err(self, msg, cell=None):
        self.errors.append((cell, msg))

    def warn(self, msg, cell=None):
        self.warnings.append((cell, msg))

    def show(self):
        print(f"\n=== {self.name}")
        if not self.errors and not self.warnings:
            print("   ✅ Sab theek hai.")
        for cell, m in self.errors:
            print(f"   ❌ {'[cell %d] ' % cell if cell is not None else ''}{m}")
        for cell, m in self.warnings:
            print(f"   ⚠️  {'[cell %d] ' % cell if cell is not None else ''}{m}")
        print(f"   → {len(self.errors)} Errors, {len(self.warnings)} Warnings")


def check_notebook(path: Path, wip: bool = False, test_mode: bool = False) -> Report:
    rel = path.relative_to(ROOT) if path.is_absolute() and ROOT in path.parents else path
    if "00_Test_Papers" in path.parts:
        test_mode = True
    mode_tag = "  [TEST mode]" if test_mode else ("  [WIP mode]" if wip else "")
    r = Report(str(rel) + mode_tag)
    in_template = "Template" in path.parts and "ZZ_DO_NOT_TOUCH" in path.parts

    # 1. Filename convention
    if not in_template and not FILENAME_OK.match(path.name):
        r.err("Filename convention galat: `NNN_Title_Case.ipynb` hona chahiye (jaise 009_Tuples.ipynb).")

    try:
        nb = json.loads(path.read_text(encoding="utf8"))
    except Exception as e:  # noqa: BLE001
        r.err(f"Notebook JSON valid nahi hai: {e}")
        return r

    cells = nb.get("cells", [])
    if nb.get("nbformat") != 4:
        r.err("nbformat 4 hona chahiye.")
    if not nb.get("metadata", {}).get("kernelspec"):
        r.warn("Notebook metadata mein kernelspec nahi hai.")
    if not cells:
        r.err("Notebook khali hai.")
        return r

    # 2. First cell: Title + Intro + Outline + trailing ---
    first = src(cells[0]).strip()
    if cells[0]["cell_type"] != "markdown" or not first.startswith("# "):
        r.err("Pehla cell markdown hona chahiye aur `# Title` se shuru.", 0)
    else:
        if "**Outline:**" not in first:
            r.err("Pehle cell mein `**Outline:**` (bold) nahi mila.", 0)
        else:
            before_outline = first.split("**Outline:**")[0]
            body = [l for l in before_outline.splitlines()[1:] if l.strip()]
            if not body:
                r.err("Title aur Outline ke beech 2-3 line ki Intro nahi hai (pehle Intro, phir Outline).", 0)
            ol = first.split("**Outline:**")[1]
            numbered = [l.strip() for l in ol.splitlines() if re.match(r"^\s*[-*]\s+\d+[.)]\s", l)]
            if numbered:
                r.err(f"Outline bullets mein haath se numbers likhe hain (`{numbered[0]}`) - bullets bina number ke likho.", 0)
            ob = [re.sub(r"^[-*]\s+", "", l.strip()) for l in ol.splitlines() if re.match(r"^\s*[-*]\s+", l)]
            if not test_mode and [norm_title(b) for b in ob[-2:]] != ["common errors & solutions", "quick revision summary"]:
                r.err("Outline ke last 2 bullets `Common Errors & Solutions` aur `Quick Revision Summary` hone chahiye.", 0)
        if re.search(r"^##\s", first, re.M):
            r.warn("Pehle cell mein topic ka content (`##`) hai - pehle cell mein sirf Title + Intro + Outline hona chahiye.", 0)

    # 3. Sections (## N. Name)
    sections = []  # (cell_idx, number, title)
    for i, c in enumerate(cells):
        if c["cell_type"] != "markdown":
            continue
        s = src(c)
        for m in H2.finditer(s):
            sections.append((i, int(m.group(1)), m.group(2)))
            if i > 0:
                if not s.lstrip().startswith("---"):
                    r.err(f"`## {m.group(1)}. {m.group(2)}` se pehle `---` divider nahi hai.", i)
                elif not re.match(r"^---\s*\n+\s*##\s", s.lstrip()):
                    r.warn("`---` divider ke turant baad `## N.` heading honi chahiye.", i)
    if not sections:
        if wip:
            r.warn("Abhi koi `## N. Topic` section nahi hai (sirf Title+Intro+Outline) - draft ke liye theek hai.")
        else:
            r.err("Koi `## N. Topic` section nahi mila.")
    else:
        nums = [n for _, n, _ in sections]
        if nums != list(range(1, len(nums) + 1)):
            r.err(f"Section numbering 1,2,3... bina gap ke nahi hai: {nums}")
        titles = [norm_title(t) for _, _, t in sections]
        if not wip and not test_mode and titles[-1] != "quick revision summary":
            r.err(f"Aakhri section `Quick Revision Summary` hona chahiye (abhi: `{sections[-1][2]}`).", sections[-1][0])
        if not wip and not test_mode and (len(titles) < 2 or titles[-2] != "common errors & solutions"):
            idx = [k for k, t in enumerate(titles) if t == "common errors & solutions"]
            hint = [t for _, _, t in sections if "error" in t.lower()]
            if idx:
                after = [sections[k][2] for k in range(idx[0] + 1, len(sections) - 1)]
                r.err("`Common Errors & Solutions` Quick Revision se theek pehle hona chahiye, "
                      f"par uske baad `{'`, `'.join(after)}` section aa gaya.")
            elif hint:
                r.err(f"Section ka naam exactly `Common Errors & Solutions` hona chahiye (mila: `{hint[0]}`).")
            else:
                r.err("`Common Errors & Solutions` section mila hi nahi (Quick Revision se theek pehle hona chahiye).")

        # Outline vs actual sections
        if "**Outline:**" in first and not wip:
            outline = first.split("**Outline:**")[1]
            bullets = [re.sub(r"^[-*]\s+", "", l.strip()) for l in outline.splitlines() if re.match(r"^\s*[-*]\s+", l)]
            if len(bullets) != len(sections):
                r.warn(f"Outline mein {len(bullets)} bullets hain par {len(sections)} sections hain - Outline = ek bullet per section.", 0)

    # 4. Last cell: summary table + trailing ---
    last = src(cells[-1]).strip()
    if not wip and not test_mode and not last.endswith("---"):
        r.err("Aakhri cell `---` par khatam hona chahiye.", len(cells) - 1)
    if not wip and "Quick Revision" in last:
        rows = [l for l in last.splitlines() if l.strip().startswith("|")]
        if len(rows) < 3:
            r.err("Quick Revision Summary mein table (header + rows) nahi hai.", len(cells) - 1)
        else:
            header = [h.strip() for h in rows[0].strip().strip("|").split("|")]
            if len(header) != 3 or norm_title(header[0]) != "topic":
                r.warn(f"Summary table ka header `| Topic | Short Summary | Example |` (3 columns) hona chahiye, mila: {header}.", len(cells) - 1)

    # 5. Cell-level checks
    first_heading_idx = sections[0][0] if sections else None
    prev_type = None
    defined_before = set()
    exec_missing = 0
    code_count = 0
    for i, c in enumerate(cells):
        s = src(c)
        if DEVANAGARI.search(s):
            r.err("Devanagari (हिंदी) akshar mile - notes sirf Roman Hinglish mein likho.", i)
        if c["cell_type"] == "markdown":
            if re.search(r"\bLevel\s*[123]\b", s):
                r.warn("Notes mein `Level 1/2/3` jaisa label likha hai - yeh sirf AI ki guide hai, notes mein natural Hinglish likho.", i)
            if len(re.findall(r"^###\s", s, re.M)) > 1:
                r.warn("Ek markdown cell mein ek se zyada `###` Point - har point alag markdown + code pair mein todo.", i)
            for m in re.finditer(r"!\[[^\]]*\]\(([^)]+)\)", s):
                link = m.group(1).strip()
                if link.startswith(("http://", "https://", "data:")):
                    continue
                if "\\" in link:
                    r.err(f"Image link mein backslash `\\` hai, forward slash `/` use karo: {link}", i)
                target = (path.parent / link.replace("%20", " ")).resolve()
                if not target.exists():
                    r.err(f"Image file nahi mili: {link}", i)
        if c["cell_type"] == "code":
            code_count += 1
            lang = c.get("metadata", {}).get("languageId")
            if lang and lang != "python":
                r.err(f"Code cell ka languageId `{lang}` hai, `python` hona chahiye.", i)
            if first_heading_idx is not None and i < first_heading_idx:
                r.err("Code cell pehle `##` heading se bhi pehle hai - pehle heading + explanation, phir code.", i)
            if prev_type == "code":
                r.warn("Do code cells lagataar hain - beech mein markdown explanation hona chahiye (Pair Rule).", i)
            lines = s.split("\n")
            if "❌" not in lines[0]:
                dep = sorted(external_names(s) & defined_before)
                if dep:
                    r.warn(f"Yeh cell upar ke cell ke variable par depend hai ({', '.join(dep)}) - har code cell akela run ho sake, variable isi cell mein banao.", i)
            defined_before |= stored_names(s)
            is_err_cell = bool(lines) and "❌" in lines[0]
            executable = [l for l in lines if l.strip() and not l.strip().startswith("#")]
            if is_err_cell:
                if not executable:
                    r.err("❌ error cell poora comment hai - error example LIVE (uncommented) hona chahiye.", i)
            else:
                try:
                    ast.parse(strip_magics(s))
                except SyntaxError as e:
                    r.err(f"Syntax error (non-error cell): {e.msg} (line {e.lineno}).", i)
            if not c.get("outputs") and executable:
                exec_missing += 1
        prev_type = c["cell_type"]
    if exec_missing and not in_template:
        r.warn(f"{exec_missing} code cells ka output saved nahi hai - commit se pehle Run All karke save karo.")

    # 6. Common Errors section ke andar ❌ aur ✅ hone chahiye
    ce = [s_ for s_ in sections if norm_title(s_[2]) == "common errors & solutions"]
    if ce and not wip:
        start = ce[0][0]
        end = next((s_[0] for s_ in sections if s_[0] > start), len(cells))
        block = cells[start:end]
        has_x = any(c["cell_type"] == "code" and "❌" in src(c).split("\n")[0] for c in block)
        has_ok_md = any(c["cell_type"] == "markdown" and "✅" in src(c) for c in block)
        has_ok_code = any(c["cell_type"] == "code" and "✅" in src(c).split("\n")[0] for c in block)
        if not has_x:
            r.err("Common Errors section mein koi live `# ❌` error code cell nahi mila.", start)
        if not (has_ok_md and has_ok_code):
            r.err("Common Errors ke end mein `### ✅ ... (Solutions)` markdown + `# ✅` working code cell chahiye.", start)

    # 7. Test paper mode: har topic section mein >= 5 code cells (questions) hone chahiye
    if test_mode and sections:
        for idx_s, (s_cell, _, s_title) in enumerate(sections):
            nt = norm_title(s_title)
            if nt in ("common errors & solutions", "quick revision summary"):
                continue
            s_end = sections[idx_s + 1][0] if idx_s + 1 < len(sections) else len(cells)
            q_codes = sum(1 for c in cells[s_cell:s_end] if c["cell_type"] == "code")
            if q_codes < 5:
                r.err(f"Test paper section `{s_title}` mein sirf {q_codes} question cells hain (kam se kam 5 chahiye).", s_cell)
    return r


def course_notebooks():
    return [p for p in sorted(ROOT.glob("*/*.ipynb")) if COURSE_DIR.match(p.parent.name)]


def external_names(code):
    """Cell ke woh names jo cell ke andar bane nahi (upar ke cell se aa rahe hain)."""
    import builtins
    try:
        tree = ast.parse(strip_magics(code))
    except SyntaxError:
        return set()
    stored, loaded = set(), set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Name):
            (stored if isinstance(n.ctx, (ast.Store, ast.Del)) else loaded).add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            stored.add(n.name)
            if isinstance(n, ast.FunctionDef):
                stored.update(a.arg for a in n.args.args + n.args.kwonlyargs)
        elif isinstance(n, ast.Lambda):
            stored.update(a.arg for a in n.args.args)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            stored.update((a.asname or a.name).split(".")[0] for a in n.names)
        elif isinstance(n, ast.ExceptHandler) and n.name:
            stored.add(n.name)
    return loaded - stored - set(dir(builtins))


def stored_names(code):
    try:
        tree = ast.parse(strip_magics(code))
    except SyntaxError:
        return set()
    out = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
            out.add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            out.add(n.name)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            out.update((a.asname or a.name).split(".")[0] for a in n.names)
    return out


def check_readme() -> Report:
    r = Report("README.md")
    p = ROOT / "README.md"
    if not p.exists():
        r.err("README.md nahi mila.")
        return r
    text = p.read_text(encoding="utf8")

    # Progress table links: file exist karti hai? Har notebook table mein hai?
    linked = set()
    for m in re.finditer(r"\]\((\./[^)]+\.ipynb)\)", text):
        rel = m.group(1)
        linked.add(rel[2:].replace("%20", " "))
        if not (ROOT / rel[2:].replace("%20", " ")).exists():
            r.err(f"README link ki file nahi mili: {rel}")
        if " " in rel:
            r.err(f"README link mein space hai, `%20` use karo: {rel}")
    for nbp in course_notebooks():
        rel = nbp.relative_to(ROOT).as_posix()
        if rel not in linked:
            r.err(f"`{rel}` README ki Progress table mein nahi hai.")

    # Daily log -> counts
    rows = re.findall(r"^\|\s*`(\d{2}-[A-Za-z]{3}-\d{2})`[^|]*\|\s*(🟢|🔴|🔵)[^|]*\|", text, re.M)
    days = []
    for d, icon in rows:
        try:
            days.append((dt.datetime.strptime(d, "%d-%b-%y").date(), icon))
        except ValueError:
            r.err(f"Daily Log ki date samajh nahi aayi: {d} (format `19-Dec-26`).")
    days.sort()
    for (d1, _), (d2, _) in zip(days, days[1:]):
        if (d2 - d1).days != 1:
            r.warn(f"Daily Log mein {d1} aur {d2} ke beech din missing hain (har din ki row honi chahiye).")
    done = sum(1 for _, i in days if i == "🟢")
    missed = sum(1 for _, i in days if i == "🔴")
    streak = 0
    for _, i in reversed(days):
        if i == "🟢":
            streak += 1
        else:
            break
    m = re.search(r"Total Study Days:\*\*\s*`(\d+)`.*?Missed Days:\*\*\s*`(\d+)`.*?Current Streak:\*\*\s*`(\d+)", text)
    if not m:
        r.warn("`Total Study Days / Missed Days / Current Streak` line nahi mili.")
    else:
        t_, ms_, st_ = map(int, m.groups())
        if (t_, ms_, st_) != (done, missed, streak):
            r.err(f"Tracker ginti galat: README mein Total={t_}, Missed={ms_}, Streak={st_}; "
                  f"Daily Log ke hisaab se Total={done}, Missed={missed}, Streak={streak}.")

    # Mermaid modules vs Module headings
    nodes = sorted(set(re.findall(r"\bM(\d+)\[\"(\d+)\.", text)))
    heads = re.findall(r"^### Module (\d+):", text, re.M)
    if nodes and len(nodes) != len(heads):
        r.warn(f"Mermaid flow mein {len(nodes)} modules hain par roadmap headings {len(heads)} hain - dono match karao.")
    return r


def main():
    ap = argparse.ArgumentParser(description="NOTES_RULEBOOK.md ke rules check karo.")
    ap.add_argument("files", nargs="*", help="Notebook path(s)")
    ap.add_argument("--all", action="store_true", help="Saari course notebooks check karo")
    ap.add_argument("--wip", action="store_true",
                    help="Kaam chal raha hai (topics add ho rahe hain): 'last 2 sections', Outline-count, last-cell checks skip. Notebook complete hone par bina --wip ke chalao.")
    ap.add_argument("--test", action="store_true",
                    help="Practice Test Paper mode (TEST_RULEBOOK.md): har topic mein >= 5 questions check karo.")
    ap.add_argument("--readme", action="store_true", help="README ka tracker/links bhi check karo")
    a = ap.parse_args()

    targets = [Path(f) for f in a.files]
    if a.all:
        targets += course_notebooks()
    if not targets and not a.readme:
        ap.print_help()
        return 2

    reports = []
    for t in targets:
        t = t if t.is_absolute() else (Path.cwd() / t)
        if not t.exists():
            print(f"❌ File nahi mili: {t}")
            return 2
        reports.append(check_notebook(t.resolve(), wip=a.wip, test_mode=a.test))
    if a.readme:
        reports.append(check_readme())

    for rep in reports:
        rep.show()
    total_e = sum(len(r.errors) for r in reports)
    total_w = sum(len(r.warnings) for r in reports)
    print(f"\n==== Kul: {total_e} Errors, {total_w} Warnings ({len(reports)} files)")
    return 1 if total_e else 0


if __name__ == "__main__":
    sys.exit(main())
