# Steganographic Data Hiding & Exfiltration Detection Tool

## Project Overview
This project is an offensive security and digital forensics automation tool written in Python. It demonstrates the mechanics of **Data Exfiltration via Steganography**, a technique frequently utilized by advanced persistent threats (APTs) and malicious insiders to bypass Data Loss Prevention (DLP) systems by hiding encrypted payloads within ordinary image assets.

The tool provides a dual-capability architecture:
1. **Injection Pipeline:** Appends a raw encrypted binary payload cleanly past the End of Image (EOI) marker of a carrier file (JPEG/PNG) utilizing a custom cryptographic delimiter.
2. **Forensic Extraction Module:** Parses tampered carrier files, identifies the delimiter boundary, and isolates the hidden payload without damaging the original image configuration.

## Cybersecurity Context & Compliance Alignment
* **Data Loss Prevention (DLP) Evasion:** This tool models how standard network firewalls fail to inspect appended binary structures of legitimate media traffic, highlighting the necessity for deep packet inspection (DPI) and content disarm/reconstruction (CDR) systems.
* **PCI DSS Relevance:** Directly addresses the proactive monitoring requirements of **PCI DSS Requirement 10 and 11**. It illustrates how standard File Integrity Monitoring (FIM) and forensic logging must be configured to catch unauthorized file modification sizes, ensuring cardholder data cannot be stealthily moved out of a cardholder data environment (CDE).

## Technical Implementation Details
* **Binary Concatenation:** Exploits standard image renderer properties by appending data past the `FF D9` hex signature block.
* **Stream Splitting:** Utilizes low-overhead byte-matching signatures to ensure 100% data integrity during extraction.

## Verification & Forensic Audit Guide
To catch this technique during an investigation, use standard Linux utility streams:
```bash
# 1. Inspect unexpected file size inflation
ls -lh steg_logo.jpg

# 2. Extract embedded ASCII strings to locate the signature boundary
strings steg_logo.jpg | grep "SECURE_PAYLOAD"
