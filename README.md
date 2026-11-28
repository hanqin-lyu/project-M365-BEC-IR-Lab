# M365 Account Compromise & BEC Investigation Lab

A Microsoft 365 E5 trial tenant in which I simulate one complete account compromise
and business email compromise (BEC): phishing, an unusual sign-in, a malicious OAuth
consent grant, an inbox forwarding rule and internal spread. I then investigate it in
the Defender portal starting from the alert, contain and harden, and write it up as a
client-facing post-incident report.

Status: planning. Nothing is built yet.

> The client is fictional and is the same one used in
> [project-Endpoint-IR-Lab](https://github.com/hanqin-lyu/project-Endpoint-IR-Lab).
> All telemetry, timestamps and screenshots come from my own trial tenant. No synthetic logs.

## Why

- The endpoint project covers endpoint investigation. This one covers account compromise
  and mailbox investigation. Together they are the two incident types SOC analyst and
  junior security analyst roles ask about most.
- It maps to two certifications: the investigation uses SC-200 skills, the containment
  and hardening use SC-300 skills.

## Problems it has to solve

Each part of the investigation and response must serve one of these. Each problem is
answered with evidence from the tenant, not from the simulation notes.

| # | Problem | What the project shows |
|---|---------|------------------------|
| P1 | A password reset does not end the compromise. The OAuth consent grant, the inbox rule and tokens already issued keep working. | Containment in order: revoke sessions, reset the password, remove the inbox rule, revoke the app's consent grant. A re-test then shows each attacker foothold is rejected. |
| P2 | A forwarding inbox rule is quiet, so mail leaves the organisation unseen. | The rule is found, tied to the session that created it, and the mail it forwarded is counted. |
| P3 | The client's first question is which mail was read and whether they must notify anyone. | Purview Audit `MailItemsAccessed` scopes what the attacker read. The report states what was accessed and the evidence for it, as input to the client's notification decision (for example, Australia's Notifiable Data Breaches scheme). |
| P4 | Phishing sent from a compromised internal mailbox is trusted. | Every recipient and every click is traced, and the delivered messages are removed. |

Metrics for each problem: [placeholder — filled in from real runs].

## The incident

One story, run as a single compromise in this order:

| Step | What happens |
|------|--------------|
| 1 | Phishing email reaches a user |
| 2 | Unusual sign-in to the account |
| 3 | Malicious OAuth application consent grant |
| 4 | Inbox rule that forwards mail outside the organisation |
| 5 | Internal spread from the compromised mailbox |

MITRE ATT&CK mapping and the tables used for each step: [placeholder — filled in once
checked against real data].

## Deliverables

- An investigation walkthrough that starts from the alert, including the wrong turns
- A record of the containment and hardening actions taken
- A post-incident report for the client

## Results

[placeholder — filled in from real runs]

## Design notes

- Split out of the endpoint project, which dropped the M365 identity and email half
  because it needs a test tenant. This project is that half, done on its own.
- Collect Microsoft Graph activity logs (`MicrosoftGraphActivityLogs`), not just sign-in
  logs. Sign-in logs show that the account authenticated; the Graph logs show what the
  attacker then did through the API — the OAuth consent grant, the forwarding inbox rule,
  and the directory reads before internal spread. The table is not collected by default:
  it is turned on with an Entra ID diagnostic setting routed to the workspace, which needs
  Entra ID P1 (this project already assumes P1) and a directory role to configure. Join it
  back to `SigninLogs` on `SignInActivityId` to tie each Graph call to the sign-in that
  drove it. Graph activity is high volume, so set a short retention and revisit after the
  first ingestion review. [placeholder — field names and the join confirmed against real
  data before any rule is written.]
