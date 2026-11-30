#!/usr/bin/env python3
"""Static C# controller inventory and Markdown API documentation generator."""
from __future__ import annotations
import argparse, json, re
from pathlib import Path

ATTR = re.compile(r"\[(?P<attr>HttpGet|HttpPost|HttpPut|HttpDelete|HttpPatch|Route)(?:\((?P<args>[^)]*)\))?\]", re.I)
METHOD = re.compile(r"(?P<signature>(?:public|protected|internal)\s+(?:async\s+)?[\w<>,.?\[\]\s]+?\s+(?P<name>\w+)\s*\((?P<params>[^)]*)\))\s*(?:\{|;)", re.M)
SUMMARY = re.compile(r"///\s*<summary>(.*?)///\s*</summary>", re.S)
PARAMDOC = re.compile(r"///\s*<param\s+name=\"([^\"]+)\">(.*?)</param>", re.S)
VERBS={"httpget":"GET","httppost":"POST","httpput":"PUT","httpdelete":"DELETE","httppatch":"PATCH"}
def clean_xml(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()
def parse_file(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    controller = path.stem
    cm = re.search(r"class\s+(\w+Controller)\b", text)
    if cm: controller = cm.group(1)
    found=[]
    for m in METHOD.finditer(text):
        prefix=text[max(0,m.start()-900):m.start()]\n        # Avoid attributing a preceding action to this method when its body is nearby.\n        last_body_end=prefix.rfind("}")\n        if last_body_end >= 0: prefix=prefix[last_body_end+1:]
        attrs=list(ATTR.finditer(prefix))
        http=[a for a in attrs if a.group("attr").lower() in VERBS]
        routes=[a for a in attrs if a.group("attr").lower()=="route"]
        if not http and not routes: continue
        verb=VERBS[http[-1].group("attr").lower()] if http else "UNSPECIFIED"
        routeargs=[]
        for a in (routes[-1:] + http[-1:]):
            if a.group("args"): routeargs.append(a.group("args").strip().strip('"'))
        route=" / ".join(dict.fromkeys(routeargs)) or "(attribute route not specified)"
        docprefix=text[max(0,m.start()-1500):m.start()]
        sm=list(SUMMARY.finditer(docprefix)); summary=clean_xml(sm[-1].group(1)) if sm else "No XML summary found."
        pdocs={k:clean_xml(v) for k,v in PARAMDOC.findall(docprefix)}
        params=[]
        for raw in m.group("params").split(","):
            raw=raw.strip()
            if not raw: continue
            pname=raw.split()[-1].strip("@").split("=")[0]
            params.append({"declaration":raw,"name":pname,"description":pdocs.get(pname,"Description not present in XML comments.")})
        found.append({"controller":controller,"action":m.group("name"),"http_method":verb,"route":route,"summary":summary,"signature":m.group("signature").strip(),"parameters":params,"source_file":path.name})
    return found
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--source",required=True); ap.add_argument("--output",required=True); args=ap.parse_args()
    source=Path(args.source).resolve(); out=Path(args.output).resolve()
    if not source.exists(): raise SystemExit(f"Source repository not found: {source}")
    cs=list(source.rglob("*.cs")); actions=[]
    for p in cs:
        if any(part in {"bin","obj",".git"} for part in p.parts): continue
        actions.extend(parse_file(p))
    actions.sort(key=lambda x:(x["controller"],x["action"]))
    out.mkdir(parents=True,exist_ok=True)
    (out/"controller-inventory.json").write_text(json.dumps(actions,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=["# ServiceApp API Reference","","Generated automatically from backend C# source. Static analysis only; validate routes and behavior against the running service.","",f"**Actions discovered:** {len(actions)}",""]
    if not actions: lines += ["⚠️ No controller actions were detected. Verify the source path and controller conventions.",""]
    for x in actions:
        lines += [f"## {x['controller']} · {x['action']}","",f"**HTTP:** `{x['http_method']}`  \n**Route attribute(s):** `{x['route']}`  \n**Source file:** `{x['source_file']}`","",x['summary'],"","### Signature","```csharp",x['signature'],"```","","### Parameters","| Name | Declaration | Description |","|---|---|---|"]
        for p in x["parameters"]: lines.append(f"| `{p['name']}` | `{p['declaration']}` | {p['description']} |")
        if not x["parameters"]: lines.append("| *(none detected)* | | |")
        lines += ["","---",""]
    (out/"api-reference.md").write_text("\n".join(lines),encoding="utf-8")
    print(f"Generated documentation for {len(actions)} action(s) from {len(cs)} C# files.")
if __name__=="__main__": main()
