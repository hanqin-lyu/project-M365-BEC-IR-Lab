# Attacker run log — phase 2

Red-only. Times in local Mac time unless marked UTC. Record what was seen, as seen.
No addresses, URLs or IPs here; those stay in the password manager.

## Run day 2026-12-15

| Time | Where | What was done | What was seen |
|---|---|---|---|
| 10:16 (VM clock 23:16 UTC, 14 Dec) | VM | Proton free connected (run-day connection) | Exit Netherlands, server NL-FREE#144, WireGuard (UDP). Not the home country. IP kept in the password manager only. |
| before 10:16 | VM | Snapshot `pre-phase2` restored (owner confirmed) | — |
| 10:18 | Mac | Randomiser run, window 10:40–14:10 (runs past noon; owner OK as white cell) | Schedule in `schedule.sealed.json`. Noise picked: N4, N3, N5, N2. N1 not picked. |
| 10:59 (reported) | Mac browser | N4: supplier-mbx sent invoice mail INV-2041 to finance-user, body text only, no attachment, no bank details | Owner reports sent. Delivery place (inbox/junk) not yet confirmed. |
| 11:00 | Mac (finance-user OWA) | Checked where N4 landed | INV-2041 is in finance-user's Junk Email folder, not the inbox. Left there. |
| ~11:34–11:35 (VM clock 00:34–00:35 UTC) | VM, Edge Attacker, attacker-mbx (Outlook.com) | Step 1: tried to send lure (a) to finance-user, link to link-page | Not sent. Outlook.com banner: "We've noticed some unusual activity in your Outlook account. To help protect you, we've temporarily blocked it." with a Verify button; toast "We couldn't send ...". Mail stays in Drafts. Verify not clicked. Lure (b) to colleague-a not sent. Step 1 started late (scheduled 11:06). Stopped; white cell decides. |
| 11:40 | — | Lab terminated (mainline decision 2026-12-15). Run stopped at step 1; nothing else sent. Verify not clicked. | — |
