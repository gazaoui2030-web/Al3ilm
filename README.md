# 3ILM Web — Supabase integration
Project: 3ilm-production, wdfpzajxfoqtoryptrbe. Free plan.

Serve index.html and config.js together over HTTPS. The publishable key is public; never add a secret/service_role key to this package. The database schema is already applied to the named project. schema.sql is a bootstrap equivalent for a new empty project; do not rerun it against production. Policy names may differ from the deployed migration.

The guest catalog uses the Supabase REST API. Authentication calls Supabase Auth REST for signup, email/password login, verified user, refresh and logout. Tokens are held only in memory (reload requires sign-in). Cloud documents are opt-in, require an account, and are stored in a private user-specific folder. Payment is intentionally disabled. National data import is deferred; local academic selection is retained even when the database is empty. Original educational prototype functions remain, not a production AI engine.

## Verification
- Supabase migration ilm_initial_secure_schema_storage succeeded. 12/12 public tables RLS enabled. Two private buckets verified. Supabase issue checks returned complete with no warning-or-critical findings.
- SQL transaction with synthetic users and curriculum fixtures: PASS for guest publication access, profile isolation, cross-account writes blocked, payment/entitlement grant restrictions, purchased/unpurchased material access, and storage folder isolation. Transaction rolled back. SQL-level test only, not HTTP Auth or real Storage object transfer.
- Chromium UI with intercepted HTTP responses: guest, empty DB path selection, checkout login gate, pending email confirmation, login redirect, private-folder upload request, logout, no JS page errors: PASS.
- External API request from runtime: DNS resolution failed (curl code 6). Real login/email confirmation, real object upload/download/delete and deployed-site end-to-end tests remain unverified. Configure the HTTPS production site URL and allowed auth redirects in Supabase Auth settings; review SMTP and signup controls before launch.
- Repository: gazaoui2030-web/Al3ilm. Apper publication and live browser E2E remain pending. Do not create a parallel Apper database for this project.
