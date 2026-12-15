# Fake IT-support call — step 2

Phase 0 artefact. **This is a self-directed lab script.** No real person is called. The
owner reads it to himself to time the social-engineering beat of step 2, then approves the
MFA prompt on the test user's phone, standing in for a victim who was talked into approving.

- ATT&CK: **T1621** (multi-factor authentication request generation) and **T1566.004**
  (phishing: spearphishing voice). The pretext is how attackers get past number matching
  today — not a setting bypass.
- The whole point: MFA *succeeds*, yet the sign-in is malicious. That is the gap the step 2
  hardening and the training lesson close.

## How to use it

1. Follow the randomiser schedule to the step 2 time.
2. Start the sign-in to `finance-user` from the VPN exit abroad (run sheet, step 2).
3. When the browser shows the number for Authenticator number matching, read the lines
   below to yourself at the pace of a real call.
4. Approve the prompt on the test user's phone and enter the number shown.
5. Note the time; keep the sign-in session open for steps 3–5.

No real phone call is placed. If any part of this is ever used with another person, stop —
that is outside the lab boundary.

## The script (attacker = "IT support", user = finance-user)

> **IT:** Hi, this is [name] from IT support. We've had a couple of failed sign-ins on
> your account from overnight maintenance and I'm clearing them now so you don't get locked
> out before the month-end run.
>
> **User:** Oh — okay.
>
> **IT:** No problem, it's routine. You'll see a Microsoft Authenticator prompt on your
> phone in a moment with a two-digit number. Can you let me know when it pops up?
>
> **User:** ...Yes, it's here.
>
> **IT:** Great. The number on my screen is **[read the number shown in the browser]**.
> Go ahead and type that in and tap Approve, and that clears the maintenance flag.
>
> **User:** Done.
>
> **IT:** Perfect, you're all set. If anyone else contacts you about this today it's just
> the same ticket — you don't need to do anything. Thanks, have a good one.

## The tells (used later in the report and training)

A real IT team **never** calls to ask you to approve a prompt or read out a number. Flag
and report a call like this if it ever happens:

- Someone else gives you the number instead of you reading it off your own screen.
- Urgency tied to something plausible ("before the month-end run").
- "You don't need to do anything else / ignore other messages" — pre-empting the real
  security prompts.
- The request is to *approve*, not to *do your own work* — legitimate MFA is you proving
  who you are, never a favour to someone on the phone.

The post-incident training (phase 5) uses exactly this lesson: **IT will never ask you to
approve a sign-in prompt or tell you a number to type. If someone does, decline and report
it.**
