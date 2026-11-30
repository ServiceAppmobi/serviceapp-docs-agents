#!/usr/bin/env python3
"""Generate a static API inventory from ASP.NET Web API C# controllers."""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

VERBS = {"HttpGet": "GET", "HttpPost": "POST", "HttpPut": "PUT",
         "HttpDelete": "DELETE", "HttpPatch": "PATCH"}
METHOD = re.compile(
    r"\b(?:public|protected|internal)\s+(?:static\s+)?(?:async\s+)?"
    r"[\w.<>,?\[\]]+\s+(?P<name>\w+)\s*\((?P<params>[^)]*)\)\s*\{",
    re.M,
)
ATTR = re.compile(r"\[(?P<name>HttpGet|HttpPost|HttpPut|HttpDelete|HttpPatch|Route|RoutePrefix)(?:\((?P<args>[^)]*)\))?\]", re.I)

def clean_xml(value):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", value)).strip()

def parse_file(path: Path):
    source = path.read_text(encoding="utf-8-sig", errors="replace")
    classes = list(re.finditer(r"\bclass\s+(\w+Controller)\b", source))
    # Unit fixtures and small partial source files may contain an action without its class.
    contexts = [(m.start(), m.end(), m.group(1), classes[i + 1].start() if i + 1 < len(classes) else len(source))
                for i, m in enumerate(classes)]
    if not contexts:
        contexts = [(0, 0, path.stem, len(source))]
    found = []
    for class_start, class_body_start, controller, class_end in contexts:
        class_source = source[class_body_start:class_end]
        prefix_match = re.search(r"\[RoutePrefix\(\s*\"([^\"]+)\"\s*\)\]", source[max(0, class_start-1200):class_start], re.I)
        prefix = prefix_match.group(1).strip("/") if prefix_match else ""
        for m in METHOD.finditer(class_source):
            absolute = class_body_start + m.start()
            # Read only the immediately preceding documentation/attribute block.
            prior = source[max(class_body_start, absolute-1800):absolute]
            lines = prior.splitlines()
            block_lines = []
            for line in reversed(lines):
                s = line.strip()
                if s.startswith("///") or (s.startswith("[") and s.endswith("]")):
                    block_lines.append(s)
                elif not s and block_lines:
                    break
                elif not s:
                    continue
                else:
                    break
            block = "\n".join(reversed(block_lines))
            attrs = list(ATTR.finditer(block))
            verb_attrs = [a for a in attrs if a.group("name").lower() in {v.lower() for v in VERBS}]
            route_attrs = [a for a in attrs if a.group("name").lower() == "route"]
            if not verb_attrs and not route_attrs:
                continue
            verb = next((v for k, v in VERBS.items() if verb_attrs and verb_attrs[-1].group("name").lower() == k.lower()), "UNSPECIFIED")
            route_attr = route_attrs[-1] if route_attrs else (verb_attrs[-1] if verb_attrs else None)
            route = route_attr.group("args").strip().strip('"') if route_attr and route_attr.group("args") else ""
            full_route = "/".join(x.strip("/") for x in (prefix, route) if x) or f"api/{{controller}}/{m.group('name')}/{{id}}"
            summary_match = re.search(r"<summary>(.*?)</summary>", block, re.S)
            summary = clean_xml(summary_match.group(1)) if summary_match else "No XML summary found."
            param_docs = {k: clean_xml(v) for k, v in re.findall(r'<param\s+name="([^"]+)">(.*?)</param>', block, re.S)}
            params = []
            for raw in m.group("params").split(","):
                raw = raw.strip()
                if not raw:
                    continue
                name = raw.split("=")[0].strip().split()[-1].lstrip("@")
                params.append({"declaration": raw, "name": name, "description": param_docs.get(name, "Description not present in XML comments.")})
            found.append({"controller": controller, "action": m.group("name"), "http_method": verb,
                          "route": full_route, "summary": summary,
                          "signature": source[absolute: absolute + m.end() - m.start()].split("{")[0].strip(),
                          "parameters": params, "source_file": path.name})
    return found

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    source, output = Path(args.source).resolve(), Path(args.output).resolve()
    if not source.exists():
        raise SystemExit(f"Source repository not found: {source}")
    cs = [p for p in source.rglob("*.cs") if not any(x in {"bin", "obj", ".git"} for x in p.parts)]
    actions = []
    for path in cs:
        actions.extend(parse_file(path))
    actions.sort(key=lambda x: (x["controller"], x["action"]))
    output.mkdir(parents=True, exist_ok=True)
    (output / "controller-inventory.json").write_text(json.dumps(actions, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = ["# ServiceApp API Reference", "", "Generated automatically from backend C# source. Static analysis only; validate routes and behavior against the running service.", "", f"**Actions discovered:** {len(actions)}", ""]
    if not actions:
        raise SystemExit("No API actions detected; refusing to publish an empty API reference.")
    for item in actions:
        lines += [f"## {item['controller']} · {item['action']}", "", f"**HTTP:** {item['http_method']}  \n**Route:** {item['route']}  \n**Source:** {item['source_file']}", "", item["summary"], "", "### Signature", "", item["signature"], "", "### Parameters", "| Name | Declaration | Description |", "|---|---|---|"]
        for p in item["parameters"]:
            lines.append(f"| {p['name']} | {p['declaration']} | {p['description']} |")
        if not item["parameters"]:
            lines.append("| *(none detected)* | | |")
        lines += ["", "---", ""]
    (output / "api-reference.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated documentation for {len(actions)} action(s) from {len(cs)} C# files.")

if __name__ == "__main__":
    main()
