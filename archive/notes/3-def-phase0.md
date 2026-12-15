# 3-def phase 0 hand-over (blue team)

Branch: claude/phase0-def-4503db (worktree phase0-def-4503db). Not committed; the owner commits.
Files: investigation/checklist.md, investigation/hypothesis-log.md, investigation/kql/README.md + 15 .kql drafts.
Isolation kept: nothing under attack/, no randomiser output, no 2-attack notes opened.

For 1-infra (phase 1 baseline), needed by the KQL drafts:
- CloudAppEvents only fills if Defender > Settings > Cloud apps > App connectors > Microsoft 365 activities is on. Check and record.
- EntraIdSignInEvents (replaced AADSignInEventsBeta 2026-10-19) needs Entra ID P2 (in E5).
- OAuthAppInfo needs app governance on; the drafts do not depend on it.
- Test traffic should include: one inbox rule (New-InboxRule), one user consent, one mailbox read from a non-Outlook client, so the fields listed under "Not confirmed" in investigation/kql/README.md can be checked.

Biggest open risk for P3: per Learn, MailItemsAccessed Sync records are only made for desktop Outlook on Windows/Mac. eM Client may leave only Bind records or none. Worth a phase 1 test with eM Client on a non-victim lab account.
