# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Check C4: Agent E2's knowledge export for isvara.io matches its schema (R-EXPORT-001, T-EXPORT-001a).

Agent E2 owns the export (contract C4 in spec/design/system.md). This check runs agent-e2's export tool,
project/tools/knowledge_export.py, on the agent-e2 clone and validates every file of the result against
contract-checks/knowledge_export_schema.json, then checks what a schema cannot:
  - every `related`, `internal_derive` and image path of every record resolves to a record or an image file of the export,
  - every record of human-knowledge/records.json has its file, and the file's fingerprint is the record's,
  - every file of human-knowledge/ of the export has a record,
  - every question record of questions/records.json cites knowledge files that are records of the export, with their fingerprints, and `cites_no_file` agrees with the list, and a `main_knowledge` (optional, R-E2-036) is one of the files listed,
  - the manifest's counts equal the records written.
When the isvara clone holds build/website/book/export-pin.json, it also checks that isvara's copy of the schema equals this one,
so both sides check against the same file (R-EXPORT-001).

A failure names the file and the record. contract-checks/test_knowledge_export.py plants a break of each kind.
It reads the clones and connects to nothing.
Exit 0: no difference. Exit 1: a difference. Exit 2: the export could not be written.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
SCHEMA = HERE / "knowledge_export_schema.json"
ISVARA_SCHEMA_COPY = "build/website/book/export/knowledge_export_schema.json"
ISVARA_PIN = "build/website/book/export-pin.json"


def load_schema() -> dict:
    return json.loads(SCHEMA.read_text(encoding="utf-8"))


def _type_ok(value, name: str) -> bool:
    if name == "string":
        return isinstance(value, str)
    if name == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if name == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if name == "boolean":
        return isinstance(value, bool)
    if name == "array":
        return isinstance(value, list)
    if name == "object":
        return isinstance(value, dict)
    if name == "null":
        return value is None
    return False


def validate(value, node: dict, defs: dict, where: str = "$") -> list[str]:
    """The subset of JSON Schema both sides read: type, enum, pattern, minLength, minItems, required, properties,
    additionalProperties (false or a schema), items, anyOf, $ref. Returns one message per difference, each with its path."""
    if "$ref" in node:
        return validate(value, defs[node["$ref"].rsplit("/", 1)[1]], defs, where)
    if "anyOf" in node:
        trials = [validate(value, n, defs, where) for n in node["anyOf"]]
        return [] if any(not t for t in trials) else [f"{where}: matches none of the allowed shapes"]
    out: list[str] = []
    if "type" in node and not _type_ok(value, node["type"]):
        return [f"{where}: expected {node['type']}, found {type(value).__name__}"]
    if "enum" in node and value not in node["enum"]:
        out.append(f"{where}: {value!r} is not one of {node['enum']}")
    if isinstance(value, str):
        if "pattern" in node and not re.search(node["pattern"], value):
            out.append(f"{where}: {value!r} does not match {node['pattern']}")
        if "minLength" in node and len(value) < node["minLength"]:
            out.append(f"{where}: shorter than {node['minLength']}")
    if isinstance(value, list):
        if "minItems" in node and len(value) < node["minItems"]:
            out.append(f"{where}: fewer than {node['minItems']} items")
        if "items" in node:
            for i, item in enumerate(value):
                out += validate(item, node["items"], defs, f"{where}[{i}]")
    if isinstance(value, dict):
        for key in node.get("required", []):
            if key not in value:
                out.append(f"{where}: missing field {key}")
        props = node.get("properties", {})
        extra = node.get("additionalProperties", True)
        for key, sub in value.items():
            if key in props:
                out += validate(sub, props[key], defs, f"{where}.{key}")
            elif extra is False:
                out.append(f"{where}: field {key} is not in the schema")
            elif isinstance(extra, dict):
                out += validate(sub, extra, defs, f"{where}.{key}")
    return out


def label(data, where: str, path: str) -> str:
    """Name the record a message about `$.records[i]...` belongs to, by its id or name."""
    m = re.match(r"\$\.records\[(\d+)\]", where)
    if m and isinstance(data, dict):
        rec = data.get("records", [])[int(m.group(1))]
        ident = rec.get("id") or rec.get("name") if isinstance(rec, dict) else None
        if ident:
            return f"{path}: record {ident}: {where[m.end():].lstrip('.') or 'record'}"
    return f"{path}: {where}"


_LIST_MARKER = re.compile(r"^\s*[-*]\s+")
_OPTION_LINE = re.compile(r"^\s*[-*]\s*([A-Z])\.\s+(.*\S)\s*$")


def question_counts(text: str) -> tuple[int, dict[str, int], list[str], int]:
    """Recount a question from its text by the rule of R-E2-036: the words of the `## Prompt` section without the lettered
    option lines and without each line's leading list marker, the words of each option, and the letters under `## Answers`."""
    sections = list(re.finditer(r"^## (.+?)\s*$", text, re.M))
    prompt, answers = "", ""
    for i, h in enumerate(sections):
        body = text[h.end():sections[i + 1].start() if i + 1 < len(sections) else len(text)]
        if h.group(1).strip().lower() == "prompt":
            prompt = body
        elif h.group(1).strip().lower() == "answers":
            answers = body
    words, options = 0, {}
    for line in prompt.splitlines():
        o = _OPTION_LINE.match(line)
        if o:
            options[o.group(1)] = len(o.group(2).split())
        else:
            words += len(_LIST_MARKER.sub("", line).split())
    meta = re.search(r"## Metadata\s*```yaml\n(.*?)```", text, re.S)
    attachments = ((yaml.safe_load(meta.group(1)) or {}).get("attachments") or []) if meta else []
    return words, options, [a.strip() for a in answers.strip().split(",") if a.strip()], len(attachments)


def check_export(export: Path) -> list[str]:
    """Every difference between an export folder and the schema, each naming its file and record."""
    schema = load_schema()
    defs = schema["$defs"]
    problems: list[str] = []
    data: dict[str, object] = {}
    for rel, root in schema["files"].items():
        f = export / rel
        if not f.is_file():
            problems.append(f"{rel}: missing from the export")
            continue
        try:
            data[rel] = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            problems.append(f"{rel}: not JSON ({e})")
            continue
        for msg in validate(data[rel], defs[root], defs):
            m = re.match(r"(\$[^:]*): (.*)", msg)
            problems.append(label(data[rel], m.group(1), rel) + ": " + m.group(2) if m else f"{rel}: {msg}")
    ai = data.get("ai-knowledge/records.json")
    if isinstance(ai, dict):
        ids = {r.get("id") for r in ai.get("records", []) if isinstance(r, dict)}
        for r in ai.get("records", []):
            if not isinstance(r, dict):
                continue
            for field in ("related", "internal_derive"):
                for target in r.get(field, []) if isinstance(r.get(field), list) else []:
                    if target not in ids:
                        problems.append(f"ai-knowledge/records.json: record {r.get('id')}: {field} {target} is no record of the export")
            for im in r.get("images", []) if isinstance(r.get("images"), list) else []:
                if isinstance(im, dict) and not (export / "ai-knowledge" / str(im.get("path", ""))).is_file():
                    problems.append(f"ai-knowledge/records.json: record {r.get('id')}: image {im.get('path')} is no file of the export")
    human = data.get("human-knowledge/records.json")
    if isinstance(human, dict):
        named = set()
        for r in human.get("records", []):
            if not isinstance(r, dict) or "name" not in r:
                continue
            named.add(r["name"])
            f = export / "human-knowledge" / r["name"]
            if not f.is_file():
                problems.append(f"human-knowledge/records.json: record {r['name']}: the file is not in the export")
            elif hashlib.sha256(f.read_bytes()).hexdigest() != r.get("fingerprint"):
                problems.append(f"human-knowledge/records.json: record {r['name']}: the fingerprint is not the file's")
        base = export / "human-knowledge"
        for f in sorted(base.rglob("*")):
            rel = f.relative_to(base).as_posix()
            if f.is_file() and rel != "records.json" and rel not in named:
                problems.append(f"human-knowledge/{rel}: the file has no record")
    questions = data.get("questions/records.json")
    if isinstance(questions, dict) and isinstance(ai, dict):
        prints = {r.get("id"): r.get("fingerprint") for r in ai.get("records", []) if isinstance(r, dict)}
        seen = set()
        for r in questions.get("records", []):
            if not isinstance(r, dict) or not isinstance(r.get("knowledge"), list):
                continue
            if r.get("id") in seen:
                problems.append(f"questions/records.json: record {r.get('id')}: the id is listed twice")
            seen.add(r.get("id"))
            if isinstance(r.get("text"), str):
                words, options, answers, attachments = question_counts(r["text"])
                for field, value in (("scenario_words", words), ("longest_option_words", max(options.values(), default=0)),
                                     ("options", len(options)), ("correct", len(answers)), ("attachments", attachments)):
                    if r.get(field) != value:
                        problems.append(f"questions/records.json: record {r.get('id')}: {field} is {r.get(field)}, the text counts {value}")
            if r.get("cites_no_file") != (not r["knowledge"]):
                problems.append(f"questions/records.json: record {r.get('id')}: cites_no_file does not agree with its knowledge list")
            main = r.get("main_knowledge")
            if isinstance(main, str) and main not in {k.get("id") for k in r["knowledge"] if isinstance(k, dict)}:
                problems.append(f"questions/records.json: record {r.get('id')}: main_knowledge {main} is not listed under knowledge")
            for k in r["knowledge"]:
                if prints.get(k.get("id")) is None:
                    problems.append(f"questions/records.json: record {r.get('id')}: knowledge file {k.get('id')} is no record of the export")
                elif prints[k["id"]] != k.get("fingerprint"):
                    problems.append(f"questions/records.json: record {r.get('id')}: the fingerprint of {k.get('id')} is not the record's")
    manifest = data.get("manifest.json")
    if isinstance(manifest, dict) and isinstance(ai, dict) and isinstance(human, dict):
        if manifest.get("ai_knowledge_records") != len(ai.get("records", [])):
            problems.append("manifest.json: ai_knowledge_records is not the number of records written")
        if manifest.get("human_knowledge_records") != len(human.get("records", [])):
            problems.append("manifest.json: human_knowledge_records is not the number of records written")
        if isinstance(questions, dict) and manifest.get("question_records") != len(questions.get("records", [])):
            problems.append("manifest.json: question_records is not the number of records written")
    return problems


def write_export(agent_e2: Path, out: Path) -> bool:
    r = subprocess.run([sys.executable, "project/tools/knowledge_export.py", "--out", str(out)], cwd=agent_e2,
                       capture_output=True, text=True)
    if r.returncode != 0:
        print((r.stdout + r.stderr).strip())
    return r.returncode == 0


def check_isvara_copy(isvara: Path) -> list[str]:
    pin = isvara / ISVARA_PIN
    if not pin.is_file():
        return []
    copy = isvara / ISVARA_SCHEMA_COPY
    if not copy.is_file():
        return [f"{ISVARA_SCHEMA_COPY}: isvara holds a pin but no copy of the schema"]
    if copy.read_bytes() != SCHEMA.read_bytes():
        return [f"{ISVARA_SCHEMA_COPY}: isvara's copy of the schema differs from contract-checks/knowledge_export_schema.json"]
    return []


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repos", type=Path, default=HERE.parents[1], help="the folder that holds the clones")
    ap.add_argument("--export", type=Path, help="check this export folder instead of writing one")
    args = ap.parse_args()
    agent_e2 = args.repos / "agent-e2"
    isvara = args.repos / "isvara"
    print("C4 knowledge export")
    with tempfile.TemporaryDirectory() as tmp:
        export = args.export
        if export is None:
            if not agent_e2.is_dir():
                print(f"ERROR: {agent_e2} not found")
                return 2
            export = Path(tmp) / "export"
            if not write_export(agent_e2, export):
                print("ERROR: agent-e2's export tool did not run")
                return 2
        problems = check_export(export)
    if isvara.is_dir():
        problems += check_isvara_copy(isvara)
    else:
        print("isvara clone not found: its copy of the schema is not checked (not run)")
    for p in problems:
        print("FAIL", p)
    print(f"Knowledge export: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
