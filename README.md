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
