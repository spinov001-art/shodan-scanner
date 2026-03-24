"""Shodan Scanner — search Internet-connected devices."""

import requests
import argparse
import json
import os
import sys

API_KEY = os.environ.get("SHODAN_API_KEY", "")
BASE = "https://api.shodan.io"

def lookup_host(ip):
    r = requests.get(f"{BASE}/shodan/host/{ip}?key={API_KEY}", timeout=30)
    if r.status_code == 200:
        d = r.json()
        print(f"IP: {d['ip_str']} | Org: {d.get('org','?')} | Country: {d.get('country_name','?')}")
        print(f"Ports: {d.get('ports',[])}")
        for s in d.get("data",[]):
            prod = s.get("product","Unknown")
            ver = s.get("version","")
            vulns = list(s.get("vulns",{}).keys())[:3]
            v_str = f" ⚠ CVEs: {','.join(vulns)}" if vulns else ""
            print(f"  {s['port']}: {prod} {ver}{v_str}")
        return d

def search(query, limit=5):
    r = requests.get(f"{BASE}/shodan/host/search?key={API_KEY}&query={query}", timeout=30)
    if r.status_code == 200:
        d = r.json()
        print(f"Total: {d['total']}")
        for m in d["matches"][:limit]:
            print(f"  {m['ip_str']}:{m['port']} | {m.get('org','?')} | {m.get('location',{}).get('country_name','?')}")

def resolve_dns(domains):
    r = requests.get(f"{BASE}/dns/resolve?hostnames={domains}&key={API_KEY}", timeout=30)
    if r.status_code == 200:
        for domain, ip in r.json().items():
            print(f"{domain} → {ip}")

def main():
    parser = argparse.ArgumentParser(description="Shodan Scanner")
    parser.add_argument("--ip", help="IP to look up")
    parser.add_argument("--search", help="Shodan search query")
    parser.add_argument("--dns", help="Comma-separated domains to resolve")
    args = parser.parse_args()
    if not API_KEY:
        print("Set SHODAN_API_KEY env variable", file=sys.stderr); sys.exit(1)
    if args.ip: lookup_host(args.ip)
    elif args.search: search(args.search)
    elif args.dns: resolve_dns(args.dns)
    else: parser.error("Provide --ip, --search, or --dns")

if __name__ == "__main__":
    main()
