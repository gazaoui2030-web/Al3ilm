# 3ILM Web — Supabase integration
Project: 3ilm-production, wdfpzajxfoqtoryptrbe. Free plan.

Serve index.html and config.js together over HTTPS. The publishable key is public; never add a secret/service_role key to this package. The database schema is already applied to the named project. schema.sql is a bootstrap equivalent for a new empty project; do not rerun it against production. Policy names may differ from the deployed migration.

The guest catalog uses the Supabase REST API. Authentication calls Supabase Auth REST for signup, email/password login, verified user, refresh and logout. Tokens are held only in memory (reload requires sign-in). Cloud documents are opt-in, require an account, and are stored in a private user-specific folder. Payment is intentionally disabled. National data import is deferred; local academic selection is retained even when the database is empty. Original educational prototype functions remain, not a production AI engine.

## Verification
- Supabase migration ilm_initial_secure_schema_storage succeeded. 12/12 public tables RLS enabled. Two private buckets verified. Supabase issue checks returned complete with no warning-or-critical findings.
- SQL transaction with synthetic users and curriculum fixtures: PASS for guest publication access, profile isolation, cross-account writes blocked, payment/entitlement grant restrictions, purchased/unpurchased material access, and storage folder isolation. Transaction rolled back. SQL-level test only, not HTTP Auth or real Storage object transfer.
- Chromium UI with intercepted HTTP responses: guest, empty DB path selection, checkout login gate, pending email confirmation, login redirect, private-folder upload request, logout, no JS page errors: PASS.
- Initial runtime DNS failed; external Firecrawl checks subsequently confirmed HTTP 200 for Auth health/settings and academic_paths REST. Negative login and guest permission checks passed. Real account confirmation and object transfer remain unverified.
- Repository: gazaoui2030-web/Al3ilm. Apper build completed but the project preview requires Apper sign-in. Vercel production deployment dpl_6PeYtreXU1QhnYHcCvf8AYwQSf8b is READY. Firecrawl retrieved https://al3ilm-web.vercel.app/ with HTTP 200 and rendered the Arabic guest homepage without hosting authentication. This is a public technical validation deployment, not a commercial launch. Deployment was from verified repository files; Git-triggered deployment is not configured.
- Supabase currently has zero auth users, zero student files, and zero academic paths. National data remains intentionally deferred. Do not create a parallel Apper database.

## Remaining live acceptance gates
1. Configure Supabase Authentication > URL Configuration: Site URL `https://al3ilm-web.vercel.app` and exact allowed redirect `https://al3ilm-web.vercel.app/`. Verify before signup.
2. Confirm SMTP setup. Supabase's built-in mail service only sends to project team addresses; public signup requires custom SMTP. Keep email confirmation enabled.
3. Using a confirmed test account on the deployed site, sign in, open cloud files, upload a non-sensitive PNG/PDF, download and compare contents, delete it, and sign out. Use a second confirmed test account to verify cross-account isolation. Never share passwords, tokens, or service keys in issues or logs.
4. Before a commercial launch, verify the hosting plan permits commercial use, test mobile browsers, configure monitoring, and complete the remaining backend features.

Official SMTP docs: https://supabase.com/docs/guides/auth/auth-smtp


## Auth follow-up (2026-12-04)
- Frontend commit `4f02d5d991382b15a998f1a7bea1a32c1aba2fa4`: explicit production signup redirect, confirmation-return handling with URL cleanup, error mapping, refresh concurrency guard, profile identity and preservation of active auth form during catalog load.
- Vercel deployment `dpl_FA4AuLiapxBYjpe5H4aXCArv4zny`: READY. Firecrawl live check of `/#error=access_denied&error_code=otp_expired`: HTTP 200, login screen and localized expired-link message observed. This is a synthetic negative callback test, not proof of email delivery or positive confirmation.
- Supabase dashboard URL/SMTP settings still require an authorized dashboard session; the available project connector has no auth settings write operation. No security settings were relaxed. Do not disable email confirmation.
- Dashboard URL configuration: https://supabase.com/dashboard/project/wdfpzajxfoqtoryptrbe/auth/url-configuration — Site URL and exact redirect: `https://al3ilm-web.vercel.app/`.
- SMTP: https://supabase.com/dashboard/project/wdfpzajxfoqtoryptrbe/auth/smtp — enter provider-specific settings in the dashboard only. Do not put SMTP credentials in this repository.
- Release acceptance: after configuration, perform real confirmed signup, sign-in, upload, download byte comparison, delete, sign-out, and second-account access denial. Record only HTTP status and PASS/FAIL, never secrets or personal files. All positive authenticated E2E checks remain pending.

## Live API acceptance runner
Run `python3 tests/live_auth_storage.py` on a trusted computer after creating two dedicated, email-confirmed QA accounts through supported Supabase Auth flows. It prompts for each email/password locally, or reads `QA_A_EMAIL`, `QA_A_PASSWORD`, `QA_B_EMAIL`, `QA_B_PASSWORD` from a trusted runtime environment. Do not commit credentials. The test uses only the public publishable key and each account's own session, uploads a generated PNG, checks list/download SHA-256, verifies other-account and guest denial, refreshes the session, cleans up the object, and signs out. It tests API behavior, not actual delivery of the signup message or UI/browser login. It has not yet been run live; the project had zero confirmed accounts at the latest audit. The script was fetched back from GitHub byte-for-byte. Public homepage was independently rechecked with HTTP 200.
