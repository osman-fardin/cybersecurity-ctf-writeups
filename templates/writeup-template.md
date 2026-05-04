# Challenge / Machine Name

Platform:
Category:
Difficulty:
Date Completed:
Status: Completed / In Progress

## Summary

Short explanation of what this challenge is about and what was learned.

## Scope

Target:
IP / URL:
Rules:
Environment:

> Do not include real-world targets, private IPs from unauthorized labs, credentials, VPN files, or active flags if the platform forbids it.

## Reconnaissance

### Commands Used

```bash
nmap -sC -sV -oN scans/nmap-initial.txt <target>
```

### Findings

- Open ports:
- Services:
- Interesting endpoints:
- Technologies:

## Enumeration

Explain what was checked and why.

```bash
gobuster dir -u http://<target> -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
```

## Vulnerability Analysis

- Vulnerability type:
- Affected service:
- Evidence:
- Impact:

## Exploitation

Explain the exploitation steps clearly.

Avoid publishing destructive payloads against real services.

```bash
example command here
```

## Privilege Escalation

- Initial user:
- Misconfiguration:
- Exploit path:
- Final access:

## Proof

Use safe proof.

```text
user.txt: [REDACTED]
root.txt: [REDACTED]
```

## Lessons Learned

- What I learned:
- Tools practiced:
- Concepts reinforced:
- Mistakes made:

## References

- https://example.com
