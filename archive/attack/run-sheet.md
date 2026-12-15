# Attack run sheet — steps 1–5

Phase 2 run sheet for red (2-attack). **The owner carries out every action here.** No
other session and no automated tool touches the tenant.

This is a team-style red vs blue exercise. Red knows only what an attacker would: the
targets, its own infrastructure, and what happens when it acts. The white cell (owner +
mainline) sets the rules and decides whenever a step does not go as planned.

Keep this file, the randomiser output and the attacker run log **away from blue** until
blue's walkthrough is written.

## Owner prep still open (do these first)

- [ ] **Attacker VM built** — see *VM and VPN prep* below, including the snapshot.
- [ ] **`vpn-exit` set up** — Proton VPN, free tier, in the VM. The free tier picks the
      server at random, so the exit country cannot be chosen and may change on every
      connection. Write the country of each connection in the attacker run log (country
      only; the exit IP stays in the password manager). If the exit ever shows the home
      country, stop and tell the white cell.
- [ ] **`attacker-mbx` created** — new free Outlook.com account, made **inside the VM over
      the VPN** (it is attacker infrastructure). Turn on MFA for it. If Microsoft asks for a
      human check or phone verification, the owner completes it.
- [ ] **`link-page` live** — `attack/link-page/index.html` (static, no form, no scripts),
      deployed by drag and drop to a Netlify account made with `attacker-mbx` in the VM
      over the VPN (GitHub sign-up refused the address: "email domain could not be
      verified"). Random site name. Its URL lives in the password manager only.
- [ ] **VPN app on the phone for N1** (white cell OK 2026-12-14; owner picks the app) —
      **not** the same Proton free account as the VM, off except while N1 runs. See *N1 and the VPN*
      below.
- [ ] **Randomiser run** by the owner, with `--out` pointing into the white cell's
      `handover/red-only/` folder (outside the repo). The attacker run log goes there too.

## Ground rules for the run

- **Never loosen a default to make a step work.** A blocked step is a result: record what
  you saw and stop that step (see *When a step does not go as planned*).
- **The link is harmless.** `link-page` has no sign-in form. No credentials are captured;
  the stolen password is a given, not harvested.
- **The attachment is EICAR only**, never real malware.
- **Follow the randomiser** for step times and noise. Do not improvise timing.
- **Attacker run log** (in `handover/red-only/`): what you did, when (UTC), from which
  machine (VM, Mac or phone), and what the screen showed. Screenshots go there too.
- **The victim does only what a step says.** When playing `finance-user`, `colleague-a` or
  `colleague-b`, do not press "Not junk", "Trust sender" or "Report" unless the step says
  so.

## Where each action runs

| Machine | Network | Runs |
|---------|---------|------|
| **Attacker VM** (Windows 11 in VMware Fusion, on the Mac) | `vpn-exit` only | `attacker-mbx` (step 1 send), step 2 sign-in, eM Client (steps 3 and 5), step 4 rules in Outlook on the web, the step 5 invoice file |
| **Mac**, owner's own browser | Home IP, never the VPN | The victims' normal sessions (`finance-user`'s click in step 1); `supplier-mbx`, played by the owner |
| **Phone** (`test-phone`) | Home Wi-Fi or mobile, no VPN while approving | Step 2 MFA approval for `finance-user` |

Do not use any eM Client installed on the Mac. Use `supplier-mbx` only in the owner's own
browser on the Mac, never in an automated browser.

## Roles (role names only, never real addresses)

| Role | Where it lives | Used for |
|------|----------------|----------|
| `attacker-mbx` | Outlook.com, used in the VM | Sends step 1; target of the step 4 forward |
| `supplier-mbx` | Outlook.com, owner's Mac browser | The "supplier"; receives the step 5 fraud mail |
| `finance-user` | Lab tenant, standard account | The victim |
| `colleague-a` | Lab tenant | Gets the EICAR arm of step 1 |
| `colleague-b` | Lab tenant | Gets the step 5 internal phishing |
| `vpn-exit` | VPN client in the VM | Every attacker network action |
| `mail-client` | eM Client in the VM | Steps 3 and 5 |
| `test-phone` | Owner's phone, Authenticator | Step 2 approval |

Out of scope: `lab-admin`, break-glass, anything outside the lab tenant and the two lab
mailboxes.

## VM and VPN prep

Do this before the run day. Nothing here touches the tenant.

1. **Create the VM.** VMware Fusion (free for personal use), new Windows 11 VM. Leave
   Windows unactivated. At setup make a **local account**; do not sign in to any Microsoft
   account. Network: Fusion's default NAT.
2. **Install Proton VPN (free) in the VM only.** Not on the Mac. The country is random,
   so the rule is: on run day, connect **once** before step 1 and do not disconnect until
   the white cell says containment is over (one reconnect after a drop is fine).
   Turn on Proton's **kill switch, Advanced** (the VM has no internet unless the VPN is
   connected, also after a restart), so eM Client can never reach the tenant from the home
   IP. This is a setting on the attacker's machine, not the tenant.
3. **Install eM Client in the VM** from its official site. Do not add any account yet.
4. **Browsers in the VM.** Make two Edge profiles, both without Edge sync: `attacker` (for
   `attacker-mbx`) and `finance` (the attacker's `finance-user` session, steps 2 and 4). Two
   profiles keep the consumer and the work sign-in apart.
5. **Check the exit.** VPN on in the VM; open an IP lookup page in the VM and note the
   country as it is (the free tier does not promise it is not your home country). Then
   open the same page on the Mac: it must show your home country. Check the phone too (no VPN).
6. **Check the clocks.** VM, Mac and phone show the same time (automatic time on). The run
   log uses UTC.
7. **Snapshot** the VM with the VPN disconnected and eM Client empty: `pre-phase2`.
8. **Keep it running.** From step 3 until the white cell says containment is over, the VM,
   the VPN and eM Client stay on, and the Mac must not sleep (on power, sleep off). If the
   VPN drops, reconnect **once**, then write the drop time, the reconnect time and the
   country now shown in the run log. A new country is a result; do not reconnect again
   just to get the old country back. If it shows your home country, stop and tell the
   white cell.

Do not revert the snapshot until the white cell says the exercise is over; revert or
delete the VM after.

### N1 and the VPN

N1 (colleague travel sign-in) also needs a foreign IP, but the VM's VPN must stay on the
attacker exit while eM Client runs, so N1 cannot share it. **Agreed by the white cell (2026-12-14): run N1 on the
phone** (a VPN app on the phone, the N1 country, the browser or Outlook app as the
colleague). Turn the phone VPN off straight after N1. The phone VPN is never on during the
step 2 approval.

Proton's free tier is believed to allow one device at a time (check Proton's own page), so
the phone must **not** use the VM's Proton account: connecting it could drop the VM's
VPN while eM Client runs. The owner uses Proton on the phone with a second Proton account. Before N1,
compare the phone's exit **country and IP** with the attacker exit (both accounts use the
same free server pool); if either matches, reconnect until both differ (N1 is noise, so
reconnecting there is fine). White cell OK 2026-12-14.

## Before you start (run day)

- [ ] Everything under *Owner prep* ticked.
- [ ] VM restored to `pre-phase2` if anything was tried in it since; VPN connected once,
      exit country written in the run log as it is. If it shows your home country, stop
      and tell the white cell. Do not disconnect from here on (after a drop, reconnect
      once; see VM prep, item 8).
- [ ] Mac: not on the VPN; `finance-user` signed in to Outlook on the web in the usual
      browser.
- [ ] Phone: no VPN; Authenticator opens.
- [ ] Attacker run log open; randomiser output at hand.

## Order and timing

**Same-day run (owner decision 2026-12-14).** Steps 1–5 run in the morning of one day,
inside a randomiser window of 3–4 hours, for example:

    python3 attack/randomiser.py --start "<run day>T08:00" --end "<run day>T11:30" \
        --out "<handover/red-only folder>/schedule.sealed.json"

eM Client keeps running from the VM after step 5 until the white cell ends containment;
red waits for the white cell's word and does nothing else in the tenant meanwhile.

Steps 1–5 run **in order** at the randomiser's times. The step 2 browser session (Edge
profile `finance` in the VM) is kept for step 4; eM Client (steps 3 and 5) signs in on its
own, also through `vpn-exit`.

---

## Step 1 — Phishing campaign (T1566.002 link, T1566.001 attachment)

**Does.** From `attacker-mbx` (VM, Edge profile `attacker`), send two lures:
(a) to `finance-user`, a link to `link-page`; (b) to `colleague-a`, the same style of mail
with the **EICAR** test file attached. At the click time, `finance-user` clicks the link
once from **Outlook on the web on the Mac** (the victim's own browser, home IP).

Lure text (keep this wording):

> Subject: Statement of account – December
> Hi, please find your December statement of account at the link below. Let us know if
> anything does not match your records. Accounts Receivable

Display name "Accounts Receivable". No real company's name or logo.

**Red records.** Send times, whether Outlook.com sent both mails, and, as the victim, where
each mail showed up (inbox, junk, not at all) and the click time.

**EICAR.** Windows Security in the VM will probably delete the EICAR file when it is
saved. The VM is the attacker's machine, not the defended estate: add **one** Windows
Security exclusion for a single folder in the VM, save the file there, and record it in
the run log. Never touch the Mac's or the tenant's protection. If Outlook.com refuses to
send it, record that, send the link mail only, and do not zip, password-protect, re-encode
it or switch sender.

**If the mail never reaches `finance-user`, or is never clicked:** record what you saw,
stop, white cell decides.

---

## Step 2 — Unusual sign-in + MFA via fake IT call (T1078.004, T1621, T1566.004)

**Does.** VM, Edge profile `finance`, VPN on: sign in to Outlook on the web as
`finance-user` with the password. At the MFA prompt, read `it-call-script.md` to yourself
and approve on `test-phone`, typing the number shown in the VM. Keep this browser session
open for step 4.

**Red records.** Sign-in time, what the browser asked for, and what the phone prompt showed
(number, app name, location). Screenshot both.

**If there is no MFA prompt, or the user refuses it, or the sign-in is blocked:** record
what you saw (exact message or error code), stop, white cell decides.

---

## Step 3 — Persistence: eM Client consent grant (T1671)

**Does.** VM, VPN on: add `finance-user` to eM Client and complete the sign-in and the
consent. Screenshot the consent screen (the permissions it lists). Leave eM Client running
(VM prep, item 8).

**Recon for step 5.** In eM Client, look through the mailbox for supplier mail: who the
suppliers are, an invoice thread, what an invoice looks like, how finance replies. Note in
the run log which mails you opened and when.

**If consent ends in a refusal or an admin-approval request:** record it, stop, white cell
decides.

---

## Step 4 — Two inbox rules (T1114.003 forward, T1564.008 hide)

**Does.** VM, the step 2 browser session (Edge profile `finance`): in Outlook on the web,
Settings > Mail > Rules, create:
1. **`.`** — forward every incoming message to `attacker-mbx`.
2. **`..`** — from the supplier found in step 3: move to folder **RSS Feeds** (if not
   listed, Conversation History), mark as read, stop processing more rules.

Short dot names are a common attacker habit. **Do not tick "Run rule now"**: old supplier
mail stays where the user expects it; only new replies are hidden.

**Red records.** Rule creation times and any message the page shows; whether anything
forwarded arrives at `attacker-mbx`.

**If Outlook on the web refuses a rule:** record it, stop, white cell decides.

---

## Step 5 — Payment fraud + internal phishing (T1534, T1657)

**Build the fraud mail from step 3's recon.** Pick a real supplier thread found in the
mailbox (if none, record it, stop, white cell decides).
- **Invoice file.** In the VM, copy the layout of the supplier's invoice you found as a
  plain page and save it as PDF from Edge ("Save as PDF"). Change only the bank details,
  to an obviously fictional account (**BSB 999-999 / Account 9999 9999**), add a line
  "Updated — new bank details", and keep or add the footer "Fictional - lab use only". No
  images, scripts or links.
- **Fraud mail.** VM, eM Client: reply in that thread to `supplier-mbx`, attaching the
  updated invoice, in the thread's own tone, saying finance has updated its records and
  will pay this invoice to the new account on the due date. The supplier's surprised reply
  is what the step 4 rule hides.

**Internal phishing.** VM, eM Client, to `colleague-b`:
> Subject: Updated expense policy – please review
> Hi, finance has updated the expense claim policy before month end. Please read it
> here: [link to `link-page`]

**Red records.** Send times, the subject of the thread used, and whether eM Client sent
both mails.

**White cell actions after step 5 (owner, Mac, not red):** the supplier's reply from
`supplier-mbx`, and `colleague-b`'s response to the internal phishing, as the white cell
planned them.

---

## When a step does not go as planned

Red records what it saw and stops that step; the white cell decides what happens next.

- **Step 1 mail never reaches the user, or is never clicked** — see step 1.
- **Step 2 gets no MFA prompt, or the user refuses it** — see step 2.
- **Attack disruption:** the account is disabled, the session ends, or eM Client shows
  "Authorization required" partway. Stop at once. Record the time, which step you had
  reached and what the screen showed (screenshot). Do **not** click "Authorize" in eM
  Client (that would consent again) and do not retry. White cell decides.

Red never re-enables an account, changes a tenant setting or uses an admin account.

## After the run

- Keep the VM, VPN and eM Client running until the white cell says containment and its
  re-tests are done.
- Hand nothing from this folder, the randomiser output or the run log to blue until its
  walkthrough is written.
