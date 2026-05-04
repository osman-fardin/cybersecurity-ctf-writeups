# Nmap Cheatsheet

## Basic Scan

```bash
nmap -sC -sV -oN scans/nmap-initial.txt <target>
```

## Full Port Scan

```bash
nmap -p- --min-rate 5000 -oN scans/nmap-full.txt <target>
```
