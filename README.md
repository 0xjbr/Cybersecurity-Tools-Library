# Cybersecurity Tools Library

[![Data](https://github.com/0xjbr/Cybersecurity-Tools-Library/actions/workflows/check.yml/badge.svg)](https://github.com/0xjbr/Cybersecurity-Tools-Library/actions/workflows/check.yml)
[![Links](https://github.com/0xjbr/Cybersecurity-Tools-Library/actions/workflows/links.yml/badge.svg)](https://github.com/0xjbr/Cybersecurity-Tools-Library/actions/workflows/links.yml)

84 hand-picked cybersecurity tools, labs and courses, with a short note on what each one is for.

## [Open the library](https://0xjbr.github.io/Cybersecurity-Tools-Library/)

[![The library's search page](docs/screenshot.png)](https://0xjbr.github.io/Cybersecurity-Tools-Library/)

- **Search and filter** by topic, level and cost.
- **Follow a path:** start from zero, web bug hunter, SOC analyst or OSINT investigator.
- **Save** what you want to come back to. It stays in your browser: no account, no tracking.
- **Links are checked every week.**

Use security tools only on systems you own or have written permission to test.

## The list

### Hands-on practice

| Resource | What it is for | Level | Cost |
|---|---|---|---|
| [TryHackMe](https://tryhackme.com) | Guided rooms that run in the browser. The easiest place to start. | Beginner | Free tier |
| [Hack The Box](https://www.hackthebox.com) | Realistic machines and challenges to break into. | Intermediate | Free tier |
| [PortSwigger Web Security Academy](https://portswigger.net/web-security) | Web hacking lessons with a live lab for every bug class. | Beginner | Free |
| [OverTheWire](https://overthewire.org/wargames/) | Learn Linux and security basics over SSH. Start with Bandit. | Beginner | Free |
| [pwn.college](https://pwn.college) | University course on binary exploitation with in-browser challenges. | Intermediate | Free |
| [CryptoHack](https://cryptohack.org) | Learn cryptography by breaking it. | Intermediate | Free |
| [Root-Me](https://www.root-me.org/?lang=en) | Hundreds of challenges across every security topic. | Intermediate | Free tier |
| [CyberDefenders](https://cyberdefenders.org) | Blue-team labs built on real evidence files. | Intermediate | Free tier |
| [LetsDefend](https://letsdefend.io) | Practice working alerts as a SOC analyst. | Beginner | Free tier |
| [OWASP Juice Shop](https://owasp.org/projects/juice-shop) | A deliberately broken shop you can run and attack safely. | Beginner | Free |
| [CTFtime](https://ctftime.org) | Calendar of CTF competitions, with write-ups. | Intermediate | Free |

### OSINT & recon

| Resource | What it is for | Level | Cost |
|---|---|---|---|
| [OSINT Framework](https://osintframework.com) | A clickable map of OSINT sources by topic. | Beginner | Free |
| [Shodan](https://www.shodan.io) | Search engine for internet-connected devices. | Intermediate | Free tier |
| [Censys](https://search.censys.io) | Search hosts and certificates across the internet. | Intermediate | Free tier |
| [crt.sh](https://crt.sh) | Find a domain's certificates, and often its subdomains. | Beginner | Free |
| [Have I Been Pwned](https://haveibeenpwned.com) | Check whether your email appears in known breaches. | Beginner | Free |
| [Wayback Machine](https://web.archive.org) | See how a page looked in the past. | Beginner | Free |
| [DNSDumpster](https://dnsdumpster.com) | Map a domain's DNS records and hosts. | Beginner | Free |
| [urlscan.io](https://urlscan.io) | Open a suspicious link safely and see what it loads. | Beginner | Free tier |
| [Bellingcat Toolkit](https://bellingcat.gitbook.io/toolkit) | Investigation tools picked by working researchers. | Intermediate | Free |
| [Amass](https://github.com/owasp-amass/amass) | Discover an organization's external attack surface. | Intermediate | Free |
| [Sherlock](https://github.com/sherlock-project/sherlock) | Look for a username across many sites. | Beginner | Free |

### Web security

| Resource | What it is for | Level | Cost |
|---|---|---|---|
| [Burp Suite](https://portswigger.net/burp/communitydownload) | Intercept and change web traffic. The standard web testing tool. | Beginner | Free tier |
| [ZAP](https://www.zaproxy.org) | Open-source web proxy and scanner. | Beginner | Free |
| [OWASP Top 10](https://owasp.org/projects/top-ten) | The most critical web application risks, explained. | Beginner | Free |
| [OWASP Cheat Sheets](https://cheatsheetseries.owasp.org) | Short, practical guides to building things securely. | Intermediate | Free |
| [OWASP Testing Guide](https://owasp.org/projects/web-security-testing-guide) | A full checklist for testing web applications. | Intermediate | Free |
| [ffuf](https://github.com/ffuf/ffuf) | Fast fuzzer for hidden paths and parameters. | Intermediate | Free |
| [sqlmap](https://sqlmap.org) | Detect and test SQL injection. | Intermediate | Free |
| [Nuclei](https://github.com/projectdiscovery/nuclei) | Scan for known issues using community templates. | Intermediate | Free |
| [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) | Payloads and bypasses for each bug class. | Intermediate | Free |
| [SecLists](https://github.com/danielmiessler/SecLists) | Wordlists for usernames, paths, payloads and more. | Beginner | Free |
| [CSP Evaluator](https://csp-evaluator.withgoogle.com) | Check a Content Security Policy for weak spots. | Intermediate | Free |

### Network

| Resource | What it is for | Level | Cost |
|---|---|---|---|
| [Nmap](https://nmap.org) | Find hosts, open ports and services. | Beginner | Free |
| [Wireshark](https://www.wireshark.org) | Capture and read network traffic. | Beginner | Free |
| [tcpdump](https://www.tcpdump.org) | Packet capture from the command line. | Intermediate | Free |
| [Zeek](https://zeek.org) | Turn network traffic into detailed security logs. | Advanced | Free |
| [Suricata](https://suricata.io) | Network intrusion detection and prevention. | Advanced | Free |
| [Practice packet captures](https://www.malware-traffic-analysis.net) | Real malware traffic with exercises. Files are live malware, so use a lab. | Intermediate | Free |

### Reverse engineering & malware

| Resource | What it is for | Level | Cost |
|---|---|---|---|
| [Ghidra](https://github.com/NationalSecurityAgency/ghidra) | Disassembler and decompiler from the NSA. | Intermediate | Free |
| [x64dbg](https://x64dbg.com) | Windows debugger for 32 and 64-bit programs. | Intermediate | Free |
| [radare2](https://www.radare.org) | Command-line reverse engineering framework. | Advanced | Free |
| [ANY.RUN](https://any.run) | Interactive online malware sandbox. | Beginner | Free tier |
| [VirusTotal](https://www.virustotal.com) | Scan a file or link with many engines. Uploads are shared, so nothing private. | Beginner | Free tier |
| [Compiler Explorer](https://godbolt.org) | See the assembly your code turns into. | Intermediate | Free |
| [YARA](https://virustotal.github.io/yara/) | Write rules that identify malware families. | Intermediate | Free |

### Forensics & incident response

| Resource | What it is for | Level | Cost |
|---|---|---|---|
| [Autopsy](https://www.autopsy.com) | Graphical disk forensics. | Beginner | Free |
| [Volatility 3](https://github.com/volatilityfoundation/volatility3) | Extract evidence from memory images. | Advanced | Free |
| [CyberChef](https://gchq.github.io/CyberChef/) | Decode, decrypt and convert data in the browser. | Beginner | Free |
| [Eric Zimmerman's Tools](https://ericzimmerman.github.io) | Windows forensics tools used across the industry. | Intermediate | Free |
| [Velociraptor](https://docs.velociraptor.app) | Hunt and collect evidence across many machines. | Advanced | Free |
| [The DFIR Report](https://thedfirreport.com) | Real intrusions, step by step. | Intermediate | Free tier |

### Detection & threat intel

| Resource | What it is for | Level | Cost |
|---|---|---|---|
| [MITRE ATT&CK](https://attack.mitre.org) | The shared map of attacker techniques. | Intermediate | Free |
| [CISA KEV Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | Vulnerabilities known to be exploited. Patch these first. | Beginner | Free |
| [NVD](https://nvd.nist.gov) | Details and scores for published CVEs. | Beginner | Free |
| [Sigma](https://github.com/SigmaHQ/sigma) | Detection rules that work across SIEM products. | Intermediate | Free |
| [Wazuh](https://wazuh.com) | Open-source SIEM and endpoint monitoring. Good for a home lab. | Intermediate | Free |
| [MISP](https://www.misp-project.org) | Share and store threat intelligence. | Advanced | Free |
| [abuse.ch](https://abuse.ch) | Community feeds of malware, botnets and bad URLs. | Intermediate | Free |
| [Exploit Database](https://www.exploit-db.com) | Archive of public exploits, useful for verifying exposure. | Intermediate | Free |

### Passwords & crypto

| Resource | What it is for | Level | Cost |
|---|---|---|---|
| [Hashcat](https://hashcat.net/hashcat/) | Fast password recovery on the GPU. | Intermediate | Free |
| [John the Ripper](https://www.openwall.com/john/) | Password auditing for many hash types. | Intermediate | Free |
| [Bitwarden](https://bitwarden.com) | Open-source password manager. Use one before anything else here. | Beginner | Free tier |
| [SSL Labs Server Test](https://www.ssllabs.com/ssltest/) | Grade a site's TLS setup. | Beginner | Free |

### Cloud & containers

| Resource | What it is for | Level | Cost |
|---|---|---|---|
| [flAWS](http://flaws.cloud) | Learn common AWS mistakes by exploiting them. | Beginner | Free |
| [CloudGoat](https://github.com/RhinoSecurityLabs/cloudgoat) | Vulnerable AWS setups to deploy in your own account. | Advanced | Free |
| [Prowler](https://github.com/prowler-cloud/prowler) | Audit cloud accounts against security benchmarks. | Intermediate | Free |
| [Trivy](https://github.com/aquasecurity/trivy) | Scan containers, code and dependencies. | Beginner | Free |
| [Kubernetes Goat](https://github.com/madhuakula/kubernetes-goat) | A vulnerable cluster for practice. | Advanced | Free |

### Courses & career

| Resource | What it is for | Level | Cost |
|---|---|---|---|
| [Professor Messer](https://www.professormesser.com) | Complete free video courses for CompTIA Security+ and Network+. | Beginner | Free |
| [Cisco Networking Academy](https://www.netacad.com) | Free networking and security courses with certificates. | Beginner | Free |
| [roadmap.sh: Cyber Security](https://roadmap.sh/cyber-security) | A visual path of what to learn next. | Beginner | Free |
| [Security Certification Roadmap](https://pauljerimy.com/security-certification-roadmap/) | Hundreds of certifications by field and level. | Beginner | Free |
| [OpenSecurityTraining2](https://p.ost2.fyi) | Deep courses on architecture, reversing and firmware. | Advanced | Free |
| [HackerOne Hacker101](https://www.hacker101.com) | Free web security course and CTF from HackerOne. | Beginner | Free |

### Bug bounty

| Resource | What it is for | Level | Cost |
|---|---|---|---|
| [HackerOne](https://www.hackerone.com) | Bug bounty and disclosure programs. | Intermediate | Free |
| [Bugcrowd](https://www.bugcrowd.com) | Bug bounty programs, with a free university. | Intermediate | Free |
| [Intigriti](https://www.intigriti.com) | European bug bounty platform with monthly challenges. | Intermediate | Free |
| [HackerOne Hacktivity](https://hackerone.com/hacktivity/overview) | Read real disclosed reports to see what gets accepted. | Intermediate | Free |

### News & community

| Resource | What it is for | Level | Cost |
|---|---|---|---|
| [Krebs on Security](https://krebsonsecurity.com) | Investigative reporting on cybercrime. | Beginner | Free |
| [BleepingComputer](https://www.bleepingcomputer.com) | Daily security news. | Beginner | Free |
| [Risky Business](https://risky.biz) | Weekly podcast on the news that matters. | Intermediate | Free |
| [Darknet Diaries](https://darknetdiaries.com) | True stories from the dark side of the internet. | Beginner | Free |
| [r/netsec](https://www.reddit.com/r/netsec/) | Technical security research, moderated. | Advanced | Free |

## Suggest a resource

[Open an issue](https://github.com/0xjbr/Cybersecurity-Tools-Library/issues/new/choose), or send a pull request: add an entry to `resources.json`, run `python build.py`, and commit the result. A resource belongs here if it is useful, maintained and legal to use. No affiliate links.

---

Programmed by Saud Aljabri · © 2026
