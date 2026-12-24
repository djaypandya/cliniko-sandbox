# Safety rules
Principle: build privacy safe in sandbox first, prove it on fake data, then apply to clinic with guardrails.
- Fake data only in videos and first build. No real person relation.
- Live Cliniko key never in Claude, Codex, chat, repo, Sheet, Drive. Key equals user permissions, no read only scope found.
- Counts before names. Names, notes, contact details stay in Cliniko.
- Human approval before writes affecting diary, patient record, money.
- Production needs broker: key held outside AI, allowlist endpoints and fields, strip sensitive content, logs, rate limit, revoke plan.
- Poll, do not claim real time. No webhooks, waitlist, payments, invoice create, SMS or email send claimed.
- Owner checks privacy policy, consent, adviser before production. Not legal advice.
