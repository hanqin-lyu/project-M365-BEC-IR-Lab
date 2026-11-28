# Project: M365 Account Compromise & BEC Investigation Lab

A solo portfolio project. One Microsoft 365 E5 trial tenant. The owner simulates an
account compromise and BEC (phishing, unusual sign-in, OAuth consent grant for
persistence, inbox rules to forward and hide mail, payment fraud and internal phishing from a
finance user's mailbox), reviews what Defender's automated
investigation (AIR) found and proposed, investigates only the gaps it leaves, contains and hardens, and writes a post-incident report. The focus is
investigation and reporting, not building.
The owner reads every change as a diff in VS Code and commits it himself.

Status: planning. Nothing is built yet.

## Hard rules (do not break, even if asked in passing)

1. **Never commit, push, stage, reset, clean or rebase.** Edit files only. (Enforced by `.claude/settings.json` deny rules.)
2. **No tenant changes.** Do not sign in to the tenant, and do not run any command (`az`, Microsoft Graph, Exchange Online PowerShell) that creates, updates or deletes anything. Simulation and remediation commands go into scripts or notes; the owner runs them.
3. **No secrets.** Do not read or write `.env`, keys, tokens or `*.parameters.local.json`. Never put a tenant ID, real domain, real mailbox address, password or real IP in a file.
4. **Never invent results.** Alerts, timestamps, query output and screenshots come from real runs. Until a run produces them, leave them out rather than guessing; do not write `[placeholder]` markers. No synthetic logs. Plan choices (settings, tools, expected IDs) can be written as decisions and changed later.
5. **Lab tenant only.** Nothing in this project touches a real organisation, a real account or a real recipient.

## Keep it simple

- Scope is the five-step incident in the README. No endpoint work (that is project-Endpoint-IR-Lab), no SOAR.
- Step 3 (OAuth consent) is persistence made from the compromised session, not a second initial access. Do not add a consent-phishing email.
- The victim is a standard finance account, not an admin. Admin compromise is covered only by the privilege check (P5) and the report's comparison section; a full admin run is wave 2. The "supplier" in step 5 is a lab mailbox.
- Never loosen a default security setting to make a step work (see Settings before and after). If a default blocks a step, record it as a result. Step 2 passes MFA through a user who is talked into approving it, not through a setting.
- The attachment in step 1 is the EICAR test file only, never a real malware sample, and the investigation of it stays on the email side.
- No options or files "for later". If a value is not set by the owner, pick a sensible one and say so; the plan can change once the lab runs.

## Writing

- Repo files are in English, short and plain. The owner writes to you in Chinese; reply in Chinese.
- In KQL, comment which tables and fields the query uses.
- Defang IPs, URLs and email addresses in reports and notes (`203[.]0[.]113[.]10`, `hxxp://`, `user[@]example[.]com`).
- Record notable design changes in the README's Design notes.
