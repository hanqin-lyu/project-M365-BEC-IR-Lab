# Benign noise — how to run each item

Phase 0 artefact. **The owner runs these.** They are normal actions by the other lab
accounts that *look* suspicious and must each be ruled out with evidence during the
investigation. Keep this apart from the investigation files (3-def's `investigation/`) with
the rest of the attack material, until the walkthrough is written.

The randomiser decides **which** of these run and **when** (the invoice item is placed
before the attack; the rest fall anywhere in the window). Run only the items the schedule
lists, at the times it gives. Use role names only.

The point of each item is the *evidence it leaves*, because that is what lets the
investigation separate it from the attack. Do not make a noise item look more malicious
than described — no external forwarding, no mailbox-scoped app consent, no bank-details
content.

---

## N1 — Colleague travel sign-in

- **Looks like:** a second compromised account (foreign sign-in).
- **How to run:** sign in as `colleague-a` (or `colleague-b`) through the VPN exit abroad,
  from that colleague's own known laptop, and complete MFA on **that colleague's own
  registered method**. Do nothing unusual after signing in — read a little mail and sign
  out.
- **From:** the phone, with a VPN app set to the N1 country (not the VM: its VPN must stay
  on the attacker exit while eM Client runs; see run sheet, *N1 and the VPN*; white cell OK
  2026-12-14). Use Proton on the phone with a second Proton account, never the VM's account. Before N1,
  compare its exit country and IP with the attacker exit; if either matches, reconnect. Turn the phone VPN off straight after; it is
  never on during the step 2 approval.
- **Keep it benign:** use the colleague's *own* registered device and MFA (not a fake IT
  call); no consent grant, no inbox rule, no odd activity after the sign-in.
- **Evidence it leaves (for ruling out):** an interactive sign-in from abroad with MFA
  satisfied on the user's own registered device and known client, and a clean session after
  it. Pick a VPN country consistent with a plausible trip and note it, so it reads as travel,
  not as the step 2 exit.

## N2 — Colleague creates a normal inbox rule

- **Looks like:** a second malicious inbox rule.
- **How to run:** as `colleague-b` (or `colleague-a`) in Outlook on the web, create a plain
  rule that files newsletters into a folder (e.g. move messages whose subject contains a
  newsletter name to a "News" folder).
- **From:** the colleague's own session (their normal network, not the VPN).
- **Keep it benign:** **no external forwarding**, no "mark as read / hide" on another
  person's mail, created from the user's own session.
- **Evidence it leaves:** a `New-InboxRule` event from the user's own session and IP, with
  an internal move only and no forward address.

## N3 — Colleague consents to a low-permission app

- **Looks like:** a second persistence app.
- **How to run:** as `colleague-a`, sign in to a legitimate third-party app that requests
  **`User.Read` only** and consent to it. (Pick any well-known app that asks for sign-in /
  basic profile and nothing more — confirm on the consent screen that mailbox permissions
  are **not** requested before approving.)
- **From:** the colleague's own session.
- **Keep it benign:** `User.Read` (or equivalent sign-in / basic-profile scope) **only** —
  no `Mail.Read`, `Mail.Send`, `offline_access` or other mailbox scope. If the app asks for
  more, stop and pick a different app.
- **Rule of engagement:** the app must not ask for mail, file, calendar, contacts or
  chat scopes.
- **Evidence it leaves:** an Entra "Consent to application" event for a low-permission scope
  and **no** `MailItemsAccessed` tied to that app id — the clean contrast with step 3.

## N4 — Supplier sends normal invoice emails (before the attack)

- **Looks like:** every supplier email is fraud.
- **How to run:** from `supplier-mbx`, send one or two ordinary invoice emails to
  `finance-user` **before** the attack window. Ordinary wording, an attachment or a normal
  link is fine; **no** bank-details change request.
- **From:** `supplier-mbx` (Outlook.com).
- **Timing:** the randomiser places this before step 1. If you run it by hand, send it
  before the attack starts.
- **Supplier mailbox:** only from the owner's own browser on the Mac.
- **Keep it benign:** normal invoice content only; the single "change our bank details"
  message is the attacker's (step 5), sent from the compromised session — never from the
  supplier.
- **Evidence it leaves:** supplier mail delivered normally, before the attacker session
  existed, with no bank-details change — so only the step 5 message stands out.

## N5 — A user reports a clean email

- **Looks like:** another phishing wave.
- **How to run:** as `colleague-a` (or `colleague-b`), use the built-in **Report** button on
  an ordinary, legitimate email (for example one of the N4 supplier invoices or a routine
  internal mail).
- **From:** the colleague's own mailbox.
- **Keep it benign:** report a genuinely clean message; do not report one of the attacker's
  lures (those reports belong to step 1 / step 5).
- **Evidence it leaves:** a user-reported message that comes back with a **clean** verdict —
  closed as a false report, the contrast with the real reports of the lures.

---

## Summary (which maps to the README noise table)

| Item | README row |
|------|------------|
| N1 | Colleague signs in through a VPN in another country (travel) |
| N2 | Colleague creates a normal inbox rule (newsletters to a folder) |
| N3 | Colleague consents to a low-permission app |
| N4 | The "supplier" sends normal invoice emails before the attack |
| N5 | A user reports a clean email |
