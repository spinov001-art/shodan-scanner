# Shodan Scanner 🌐

Python tool for querying Shodan — the search engine for Internet-connected devices. Look up hosts, search services, resolve DNS, and audit your infrastructure.

## Features

- **Host lookup** — get all services running on any IP
- **Search** — find devices by product, port, country
- **DNS resolution** — bulk resolve domains
- **Infrastructure audit** — check your own servers for exposed services
- **Vulnerability detection** — find hosts with known CVEs

## Quick Start

```bash
pip install requests
export SHODAN_API_KEY=your-key
python shodan_scanner.py --ip 8.8.8.8
python shodan_scanner.py --search "product:nginx country:US"
python shodan_scanner.py --dns google.com,github.com
```

## Get Your Free API Key

Sign up at [shodan.io](https://account.shodan.io/register) — key is on your account page.

## Example Output

```
IP: 8.8.8.8
Organization: Google LLC
Country: United States
Open ports: [53, 443]
  Port 53: Unknown
  Port 443: Unknown
```

## Important: Ethics

- **Only scan systems you own or have permission to test**
- Shodan data is publicly indexed — accessing exposed services without permission is illegal
- Use for **defensive security** only

## Related Projects

- [nvd-vulnerability-scanner](https://github.com/spinov001-art/nvd-vulnerability-scanner) — Scan deps against NVD
- [virustotal-scanner](https://github.com/spinov001-art/virustotal-scanner) — Scan against 70+ AV engines
- [ip-threat-intelligence](https://github.com/spinov001-art/ip-threat-intelligence) — AbuseIPDB threat detection
- [awesome-free-apis-2026](https://github.com/spinov001-art/awesome-free-apis-2026) — 100+ free APIs

## License

MIT

📖 [Full Tutorial](https://dev.to/0012303/shodan-has-a-free-api-search-every-device-connected-to-the-internet-p7d) | 🔗 [More Tools](https://spinov001-art.github.io/)
