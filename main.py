#!/usr/bin/env python3
"""Basic TEI P5 structural preflight using only the Python standard library."""
import argparse,json,sys
from pathlib import Path
import xml.etree.ElementTree as ET

NS="http://www.tei-c.org/ns/1.0"
def tag(name): return f"{{{NS}}}{name}"

def inspect_xml(text):
    try: root=ET.fromstring(text)
    except ET.ParseError as exc:
        return {"valid":False,"issues":[f"XML parse error: {exc}"],"paragraphs":0,"divisions":0,"words":0}
    issues=[]
    if root.tag!=tag("TEI"): issues.append("root element must be TEI in the TEI P5 namespace")
    header=root.find(tag("teiHeader")); body=root.find(tag("text"))
    if header is None: issues.append("missing teiHeader")
    if body is None: issues.append("missing text")
    if header is not None:
        file_desc=header.find(tag("fileDesc"))
        if file_desc is None: issues.append("missing teiHeader/fileDesc")
        else:
            title_stmt=file_desc.find(tag("titleStmt"))
            if title_stmt is None or title_stmt.find(tag("title")) is None: issues.append("missing fileDesc/titleStmt/title")
            if file_desc.find(tag("publicationStmt")) is None: issues.append("missing fileDesc/publicationStmt")
            if file_desc.find(tag("sourceDesc")) is None: issues.append("missing fileDesc/sourceDesc")
    paragraphs=root.findall(".//"+tag("p"))
    divisions=root.findall(".//"+tag("div"))
    words=sum(len((node.text or "").split()) for node in root.iter())
    return {"valid":not issues,"issues":issues,"paragraphs":len(paragraphs),"divisions":len(divisions),"words":words}

def self_test():
    good=f'<TEI xmlns="{NS}"><teiHeader><fileDesc><titleStmt><title>T</title></titleStmt><publicationStmt><p>P</p></publicationStmt><sourceDesc><p>S</p></sourceDesc></fileDesc></teiHeader><text><body><p>Hello TEI</p></body></text></TEI>'
    assert inspect_xml(good)["valid"]
    assert not inspect_xml("<TEI/>")["valid"]
    print("TEICheck self-test: OK")

def main():
    ap=argparse.ArgumentParser(description="Check core TEI P5 structure.")
    ap.add_argument("file",nargs="?",type=Path); ap.add_argument("--json",action="store_true"); ap.add_argument("--self-test",action="store_true")
    a=ap.parse_args()
    if a.self_test: self_test(); return 0
    if not a.file: ap.error("XML file is required")
    try: text=a.file.read_text(encoding="utf-8")
    except (OSError,UnicodeError) as exc: print(exc,file=sys.stderr); return 2
    report=inspect_xml(text)
    print(json.dumps(report,indent=2) if a.json else f"{report['paragraphs']} paragraphs, {report['divisions']} divisions, {report['words']} words: {'valid' if report['valid'] else 'issues found'}")
    for issue in report["issues"]: print(f"- {issue}",file=sys.stderr)
    return 0 if report["valid"] else 1
if __name__=="__main__": raise SystemExit(main())
