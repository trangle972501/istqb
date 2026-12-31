#!/usr/bin/env python3
"""Update the site after you edit source files, and keep translations in sync.

What it does, in order:
  1. Checks every course's mock-exam source (content/<course>/mock-exam/quizz-en.json):
     unique ids, answers that exist in the options, explanations, image files.
  2. Checks the Vietnamese mock-exam translations (content/<course>/mock-exam/vi/part-*.json):
     option labels must match the source, and out-of-date translations are reported.
  3. Stamps verified translations with a fingerprint of their source question, so a later
     edit to the English question is detected automatically.
  4. With --translate, sends the missing or out-of-date questions to the Claude API and
     writes the results to vi/part-auto-*.json (needs the ANTHROPIC_API_KEY environment variable).
  5. Rebuilds data/courses.js (the same as scripts/build_content.py).

Usage:
  python3 scripts/update_content.py                      # check, stamp, rebuild
  python3 scripts/update_content.py --course ct-ai       # only one course
  python3 scripts/update_content.py --translate          # also translate missing / out-of-date questions
  python3 scripts/update_content.py --translate --model claude-sonnet-5-6

Lesson text (the PDF content in content/<course>/ and content/source/) is rebuilt by this script too,
but its Vietnamese translation is not automatic; see docs/HUONG_DAN_CAP_NHAT.md.
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_content as bc  # noqa: E402  (reuses the same parsing and fingerprint rules)

API_URL = "https://api.anthropic.com/v1/messages"
DEFAULT_MODEL = "claude-sonnet-5-6"
BATCH_SIZE = 10

GLOSSARY = """
testing=kiểm thử; tester=người kiểm thử; test case=ca kiểm thử; test suite=bộ kiểm thử;
test condition=điều kiện kiểm thử; test data=dữ liệu kiểm thử; test basis=cơ sở kiểm thử;
test oracle=test oracle; defect=khuyết tật; error=lỗi; failure=sự cố; regression testing=kiểm thử hồi quy;
machine learning=học máy (ML); deep learning=học sâu; neural network=mạng nơ-ron;
training data=dữ liệu huấn luyện; validation data=dữ liệu xác thực; dataset=tập dữ liệu;
overfitting=quá khớp; underfitting=thiếu khớp; bias=thiên lệch; fairness=tính công bằng;
explainability=khả năng giải thích; robustness=tính bền vững; drift=trôi dạt;
metamorphic testing=kiểm thử biến hình; adversarial testing=kiểm thử đối kháng;
A/B testing=kiểm thử A/B; precision=độ chính xác dương (precision); recall=độ phủ dương (recall);
accuracy=độ chính xác (accuracy); coverage=độ bao phủ; acceptance criteria=tiêu chí chấp nhận;
AI-based system=hệ thống dựa trên AI; generative AI=AI tạo sinh;
large language model (LLM)=mô hình ngôn ngữ lớn (LLM); prompt=prompt; fine-tuning=tinh chỉnh;
retrieval-augmented generation (RAG)=sinh tăng cường truy xuất (RAG); hallucination=ảo giác (hallucination);
decision table=bảng quyết định; equivalence partitioning=phân vùng tương đương;
boundary value analysis=phân tích giá trị biên; exploratory testing=kiểm thử khám phá;
risk=rủi ro; requirement=yêu cầu; test level=mức kiểm thử
""".strip()

TRANSLATE_RULES = f"""Bạn dịch câu hỏi thi thử ISTQB từ tiếng Anh sang tiếng Việt.

Quy tắc:
- Trả về MỘT mảng JSON, cùng số phần tử và cùng thứ tự với đầu vào. Không có chữ nào ngoài JSON.
- Mỗi phần tử: {{"id": <giữ nguyên>, "question": "...", "options": ["...", ...], "explaination": {{"<option tiếng Việt>": "<giải thích tiếng Việt>", ...}}}}
- "options": giữ nguyên số lượng, thứ tự và nhãn đầu mỗi đáp án (A., B., 1., a) ...). Chỉ dịch nội dung sau nhãn.
- "explaination": đúng một khóa cho mỗi đáp án tiếng Việt; khóa là chính chuỗi đáp án tiếng Việt đó.
- Giải thích "Correct!"/"Incorrect!" dịch thành "Đúng!"/"Sai!". Không thêm, không bớt ý, không đổi kết luận đúng/sai.
- Giữ nguyên xuống dòng và ký hiệu **đậm** trong câu hỏi. Giữ nguyên tham chiếu đến bảng/hình.
- "Which TWO/THREE..." dịch thành "Chọn HAI/BA...", giữ đúng số đáp án đúng.
- Không dịch tên chuẩn, mã, tên công cụ, số liệu, ký hiệu.
- Thuật ngữ thống nhất: {GLOSSARY}
"""


def load_course_mocks():
    """Yield (course_id, mock_dir) for every course that has a mock-exam folder."""
    for cid, src in bc.COURSE_SOURCES.items():
        mock_dir = src.get("mock")
        if mock_dir and (mock_dir / "quizz-en.json").exists():
            yield cid, mock_dir


def source_questions(mock_dir):
    items = json.loads((mock_dir / "quizz-en.json").read_text(encoding="utf-8"))
    out = []
    for q in items:
        expl = bc.match_explanations(q["options"], q.get("explaination"))
        out.append({"raw": q, "id": str(q["id"]), "expl": expl, "hash": bc.source_hash(q, expl)})
    return out


def check_source(cid, qs):
    problems = []
    ids = [x["id"] for x in qs]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        problems.append(f"duplicate ids: {', '.join(dup)}")
    for x in qs:
        q = x["raw"]
        if not all(a in q["options"] for a in q["answer"]):
            problems.append(f"id {x['id']}: answer is not one of the options")
        if len(q["options"]) < 2:
            problems.append(f"id {x['id']}: fewer than two options")
        keys = set(q.get("explaination", {}).keys())
        if keys and keys != set(q["options"]):
            problems.append(f"id {x['id']}: explanation keys are truncated or differ from options (matched by order)")
        for img in q.get("images", []):
            if not (ROOT / img).exists():
                problems.append(f"id {x['id']}: image not found: {img}")
    print(f"[{cid}] source: {len(qs)} questions")
    for p in problems:
        print(f"    - {p}")
    return problems


def vi_files(mock_dir):
    d = mock_dir / "vi"
    return sorted(d.glob("part-*.json")) if d.exists() else []


def load_vi(mock_dir):
    found = {}
    for f in vi_files(mock_dir):
        for x in json.loads(f.read_text(encoding="utf-8")):
            found.setdefault(str(x["id"]), []).append((f, x))
    return found


def translation_ok(src, vi_item):
    """Labels and explanation keys must match the source exactly before we trust a translation."""
    opts = vi_item.get("options", [])
    if len(opts) != len(src["raw"]["options"]):
        return "option count differs"
    if [bc.option_label(o) for o in opts] != [bc.option_label(o) for o in src["raw"]["options"]]:
        return "option labels differ"
    expl = vi_item.get("explaination", {})
    if any(o not in expl for o in opts):
        return "explanation missing for an option"
    return None


def check_and_stamp(cid, mock_dir, qs):
    """Stamp verified translations with the source fingerprint.

    Returns (missing_ids, stale_ids): questions with no usable translation, and questions
    whose translation was made for an older version of the English source.
    """
    by_id = {x["id"]: x for x in qs}
    translated = load_vi(mock_dir)
    current, stale, invalid, stamped = set(), set(), [], 0
    for qid, entries in translated.items():
        src = by_id.get(qid)
        if src is None:
            print(f"    - orphan translation (no source question with id {qid})")
            continue
        for _, item in entries:
            reason = translation_ok(src, item)
            if reason:
                invalid.append(f"{qid} ({reason})")
                continue
            if item.get("src") and item["src"] != src["hash"]:
                stale.add(qid)
            else:
                current.add(qid)
    # write the fingerprint into verified translations that do not have one yet
    for f in vi_files(mock_dir):
        items = json.loads(f.read_text(encoding="utf-8"))
        changed = False
        for item in items:
            src = by_id.get(str(item.get("id")))
            if src and not item.get("src") and translation_ok(src, item) is None:
                item["src"] = src["hash"]
                changed = True
                stamped += 1
        if changed:
            f.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for msg in invalid:
        print(f"    - translation not usable, English shown: {msg}")
    if stamped:
        print(f"    stamped {stamped} verified translation(s) with source fingerprints")
    stale -= current  # a current translation of the same id wins
    missing = [x["id"] for x in qs if x["id"] not in current and x["id"] not in stale]
    print(f"    translated and current: {len(current)}, out of date: {len(stale)}, missing: {len(missing)}")
    return missing, sorted(stale)


def call_claude(prompt, model, api_key):
    body = json.dumps({"model": model, "max_tokens": 8000,
                       "messages": [{"role": "user", "content": prompt}]}).encode("utf-8")
    req = urllib.request.Request(API_URL, data=body, method="POST", headers={
        "x-api-key": api_key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                data = json.loads(r.read().decode("utf-8"))
            return "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 529) and attempt < 2:
                time.sleep(10 * (attempt + 1)); continue
            raise RuntimeError(f"API error {e.code}: {e.read().decode('utf-8', 'replace')[:300]}")
    raise RuntimeError("API did not respond")


def parse_json_array(text):
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text)
    start, end = text.find("["), text.rfind("]")
    return json.loads(text[start:end + 1])


def translate_missing(cid, mock_dir, qs, ids, model, api_key):
    by_id = {x["id"]: x for x in qs}
    todo = [by_id[i] for i in ids if i in by_id]
    if not todo:
        return 0
    out_items = []
    for b in range(0, len(todo), BATCH_SIZE):
        batch = todo[b:b + BATCH_SIZE]
        payload = [{"id": x["id"], "question": x["raw"]["question"], "options": x["raw"]["options"],
                    "explaination": {o: e for o, e in zip(x["raw"]["options"], x["expl"])}} for x in batch]
        prompt = TRANSLATE_RULES + "\n\nDữ liệu nguồn (JSON):\n" + json.dumps(payload, ensure_ascii=False)
        print(f"    translating {batch[0]['id']}..{batch[-1]['id']} with {model}")
        try:
            result = parse_json_array(call_claude(prompt, model, api_key))
        except Exception as e:  # keep going; the failed batch stays English
            print(f"    ! batch failed, will stay English: {e}")
            continue
        for item in result:
            src = by_id.get(str(item.get("id")))
            if not src:
                continue
            item["id"] = str(item["id"])
            item["src"] = src["hash"]
            reason = translation_ok(src, item)
            if reason:
                print(f"    ! id {item['id']} rejected ({reason}), stays English")
                continue
            out_items.append(item)
    if out_items:
        out = mock_dir / "vi" / f"part-auto-{time.strftime('%Y%m%d-%H%M%S')}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(out_items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"    wrote {len(out_items)} translation(s) to {out.relative_to(ROOT)}")
    return len(out_items)


def lesson_units(cid):
    """English unit fingerprints for one course (same parsing as the build)."""
    src = bc.COURSE_SOURCES[cid]
    if not src["en"].exists():
        return {}
    _, _, los, hos, segments = bc.parse_en(src["en"], src["lo_prefix"])
    en_units = bc.build_en_units(los, hos, segments)
    codes = sorted(set(los) | set(hos), key=bc.code_key)
    return {c: bc.lesson_fingerprint(c, los, hos, en_units) for c in codes}


def check_lessons(cid, tr_dir):
    """Stamp lesson translations that have no fingerprint; report missing and out-of-date units."""
    if not tr_dir or not tr_dir.exists():
        return
    fps = lesson_units(cid)
    if not fps:
        return
    files = sorted(tr_dir.glob("ch*.json"))
    data = {f: json.loads(f.read_text(encoding="utf-8")) for f in files}
    have = {c: (f, e) for f, d in data.items() for c, e in d.items()}
    stamped, stale, bad = 0, [], []
    for f, d in data.items():
        changed = False
        for c, e in d.items():
            if c not in fps:
                bad.append(c); continue
            if not e.get("title") or not e.get("objective") or not e.get("md"):
                bad.append(c)
            if not e.get("src"):
                e["src"] = fps[c]; stamped += 1; changed = True
            elif e["src"] != fps[c]:
                stale.append(c)
        if changed:
            f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    missing = [c for c in fps if c not in have]
    print(f"    lessons: {len(fps)} units; translated and current: {len(fps) - len(missing) - len(stale)}, "
          f"out of date: {len(stale)}, missing: {len(missing)}")
    if stamped:
        print(f"    stamped {stamped} lesson translation(s) with source fingerprints")
    if stale:
        print(f"    out of date (English shown until updated): {', '.join(stale)}")
    if missing:
        print(f"    missing translation (English shown): {', '.join(missing)}")
    if bad:
        print(f"    incomplete translation entries (need title, objective, md): {', '.join(sorted(set(bad)))}")
    return missing, stale


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--course", help="only this course id (ct-genai, ct-ai, ctfl)")
    ap.add_argument("--translate", action="store_true", help="translate missing/out-of-date questions with the Claude API")
    ap.add_argument("--model", default=os.environ.get("ISTQB_TRANSLATE_MODEL", DEFAULT_MODEL))
    args = ap.parse_args()

    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    if args.translate and not api_key:
        print("ANTHROPIC_API_KEY is not set. Set it in your terminal, then run again with --translate.")
        return 2

    problems_total = 0
    for cid, src in bc.COURSE_SOURCES.items():
        if args.course and cid != args.course:
            continue
        if src.get("translation"):
            print(f"[{cid}] lessons")
            check_lessons(cid, src["translation"])
    for cid, mock_dir in load_course_mocks():
        if args.course and cid != args.course:
            continue
        qs = source_questions(mock_dir)
        problems_total += len(check_source(cid, qs))
        missing, stale = check_and_stamp(cid, mock_dir, qs)
        todo = sorted(set(missing) | set(stale), key=lambda s: int(re.sub(r"\D", "", s) or 0))
        if args.translate and todo:
            translate_missing(cid, mock_dir, qs, todo, args.model, api_key)
            missing, stale = check_and_stamp(cid, mock_dir, qs)  # re-check after writing
        elif todo:
            print(f"    run with --translate to translate {len(todo)} question(s)")

    print("\nRebuilding data/courses.js")
    bc.main()
    if problems_total:
        print(f"\nDone with {problems_total} source problem(s) listed above; fix them in the source files and run again.")
    else:
        print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
