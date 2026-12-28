"""Read one plain English abstract. Report measurements and review cues without editing it."""
import argparse
import json
import re
import sys
from pathlib import Path

# Recognise standalone finding labels at paragraph or sentence starts.
LABEL = re.compile(r"(?m)(?:^|(?<=[.!?:]))[ \t]*[（(]([1-9]\d*)[)）](?=\s|[A-Z])")
PAREN = re.compile(r"[(（]([^()（）]+)[)）]")
NUMBER = re.compile(r"(?<![\w.])[+−-]?\d+(?:[,.]\d+)*%?(?!\w)")
ABBR = re.compile(r"\b(?:e\.g|i\.e|et al|Fig|Eq|Dr|vs|No|Figs|U\.S)\.", re.I)


def sentences(text):
    masked = ABBR.sub(lambda m: m[0].replace(".", "\u0001"), text)
    for line in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9"“])', masked.strip()):
        if line:
            yield line.replace("\u0001", ".")


def review(text, maximum=None, numbered=None):
    text = text.strip()
    if not text:
        raise ValueError("Supply one nonempty plain-text abstract.")
    labels = [int(m[1]) for m in LABEL.finditer(text)]
    prose = LABEL.sub(" ", text)
    total = len(text.split())
    failures = []
    if maximum is not None and total > maximum:
        failures.append("over_word_limit")
    if numbered is not None and labels != list(range(1, numbered + 1)):
        failures.append("check_numbering")
    lengths, cues = [], {}
    seen_terms = set()
    for i, line in enumerate(sentences(prose), 1):
        count = len(line.split())
        lengths.append(count)
        reasons = []
        if count > 22 or (i == 1 and count > 18):
            reasons.append("read_aloud")
        if i == 1 and re.search(r"\b(?:is|are|was|were) (?:hindered|hampered|impeded|constrained)\b", line, re.I):
            reasons.append("name_the_problem_directly")
        # A prompt to read the definition in context, never a substitution rule.
        for term in re.findall(r"\b(?:exposure|heterogeneity|disparities|composition|road mix|breakdown)\b", line.lower()):
            if term not in seen_terms:
                if "check_first_use" not in reasons:
                    reasons.append("check_first_use")
                seen_terms.add(term)
        if line.count(",") >= 3 or re.search(r"\b(?:of|for) (?:[\w-]+\s+){6,}(?:was|were|is|are|structured|estimated)\b", line, re.I):
            reasons.append("inspect_stacked_phrases")
        if len(NUMBER.findall(line)) >= 3:
            reasons.append("check_number_density")
        if any(re.search(r"\d", m[1]) and not re.fullmatch(r"[a-zA-Z-]*\d+[a-zA-Z-]*", m[1])
               for m in PAREN.finditer(line)):
            reasons.append("inspect_parenthetical_numbers")
        if re.search(r"[;；—“”]|(?<!\d)[:：]|[:：](?!\d)|(?<!\d)–|–(?!\d)", line):
            reasons.append("inspect_punctuation")
        if reasons:
            cues[i] = reasons
    return dict(whitespace_words=total, words_without_finding_labels=len(prose.split()),
                finding_labels=labels, sentence_words=lengths, review_sentences=cues,
                constraint_issues=failures)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", help="UTF-8 plain text. Default is standard input.")
    parser.add_argument("--max-words", type=int, help="Whitespace count including standalone labels.")
    parser.add_argument("--numbered", type=int, help="Expect this many sequential (1) style labels.")
    args = parser.parse_args()
    if any(v is not None and v < 0 for v in (args.max_words, args.numbered)):
        parser.error("Use nonnegative limits.")
    try:
        text = Path(args.file).read_text(encoding="utf-8-sig") if args.file else sys.stdin.buffer.read().decode("utf-8-sig")
        report = review(text, args.max_words, args.numbered)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return int(bool(report["constraint_issues"]))


if __name__ == "__main__":
    sys.exit(main())
