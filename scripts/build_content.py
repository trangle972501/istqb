#!/usr/bin/env python3
"""Build data/courses.js for the ISTQB Interactive Learning Lab.

Each course is configured in COURSE_SOURCES:
- an English source text extracted from its PDF (content/source/*.txt, see scripts/extract_pdf.py)
- optionally a Vietnamese markdown translation (only CT-GenAI has one)
- authored practice/quiz files in content/<course>/practice-quiz/ch*.json

Hierarchy produced: Course -> Chapter -> Section -> Unit. A unit is a learning objective
(e.g. 1.1.2, with lesson, practice and quiz). A hands-on item with no K-level objective
(e.g. CT-AI HO-3.1.3) also becomes a unit.

Usage:  python3 scripts/build_content.py
"""
import hashlib
import json
import pathlib
from collections import Counter
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
COURSES_JSON = ROOT / "content/courses.json"
OUT_JS = ROOT / "data/courses.js"

COURSE_SOURCES = {
    "ct-genai": {
        "en": ROOT / "content/source/ct-genai-v1.1-en.txt",
        "vi": ROOT / "AI/ct-genai/vi/ISTQB-CT-GenAI-Syllabus-v1.1-vi-day-du.md",
        "lo_prefix": "GenAI",
        "authored": ROOT / "content/ct-genai/practice-quiz",
        "mock": ROOT / "content/ct-genai/mock-exam",
    },
    "ct-ai": {
        "en": ROOT / "content/source/ct-ai-v2.0-en.txt",
        "vi": None,
        "lo_prefix": "AI",
        "authored": ROOT / "content/ct-ai/practice-quiz",
        "translation": ROOT / "content/ct-ai/translation",
        "mock": ROOT / "content/ct-ai/mock-exam",
    },
    "ctfl": {
        "en": ROOT / "content/source/ctfl-v4.0.1-en.txt",
        "vi": None,
        "lo_prefix": "FL",
        "authored": ROOT / "content/ctfl/practice-quiz",
        "translation": ROOT / "content/ctfl/translation",
        "mock": ROOT / "content/ctfl/mock-exam",
    },
}

NOISE = [
    re.compile(r"International Software Testing Qualifications Board"),
    re.compile(r"^=====PAGE \d+====="),
    re.compile(r"^\s*\d{1,3}\s*$"),  # stray page numbers
    re.compile(r"^\s*\d{2}/\d{2}/\d{4}\s*$"),
    re.compile(r"Page \d+ of \d+"),
]
DOTTED = "...."  # table-of-contents leader
REPEAT_MIN = 6   # a long line repeated this often is a running header or footer


def clean_lines(path):
    keep = [ln.rstrip() for ln in path.read_text(encoding="utf-8").split("\n")
            if not any(p.search(ln) for p in NOISE)]
    counts = {}
    for ln in keep:
        s = ln.strip()
        if len(s) >= 12:
            counts[s] = counts.get(s, 0) + 1
    repeated = {s for s, n in counts.items() if n >= REPEAT_MIN and not re.match(r"^[A-Za-z-]+\d", s)}
    return [ln for ln in keep if ln.strip() not in repeated]


def join_paragraphs(block_lines):
    """Turn hard-wrapped PDF lines into markdown paragraphs and bullets."""
    out, para = [], []

    def flush():
        if para:
            out.append(" ".join(para).strip())
            para.clear()

    for ln in block_lines:
        s = ln.strip()
        if not s:
            flush()
            continue
        if s.startswith(("•", "▪", "◦")):
            flush()
            out.append("- " + s.lstrip("•▪◦").strip())
            continue
        if out and out[-1].startswith("- ") and not para and s[0].islower():
            out[-1] += " " + s  # continuation of a bullet
            continue
        para.append(s)
        if len(s) < 85 and s.endswith((".", ":")):  # short full-stop line ends a paragraph
            flush()
    flush()
    return "\n\n".join(out)


# ---------------------------------------------------------------- Vietnamese
def parse_vi(path):
    """Vietnamese CT-GenAI translation (markdown with ##/### headings)."""
    lines = path.read_text(encoding="utf-8").split("\n")
    chapters, sections, lessons, los = {}, {}, {}, {}
    chap_re = re.compile(r"^# (\d) (.+?) – (\d+) phút")
    sec_re = re.compile(r"^## (\d\.\d) (.+)$")
    sub_re = re.compile(r"^### (\d\.\d\.\d) (.+)$")
    lo_re = re.compile(r"^\| (\d\.\d\.\d) \| (.+?) \| (K\d) \|")
    cur = None
    for ln in lines:
        if re.match(r"^#{1,3} ", ln):
            cur = None
        if m := chap_re.match(ln):
            chapters[m[1]] = {"title": m[2].strip(), "minutes": int(m[3])}
        elif m := sec_re.match(ln):
            sections.setdefault(m[1], m[2].strip())
        elif m := sub_re.match(ln):
            cur = m[1]
            lessons.setdefault(cur, {"title": m[2].strip(), "lines": []})
        elif m := lo_re.match(ln):
            los.setdefault(m[1], {"text": m[2].strip(), "k": m[3]})
        elif cur is not None:
            lessons[cur]["lines"].append(ln)
    units = {k: {"title": v["title"], "md": "\n".join(v["lines"]).strip().strip("-").strip()}
             for k, v in lessons.items()}
    return chapters, sections, units, los


# ------------------------------------------------------------------- English
def parse_en(path, lo_prefix):
    """Parse an ISTQB syllabus text extracted from its PDF."""
    raw = clean_lines(path)
    lo_re = re.compile(rf"^{re.escape(lo_prefix)}-(\d\.\d\.\d)\s*\((K\d)\)\s*(.*)$")
    ho_re = re.compile(r"^HO-(\d\.\d\.\d)\s*\((H\d)\)\s*(.*)$")
    chap_re = re.compile(r"^(\d)\.?\s+(.+?)\s+–\s+(\d+)\s+minutes")
    sec_re = re.compile(r"^(\d\.\d)\.?\s+(\S.*?)\s*$")
    sub_re = re.compile(r"^(\d\.\d\.\d)\.?\s+(\S.*?)\s*$")
    end_re = re.compile(r"^\d+\.?\s+(List of Abbreviations|AI-Specific Terms|References|Trademarks|Appendix|Index|Glossary)\b")
    heading_re = re.compile(r"^\d(\.\d){0,2}\.?\s+\S")
    unit_start = re.compile(r"^(?:[A-Za-z]{2,}|HO)-\d\.\d\.\d\s*\(")

    chapters, sections, los, hos = {}, {}, {}, {}
    for ln in raw:  # chapter titles come from the table of contents
        m = chap_re.match(ln.strip())
        if m:
            chapters.setdefault(m[1], {"title": m[2].strip(), "minutes": int(m[3])})

    def is_chapter_heading(line):
        # body chapter headings may lack the "– N minutes" part, so match the known title
        for num, ch in chapters.items():
            if line.startswith(num + " ") and ch["title"][:25] in line:
                return True
        return False

    def read_wrapped(i, first):
        text, j = first, i + 1
        while j < len(raw):
            nxt = raw[j].strip()
            if (not nxt or unit_start.match(nxt) or heading_re.match(nxt)
                    or chap_re.match(nxt) or nxt.startswith(("Chapter", "Learning Objectives"))):
                break
            if text.endswith(".") or nxt.startswith("="):
                break
            text += " " + nxt
            j += 1
        return text.strip(), j

    segments = []  # body sub-sections in document order
    cur_seg, cur_sec, seen_body, done = None, None, False, False
    i = 0
    while i < len(raw):
        s = raw[i].strip()
        if DOTTED in s or not s:
            i += 1
            continue
        if end_re.match(s) and seen_body:
            done = True
        if done:
            i += 1
            continue
        if m := lo_re.match(s):
            cur_seg = None
            text, j = read_wrapped(i, m[3].strip())
            los.setdefault(m[1], {"text": text, "k": m[2]})
            i = j
            continue
        if m := ho_re.match(s):
            cur_seg = None
            text, j = read_wrapped(i, m[3].strip())
            hos.setdefault(m[1], {"text": text, "h": m[2]})
            i = j
            continue
        if chap_re.match(s) or is_chapter_heading(s):
            cur_seg, cur_sec = None, None
            seen_body = True
        elif m := sub_re.match(s):
            seen_body = True
            # a sub-heading may wrap: keep joining continuation lines
            title, j = m[2].strip(), i + 1
            while (j < len(raw) and raw[j].strip() and not heading_re.match(raw[j].strip())
                   and not unit_start.match(raw[j].strip()) and DOTTED not in raw[j]
                   and (raw[j].strip()[0].islower() or title.endswith(",")
                        or title.split()[-1].lower() in {"in", "with", "and", "of", "for", "to", "the", "on"})):
                title += " " + raw[j].strip()
                j += 1
            cur_seg = {"code": m[1], "title": title, "lines": [], "section": cur_sec}
            segments.append(cur_seg)
            i = j
            continue
        elif m := sec_re.match(s):
            # section intro text: used only as fallback for objectives with no sub-heading
            cur_sec = m[1]
            cur_seg = {"code": m[1], "title": m[2].strip(), "lines": [], "section": m[1], "pseudo": True}
            segments.append(cur_seg)
            sections.setdefault(m[1], m[2].strip())
        elif cur_seg is not None:
            cur_seg["lines"].append(raw[i])
        i += 1
    return chapters, sections, los, hos, segments


def build_en_units(los, hos, segments):
    """Map body sub-sections to units; sub-sections without an objective are folded
    into the preceding unit of the same section (or the next one if none precedes)."""
    unit_codes = set(los) | (set(hos) - set(los))
    owner, pending, last_unit = {}, [], None
    for idx, seg in enumerate(segments):
        if seg.get("pseudo"):
            continue
        if seg["code"] in unit_codes:
            owner[idx] = seg["code"]
            for p in pending:
                if segments[p]["section"] == seg["section"]:
                    owner[p] = seg["code"]
            pending = [p for p in pending if p not in owner]
            last_unit = seg
        elif last_unit is not None and last_unit["section"] == seg["section"]:
            owner[idx] = last_unit["code"]
        else:
            pending.append(idx)

    primary, extras = {}, {}
    for idx, seg in enumerate(segments):
        code = owner.get(idx)
        if code is None:
            continue
        if seg["code"] == code:
            primary[code] = seg
        else:
            extras.setdefault(code, []).append(seg)

    section_intro, section_title = {}, {}
    for seg in segments:
        if seg.get("pseudo"):
            section_intro.setdefault(seg["section"], []).extend(seg["lines"])
            section_title.setdefault(seg["section"], seg["title"])
    units, used_intro = {}, set()
    for code in unit_codes:
        seg = primary.get(code)
        parts = [join_paragraphs(seg["lines"])] if seg else []
        sec = code.rsplit(".", 1)[0]
        if not seg and sec in section_intro and sec not in used_intro:
            used_intro.add(sec)  # first objective without its own sub-heading carries the section intro
            parts.append(join_paragraphs(section_intro[sec]))
        for ex in extras.get(code, []):
            body = join_paragraphs(ex["lines"])
            if body:
                parts.append(f"#### {ex['title']}\n\n{body}")
        if seg:
            title = seg["title"]
        elif sec in section_title and parts and parts[0] != "" and sec in used_intro:
            title = section_title[sec]  # objective taught inside its section intro
        else:
            title = los[code]["text"] if code in los else hos[code]["text"]
        units[code] = {"title": title, "md": "\n\n".join(p for p in parts if p)}
    missing = sorted(unit_codes - set(primary), key=lambda c: tuple(map(int, c.split("."))))
    if missing:
        print("WARNING: no body text for", missing, file=sys.stderr)
    return units


# -------------------------------------------------------------------- build
def code_key(c):
    return tuple(map(int, c.split(".")))


def lesson_fingerprint(c, los, hos, en_units):
    """Fingerprint of one unit's English source (title, lesson text, objective, hands-on).
    A Vietnamese lesson stores it in its "src" field; if the English changes, the
    translation is out of date."""
    ho = hos.get(c)
    lo_text = los.get(c, {}).get("text") or (ho["text"] if ho else "")
    ho_text = ho["text"] if ho else ""
    en_u = en_units.get(c, {})
    blob = json.dumps({"t": en_u.get("title", ""), "m": en_u.get("md", ""), "o": lo_text, "h": ho_text},
                      ensure_ascii=False, sort_keys=True)
    return hashlib.sha1(blob.encode("utf-8")).hexdigest()[:16]


def load_translation(dirpath):
    """Vietnamese texts: <dir>/chN.json holds {code: {title, objective, md}} and
    <dir>/titles.json holds {"chapters": {num: title}, "sections": {code: title}}."""
    units, titles = {}, {"chapters": {}, "sections": {}}
    if dirpath and dirpath.exists():
        for f in sorted(dirpath.glob("ch*.json")):
            units.update(json.loads(f.read_text(encoding="utf-8")))
        t = dirpath / "titles.json"
        if t.exists():
            titles = json.loads(t.read_text(encoding="utf-8"))
    return units, titles


def load_authored(dirpath):
    out = {}
    if dirpath and dirpath.exists():
        for f in sorted(dirpath.glob("ch*.json")):
            out.update(json.loads(f.read_text(encoding="utf-8")))
    return out


def build_course(meta):
    src = COURSE_SOURCES.get(meta["id"])
    if not src or not src["en"].exists():
        return dict(meta, chapters=[])

    en_ch, en_sec, los, hos, segments = parse_en(src["en"], src["lo_prefix"])
    en_units = build_en_units(los, hos, segments)
    if src["vi"]:
        vi_ch, vi_sec, vi_units, vi_los = parse_vi(src["vi"])
    else:
        vi_ch, vi_sec, vi_units, vi_los = {}, {}, {}, {}
    authored = load_authored(src["authored"])
    tr_units, tr_titles = load_translation(src.get("translation"))

    unit_codes = sorted(set(los) | set(hos) | set(vi_los), key=code_key)
    stale_lessons = []
    for c in unit_codes:
        t = tr_units.get(c)
        if t and t.get("src") and t["src"] != lesson_fingerprint(c, los, hos, en_units):
            stale_lessons.append(c)
            tr_units[c] = {}  # English source changed after translation: show English
    if stale_lessons:
        print(f"[{meta['id']}] warning: {len(stale_lessons)} lesson translation(s) out of date, English shown: "
              f"{', '.join(stale_lessons[:20])}", file=sys.stderr)
    problems = [f"{c}: no practice/quiz authored" for c in unit_codes if c not in authored]
    if problems:
        print(f"[{meta['id']}] WARNING:\n  " + "\n  ".join(problems), file=sys.stderr)

    chapters = []
    for num in sorted(set(en_ch) | set(vi_ch), key=int):
        ch_en, ch_vi = en_ch.get(num, {}), vi_ch.get(num, {})
        ch_units = [u for u in unit_codes if u.split(".")[0] == num]
        sec_codes = sorted({c.rsplit(".", 1)[0] for c in ch_units} | {s for s in en_sec if s.split(".")[0] == num},
                           key=code_key)
        sections = []
        for sc in sec_codes:
            lo_objs = []
            for c in (u for u in ch_units if u.rsplit(".", 1)[0] == sc):
                lo = los.get(c) or vi_los.get(c) or {}
                ho = hos.get(c)
                en_u = en_units.get(c, {})
                vi_u = vi_units.get(c, {})
                lo_objs.append({
                    "code": c,
                    "k": lo.get("k") or (ho["h"] if ho else ""),
                    "objective": {
                        "vi": tr_units.get(c, {}).get("objective") or vi_los.get(c, {}).get("text", ""),
                        "en": los.get(c, {}).get("text") or (ho["text"] if ho else ""),
                    },
                    "hands_on": ({"code": "HO-" + c, "h": ho["h"], "text": ho["text"]}
                                 if (ho and c in los) else None),
                    "lesson": {
                        "title": {"vi": tr_units.get(c, {}).get("title") or vi_u.get("title", ""), "en": en_u.get("title", "")},
                        "md": {"vi": tr_units.get(c, {}).get("md") or vi_u.get("md", ""), "en": en_u.get("md", "")},
                    },
                    "practice": authored.get(c, {}).get("practice", {}),
                    "quiz": authored.get(c, {}).get("quiz", {}),
                })
            sections.append({
                "code": sc,
                "title": {"vi": tr_titles.get("sections", {}).get(sc) or vi_sec.get(sc, ""), "en": en_sec.get(sc, "")},
                "los": sorted(lo_objs, key=lambda x: code_key(x["code"])),
            })
        chapters.append({
            "num": num,
            "title": {"vi": tr_titles.get("chapters", {}).get(num) or ch_vi.get("title", ""), "en": ch_en.get("title", "")},
            "minutes": ch_vi.get("minutes") or ch_en.get("minutes", 0),
            "sections": [s for s in sections if s["los"]],
        })
    return dict(meta, chapters=chapters)


EXAM_SIZE = 40  # questions per mock exam


def _norm_opt(text):
    """Comparable form of an option: no label, no trailing punctuation or brackets."""
    text = re.sub(r"^[A-Za-z0-9]{1,2}[.)]\s*", "", text.strip())
    return re.sub(r"[\s\].,;:]+$", "", text).lower()


def source_hash(q, expl_en):
    """Fingerprint of one source question. A Vietnamese translation stores it, so
    the build can tell when the English source changed after the translation."""
    blob = json.dumps({"q": q["question"], "o": q["options"], "a": q["answer"], "e": expl_en},
                      ensure_ascii=False, sort_keys=True)
    return hashlib.sha1(blob.encode("utf-8")).hexdigest()[:16]


def option_label(opt):
    m = re.match(r"^([A-Za-z0-9]{1,2})[.)]", opt.strip())
    return m.group(1) if m else ""


def match_explanations(options, expl):
    """Return one explanation per option.

    Source keys are usually the option text, but some are truncated ("...") or
    differ by a stray bracket. Fall back to those matches, then to source order.
    """
    expl = expl or {}
    out, missed = [], 0
    for o in options:
        if o in expl:
            out.append(expl[o]); continue
        hit = [k for k in expl if k.endswith("...") and o.startswith(k[:-3].rstrip())]
        if not hit:
            hit = [k for k in expl if _norm_opt(k) == _norm_opt(o)]
        if hit:
            out.append(expl[hit[0]])
        else:
            missed += 1
            out.append(None)
    if missed:
        if len(expl) == len(options):
            return list(expl.values())  # same count: trust the source order
        print(f"    warning: {missed} explanation(s) could not be matched to options")
        return [x or "" for x in out]
    return out


def build_mock_exams(mock_dir):
    """Split the mock-exam question bank into exams of EXAM_SIZE questions.

    Each question keeps its options in source order; `answers` holds the
    indexes of the correct options (one or more). Vietnamese text is merged
    by question id and falls back to English when a translation is missing.
    """
    if mock_dir is None or not (mock_dir / "quizz-en.json").exists():
        return []
    en_items = json.loads((mock_dir / "quizz-en.json").read_text(encoding="utf-8"))
    seen = Counter(str(q["id"]) for q in en_items)
    dups = [k for k, n in seen.items() if n > 1]
    if dups:
        print(f"    warning: duplicate question ids {', '.join(dups)} (display numbers still follow order)")
    vi_dir = mock_dir / "vi"  # Vietnamese part-*.json files
    vi_map = {}
    for f in sorted(vi_dir.glob("part-*.json")) if vi_dir.exists() else []:
        for x in json.loads(f.read_text(encoding="utf-8")):
            vi_map[str(x["id"])] = x

    questions, missing_vi, stale_vi, bad_vi = [], [], [], []
    for q in en_items:
        opts_en = q["options"]
        answers = [opts_en.index(a) for a in q["answer"]]  # raises if an answer is not an option
        expl_en = match_explanations(opts_en, q.get("explaination"))
        qid = str(q["id"])
        v = vi_map.get(qid)
        h = source_hash(q, expl_en)
        expl_map = v.get("explaination", {}) if v else {}  # keyed by the Vietnamese option text
        usable = bool(v) and len(v.get("options", [])) == len(opts_en) and all(o in expl_map for o in v["options"])
        if usable and [option_label(o) for o in v["options"]] != [option_label(o) for o in opts_en]:
            usable = False; bad_vi.append(qid)          # option labels must match the source
        if usable and v.get("src") and v["src"] != h:
            usable = False; stale_vi.append(qid)        # source changed after this translation
        if usable:
            q_vi, opts_vi = v["question"], v["options"]
            expl_vi = [expl_map[o] for o in opts_vi]
        else:
            missing_vi.append(qid)
            q_vi, opts_vi, expl_vi = q["question"], opts_en, expl_en
        questions.append({
            "id": str(q["id"]),
            "question": {"vi": q_vi, "en": q["question"]},
            "options": {"vi": opts_vi, "en": opts_en},
            "answers": answers,
            "images": list(q.get("images", [])),
            "explain": {"vi": expl_vi, "en": expl_en},
        })

    exams = []
    for i in range(0, len(questions), EXAM_SIZE):
        n = i // EXAM_SIZE + 1
        exams.append({
            "num": n,
            "title": {"vi": f"Đề {n}", "en": f"Exam {n}"},
            "questions": questions[i:i + EXAM_SIZE],
        })
    if stale_vi:
        print(f"    warning: {len(stale_vi)} translation(s) out of date with source, English shown: {', '.join(stale_vi[:20])}")
    if bad_vi:
        print(f"    warning: {len(bad_vi)} translation(s) with wrong option labels, English shown: {', '.join(bad_vi[:20])}")
    print(f"  {mock_dir.parent.name}: {len(exams)} mock exam(s), {len(questions)} questions"
          + (f"; {len(missing_vi)} question(s) without Vietnamese (English shown)" if missing_vi else ""))
    return exams


def main():
    meta = json.loads(COURSES_JSON.read_text(encoding="utf-8"))
    courses = [build_course(m) for m in meta["courses"]]
    for c in courses:
        c["mockExams"] = build_mock_exams((COURSE_SOURCES.get(c["id"]) or {}).get("mock"))
    payload = {"generated_by": "scripts/build_content.py", "courses": courses}
    OUT_JS.parent.mkdir(parents=True, exist_ok=True)
    OUT_JS.write_text(
        "/* Generated by scripts/build_content.py - do not edit by hand. */\n"
        "window.ISTQB_DATA = " + json.dumps(payload, ensure_ascii=False, indent=1) + ";\n",
        encoding="utf-8",
    )
    for c in courses:
        units = sum(len(s["los"]) for ch in c["chapters"] for s in ch["sections"])
        secs = sum(len(ch["sections"]) for ch in c["chapters"])
        print(f"{c['code']}: {len(c['chapters'])} chapters, {secs} sections, {units} units")
    print(f"Wrote {OUT_JS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
