#!/usr/bin/env python3
"""Compare the tables and code blocks of the docs with the source files.

Standard library only. It does not import the package.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = "ovos_audio_transformer_plugin_speechbrain_langdetect"
NOT_RUN = {
    "python": "needs the package, a model download and an audio file",
    "bash": "needs a network or a running server",
}
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL",
           "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]

errors = []
compared = []


def check(ok, what):
    compared.append(what)
    if not ok:
        errors.append(what)


def source_facts():
    tree = ast.parse((ROOT / PACKAGE / "__init__.py").read_text())
    facts = {"keys": {}}
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            facts["class"] = node.name
        if isinstance(node, ast.FunctionDef) and node.name == "detect":
            facts["detect"] = [a.arg for a in node.args.args[1:]]
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "langmap":
            facts["langmap"] = ast.literal_eval(node.value)
        if isinstance(node, ast.BoolOp) and isinstance(node.values[0], ast.Call) \
                and ast.unparse(node.values[0].func) == "self.config.get":
            facts["keys"][node.values[0].args[0].value] = node.values[1].value
        if isinstance(node, ast.If) and ast.unparse(node.test).startswith("self.config.get"):
            facts["keys"][node.test.args[0].value] = False
        if isinstance(node, ast.Call) and ast.unparse(node.func) == "super().__init__":
            facts["priority"] = node.args[1].value
        if isinstance(node, ast.Call) and ast.unparse(node.func) == "AudioData":
            facts["rate"], facts["width"] = (a.value for a in node.args[1:])
    return facts


def rows(text, header):
    """Cells of the table that starts with the given header cells."""
    out, inside = [], False
    for line in text.splitlines():
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if cells[:len(header)] == header:
            inside = True
        elif inside and line.startswith("|"):
            if not cells[0].startswith(":"):
                out.append(cells)
        else:
            inside = False
    return out


def main():
    facts = source_facts()
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    entry_points = project["entry-points"]["opm.transformer.audio"]
    (plugin, target), = entry_points.items()
    check(target == f"{PACKAGE}:{facts['class']}", "entry point names the class")

    pages = {p.name: p.read_text() for p in [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]}

    table = {r[0]: r[1] for r in rows(pages["README.md"], ["Key", "Default"])}
    expected = {k: str(v).lower() if isinstance(v, bool) else v for k, v in facts["keys"].items()}
    check(table == expected, f"README key table {table} equals source {expected}")

    langmap = {label: tag.lower() for label, tag in facts["langmap"].items()}
    leader = rows(pages["languages.md"], ["Your language"])
    other = rows(pages["languages.md"], ["Model label"])
    check([r[0] for r in leader] == LEADERS, "leader languages in order")
    for tag, label, returned in leader:
        base = tag.split("-")[0].lower()
        if label == "not supported":
            check(not any(t.split("-")[0] == base for t in langmap.values()), f"{tag} has no label")
        else:
            check(langmap.get(label) == returned and returned.split("-")[0] == base,
                  f"{tag}: {label} -> {returned}")
    listed = {r[1]: r[2] for r in leader if r[1] != "not supported"}
    for label, returned in other:
        check(label not in listed, f"{label} listed once")
        listed[label] = returned
    check(listed == langmap, f"language tables hold the {len(langmap)} labels of the source")
    check([r[1] for r in other] == sorted(r[1] for r in other), "other languages in tag order")
    check(f"table of {len(langmap)} labels" in pages["languages.md"], "label count")

    check(f"priority to {facts['priority']}," in pages["detection.md"], "priority")
    check(f"{facts['width'] * 8}-bit mono audio at {facts['rate']} Hz" in pages["python.md"], "raw audio format")
    signature = "detect(audio_data, valid_langs=None)"
    check(facts["detect"] == ["audio_data", "valid_langs"] and signature in pages["python.md"], signature)
    check(f"{facts['class']}(config=None)" in pages["python.md"], "constructor")

    skipped = []
    for name, text in pages.items():
        for lang, body in re.findall(r"^```(\w+)\n(.*?)^```", text, re.S | re.M):
            if lang == "json":
                data = json.loads(body)
                section = data.get("audio_transformers") or data["listener"]["audio_transformers"]
                check(list(section) == [plugin], f"{name}: json block names {plugin}")
                check(all(set(v) <= set(facts["keys"]) | {"active"} for v in section.values()),
                      f"{name}: json block keys")
            elif lang == "python":
                for node in ast.walk(ast.parse(body)):
                    if isinstance(node, ast.ImportFrom) and node.module == PACKAGE:
                        check([a.name for a in node.names] == [facts["class"]], f"{name}: import")
                    if isinstance(node, ast.keyword) and node.arg == "config":
                        keys = {k.value for k in node.value.keys}
                        check(keys <= set(facts["keys"]), f"{name}: config keys {keys}")
                skipped.append((name, lang))
            elif lang == "bash":
                check(project["name"] in body, f"{name}: bash block names the package")
                skipped.append((name, lang))
            elif lang != "mermaid":
                check(False, f"{name}: no check for a {lang} block")

    for name, lang in skipped:
        print(f"NOT_RUN {name} {lang}: {NOT_RUN[lang]}")
    for what in errors:
        print(f"DIFF {what}")
    print(f"compared: {len(compared)}, differences: {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
