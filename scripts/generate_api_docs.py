#!/usr/bin/env python3
"""Static C# controller inventory and Markdown API documentation generator."""
from __future__ import annotations
import argparse, json, re
from pathlib import Path

ATTR = re.compile(r"\[(?P<attr>HttpGet|HttpPost|HttpPut|HttpDelete|HttpPatch|Route)(?:\((?P<args>[^)]*)\))?\]", re.I)
METHOD = re.compile(r"(?P<signature>(?:public|protected|internal)\s+(?:async\s+)?[\w<>,.?\[\]\s]+?\s+(?P<name>\w+)\s*\((?P<params>[^)]*)\))\s*(?:\{|;)", re.M)
VERBS = {"httpget":"GET","httppost":"POST","httpput":"PUT","httpdelete":"DELETE","httppatch":"PATCH"}

def clean_xml(value):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", value)).strip()

def preceding_block(source, position, max_chars=2500):
    lines = source[max(0, position-max_chars):position].splitlines()
    kept=[]
    for line in reversed(lines):
        s=line.strip()
        if s.startswith("///") or s.startswith("["):
            kept.append(line)
        elif not s and kept:
            break
        else:
            break
    return "\n".join(reversed(kept))

def parse_file(path: Path):
    source=path.read_text(encoding="utf-8", errors="replace")
    cm=re.search(r"class\s+(\w+Controller)\b",source)
    controller=cm.group(1) if cm else path.stem
    controller_route=""
    if cm:
        routes=list(re.finditer(r"\[Route\(([^)]*)\)\]",source[:cm.start()],re.I))
        if routes: controller_route=routes[-1].group(1).strip().strip('"')
    found=[]
    for m in METHOD.finditer(source):
        block=preceding_block(source,m.start())
        attrs=list(ATTR.finditer(block))
        http=[a for a in attrs if a.group("attr").lower() in VERBS]
        routes=[a for a in attrs if a.group("attr").lower()=="route"]
        if not http and not routes: continue
        verb=VERBS[http[-1].group("attr").lower()] if http else "UNSPECIFIED"
        route_parts=[]
        if controller_route: route_parts.append(controller_route)
        for a in routes[-1:]+http[-1:]:
            if a.group("args"): route_parts.append(a.group("args").strip().strip('"'))
        route=" / ".join(dict.fromkeys(route_parts)) or "(attribute route not specified)"
        sm=re.search(r"<summary>(.*?)</summary>",block,re.S)
        summary=clean_xml(sm.group(1)) if sm else "No XML summary found."
        pdocs={k:clean_xml(v) for k,v in re.findall(r'<param\s+name="([^"]+)">(.*?)</param>',block,re.S)}
        params=[]
        for raw in m.group("params").split(","):
            raw=raw.strip()
            if not raw: continue
            name=raw.split("=")[0].strip().split()[-1].lstrip("@")
            params.append({"declaration":raw,"name":name,"description":pdocs.get(name,"Description not present in XML comments.")})
        found.append({"controller":controller,"action":m.group("name"),"http_method":verb,"route":route,"summary":summary,"signature":m.group("signature").strip(),"parameters":params,"source_file":path.name})
    return found

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--source",required=True)
    parser.add_argument("--output",required=True)
    args=parser.parse_args()
    source=Path(args.source).resolve(); output=Path(args.output).resolve()
    if not source.exists(): raise SystemExit(f"Source repository not found: {source}")
    cs=[p for p in source.rglob("*.cs") if not any(x in {"bin","obj",".git"} for x in p.parts)]
    actions=[]
    for p in cs: actions.extend(parse_file(p))
    actions.sort(key=lambda x:(x["controller"],x["action"]))
    output.mkdir(parents=True,exist_ok=True)
    (output/"controller-inventory.json").write_text(json.dumps(actions,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=["# ServiceApp API Reference","","Generated automatically from backend C# source. Static analysis only; validate routes and behavior against the running service.","",f"**Actions discovered:** {len(actions)}",""]
    if not actions: lines += ["⚠️ No controller actions were detected. Verify the source path and controller conventions.",""]
    for x in actions:
        lines += [f"## {x['controller']} · {x['action']}","","**HTTP:** "+x["http_method"]+"  \n**Route attribute(s):** "+x["route"]+"  \n**Source file:** "+x["source_file"],"",x["summary"],"","### Signature","",x["signature"],"","### Parameters","| Name | Declaration | Description |","|---|---|---|"]
        for p in x["parameters"]: lines.append("| "+p["name"]+" | "+p["declaration"]+" | "+p["description"]+" |")
        if not x["parameters"]: lines.append("| *(none detected)* | | |")
        lines += ["","---",""]
    (output/"api-reference.md").write_text("\n".join(lines),encoding="utf-8")
    print(f"Generated documentation for {len(actions)} action(s) from {len(cs)} C# files.")
if __name__=="__main__": main()
