"""Offline IPv4 segmentation and ordered ACL reachability model."""
import argparse,json
from ipaddress import ip_address, ip_network
from pathlib import Path

def permits(rules,src,dst,protocol,port):
    src,dst=ip_address(src),ip_address(dst)
    for r in rules:
        if src not in ip_network(r["source"]) or dst not in ip_network(r["destination"]): continue
        if r["protocol"] not in ("any",protocol): continue
        if r.get("port") is not None and r["port"]!=port: continue
        return r["action"]=="permit"
    return False

def validate(plan):
    networks=[ip_network(n) for n in plan["segments"].values()]
    findings=[f"Overlapping networks {a} and {b}" for i,a in enumerate(networks) for b in networks[i+1:] if a.overlaps(b)]
    for f in plan["flows"]:
        actual=permits(plan["acl"],f["source"],f["destination"],f["protocol"],f.get("port"))
        if actual is not f["expected"]: findings.append(f"Unexpected result for {f['name']}")
    return findings

def main():
    p=argparse.ArgumentParser();p.add_argument("plan",type=Path);a=p.parse_args()
    plan=json.loads(a.plan.read_text());findings=validate(plan)
    for f in plan["flows"]:
        print(f"{f['name']}: {'PERMIT' if permits(plan['acl'],f['source'],f['destination'],f['protocol'],f.get('port')) else 'DENY'}")
    for issue in findings: print(issue)
    raise SystemExit(bool(findings))
if __name__=="__main__":main()
