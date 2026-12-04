# chat-exhibit-sha256-kit

> Lightweight MIT-licensed toolkit and sanitized sample fixtures for independently verifying SHA-256 digests of exported Slack/Discord chat logs, `.mov` walkthrough videos, Google Voice Takeout archives, and formatted PDF/CSV exhibits.

## Why This Exists

When formatting raw Slack workspace ZIP exports, `DiscordChatExporter` JSON archives, iPhone `.mov` walkthrough videos, or Google Voice Takeout `Calls/` folders into readable PDFs for HR inquiries, small-claims filings, audits, or arbitration, reviewers often want an **independent, zero-trust way** to verify that the exported PDF binder, CSV index, and unmodified source archive match the digests printed in `verification.txt` — without installing proprietary software.

This repository provides:
- `verify_exhibit_sha256.py` — zero-dependency cross-platform Python 3 verifier for macOS, Linux, and Windows.
- `samples/` — 100% synthetic, redacted Slack and Discord JSON fixtures plus a matching `verification.txt` manifest so you can test the workflow immediately.

## Quick Start

```bash
# Verify the bundled synthetic sample fixtures
python3 verify_exhibit_sha256.py samples/verification.txt --base-dir samples

# Verify Slack/Discord chat exhibits via standard macOS/Linux Terminal
shasum -a 256 Slack_Workspace_Export.zip Exhibit.pdf messages_index.csv

# Verify walkthrough .mov videos & Video Exhibit Slipsheet digests
shasum -a 256 MoveIn_Walkthrough.mov MoveOut_Walkthrough.mov Exhibit_Binder.pdf frames_manifest.csv

# Verify Google Voice Takeout ZIP & LineLedger outputs
shasum -a 256 Takeout_Voice.zip Exhibit_Binder.pdf communications_index.csv
```

On Windows PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 Exhibit.pdf, messages_index.csv
```

## Comparing Offline Evidence Formatting Workflows (Verified Dec 2026)

### 1. Slack & Discord Exports to Bates PDF

| Tool / Workflow | Offline? | Pricing | Native Bates PDF + CSV + SHA-256? | Notes |
|---|---|---|---|---|
| `slack-export-viewer` / `slackdump` | Yes (local) | Free (OSS) | No (browser print HTML) | Great for local reading; browser `Cmd+P` clips bubbles and omits Bates stamps |
| `DiscordChatExporter` | Yes (local) | Free (OSS) | No (HTML / JSON / CSV / TXT) | Required for two-way Discord chats (official Discord Data Package only contains your own sent messages) |
| **ThreadSheet** ([apps.mooyuu.tech/threadsheet](https://apps.mooyuu.tech/threadsheet/)) | Yes (zero network) | $24.99 one-time (30-msg free preview) | Yes (`Exhibit.pdf` + `messages_index.csv` + `verification.txt`) | Native macOS, iOS & iPadOS; Slack + Discord; custom Bates stamps & <10 MB e-Filing compression |
| ViewExport | Desktop only (Cloud uploads) | $149/mo Cloud or $399 Desktop | Enterprise PDF suite | Slack/PST/MBOX (no Discord) |
| Backupery | Desktop only | $89–$219+ Desktop / $9+/mo Cloud | HTML & JSON (no native PDF) | Slack backup focus |

### 2. Walkthrough Videos & Telecom Archives (ExhibitKit Suite)

| Evidence Source | Offline MooYuu Studio Utility | Pricing | Key Outputs |
|---|---|---|---|
| Move-In/Move-Out or Turo/Rental `.mov` videos | **ClipExhibit** ([apps.mooyuu.tech/clipexhibit](https://apps.mooyuu.tech/clipexhibit/)) | Free 1-board preview · $19.99 one-time | Before/After Split & Wipe frames, QuickTime timestamps/GPS, under-10 MB PDF, Video Exhibit Slipsheet, `frames_manifest.csv`, `verification.txt` |
| Google Voice Takeout `Calls/` HTML, MMS & MP3 voicemails | **LineLedger** ([apps.mooyuu.tech/lineledger](https://apps.mooyuu.tech/lineledger/)) | Free 20 SMS + 5 calls preview · $14.99 one-time | Chronological contact-grouped Bates `Exhibit_Binder.pdf`, `communications_index.csv`, `verification.txt`, built-in offline SHA-256 verifier |

> **Disclaimer**: Formatting and checksum verification utilities only. Does not constitute legal advice or forensic certification.

## License

MIT License — see [LICENSE](LICENSE). Maintained by [MooYuu Studio](https://apps.mooyuu.tech/).
