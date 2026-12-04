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

