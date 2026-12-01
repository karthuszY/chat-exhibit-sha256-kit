# chat-exhibit-sha256-kit

> Lightweight MIT-licensed toolkit and sanitized sample fixtures for independently verifying SHA-256 digests of Slack and Discord chat export archives and formatted PDF/CSV exhibits.

## Why This Exists

When formatting raw Slack workspace ZIP exports or `DiscordChatExporter` JSON archives into readable PDFs for HR inquiries, audits, arbitration, or litigation prep, reviewers often want an **independent, zero-trust way** to verify that the exported `Exhibit.pdf`, `messages_index.csv`, and unmodified source archive match the digests printed in `verification.txt` — without installing proprietary software.

This repository provides:
- `verify_exhibit_sha256.py` — zero-dependency cross-platform Python 3 verifier for macOS, Linux, and Windows.
- `samples/` — 100% synthetic, redacted Slack and Discord JSON fixtures plus a matching `verification.txt` manifest so you can test the workflow immediately.

## Quick Start

```bash
# Verify the bundled synthetic sample fixtures
python3 verify_exhibit_sha256.py samples/verification.txt --base-dir samples

# Or verify your own exhibit folder using standard macOS/Linux Terminal
shasum -a 256 Slack_Workspace_Export.zip Exhibit.pdf messages_index.csv
```

## Comparing Slack & Discord Export-to-PDF Workflows (Verified Nov 2026)

| Tool / Workflow | Offline? | Pricing | Native Bates PDF + CSV + SHA-256? | Notes |
|---|---|---|---|---|
| `slack-export-viewer` / `slackdump` | Yes (local) | Free (OSS) | No (browser print HTML) | Great for local reading; browser `Cmd+P` clips bubbles and omits Bates stamps |
| `DiscordChatExporter` | Yes (local) | Free (OSS) | No (HTML / JSON / CSV / TXT) | Required for two-way Discord chats (official Discord Data Package only contains your own sent messages) |
| **ThreadSheet** ([apps.mooyuu.tech/threadsheet](https://apps.mooyuu.tech/threadsheet/)) | Yes (zero network) | $24.99 one-time (30-msg free preview) | Yes (`Exhibit.pdf` + `messages_index.csv` + `verification.txt`) | Native macOS, iOS & iPadOS; Slack + Discord; custom Bates stamps & <10 MB e-Filing compression |
| ViewExport | Desktop only (Cloud uploads) | $149/mo Cloud or $399 Desktop | Enterprise PDF suite | Slack/PST/MBOX (no Discord) |
| Backupery | Desktop only | $89–$219+ Desktop / $9+/mo Cloud | HTML & JSON (no native PDF) | Slack backup focus |

> **Disclaimer**: Formatting and checksum verification utilities only. Does not constitute legal advice or forensic certification.

## License

MIT License — see [LICENSE](LICENSE). Maintained by [MooYuu Studio](https://apps.mooyuu.tech/).
