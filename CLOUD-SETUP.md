# PartLab 10 — public hosting and cloud accounts

PartLab remains a static website. Guest mode, PC Builder, shopping comparisons, hardware library, and IT Mechanic are available without signing in. The account feature uses your own Supabase project; no project or credentials have been created for you. The included SQL and JavaScript are the implementation, not a mock login. The configuration is blank by default.

## 1. Set up your backend
1. Sign up at https://supabase.com/ and create a project on the Free plan. Choose a suitable region and keep the database password private.
2. In your project's SQL Editor, paste the entire contents of `cloud-schema.sql` and run it. This creates a private per-user workspace table. Row-level security restricts select, insert and update to the authenticated owner's user ID; anonymous access is revoked. The SQL can be rerun to recreate the policies.
3. In the project Connect dialog or Settings > API Keys, copy your Project URL and **publishable key** (or the legacy `anon` key). Edit `cloud-config.js` as follows:

```js
window.PARTLAB_CLOUD = {
  url: 'https://YOUR-PROJECT.supabase.co',
  publishableKey: 'sb_publishable_YOUR_PUBLIC_KEY'
};
```

Never put the `service_role`, `sb_secret_...`, database password, or SMTP credentials into a website file. A publishable key is intended for browser use; security comes from the authenticated user session and database policies, not from concealing that key.

## 2. Host it
Upload the **entire website folder** (including `index.html`, `it-mechanic.html`, `cloud-config.js`, and `cloud.js`) to Cloudflare Pages or Netlify. No build command is needed. The output folder is the root containing `index.html`. You can omit README, CSV, JSON archives, SQL and Python tools from the public deployment. The game and theme are unchanged.

For local testing, run `python -m http.server 8000` in the folder and visit `http://localhost:8000/`. Guest mode also works when opening the HTML directly, but accounts require HTTP localhost or HTTPS. Internet access is needed for authentication, the SDK and catalog downloads.

## 3. Configure authentication
In Supabase Authentication > URL Configuration, set the Site URL to your actual public URL, e.g. `https://your-partlab.pages.dev`. Add the exact URLs you use as redirect URLs, including `/` and `/index.html` if both are used; add `http://localhost:8000/` for testing if needed. Enable the Email provider and keep email confirmation enabled. Set a minimum password length of at least 8 characters. Use the actual public URL, not the example URL.

**Important for public signups:** Supabase's default email delivery is restricted to project team addresses and is rate-limited. Configure custom SMTP in the Auth settings for email confirmation and password recovery to work for the general public. Your email provider may have free-tier limits or costs; free hosting does not guarantee unlimited email delivery. Keep SMTP secrets in Supabase, never in the browser. Review spam controls and rate limits before allowing public registrations. The browser uses the official Supabase v2 SDK via jsDelivr; pin and review a specific tested SDK release before a production rollout.

## 4. How syncing works
- Sign in or create an account using the top-bar button. Verify your email before signing in if required by the project.
- PCs, quantities, comparison lists, custom parts and saved marketplace price quotes are stored in one private workspace per account. Referenced full catalog records include source snapshots to keep builds usable on a second device before its catalog loads.
- Guest workspace is separate; choose **Copy guest builds & lists** in My account to add a copy to the account. This is explicit and does not overwrite existing PC tabs. Sign out returns to the guest workspace.
- Changes are saved to an account-specific browser draft, then pushed after a short debounce. The site checks for remote changes when focused, when the network returns, and every 30 seconds while visible. This is not a real-time collaboration editor.
- Concurrent writes use revision checks: if another device updated the remote workspace since the last known revision and there are pending edits, syncing pauses. Export a backup and choose cloud or device in My account; there is no automatic merge. The account's local draft is retained for retry. Closing a tab before upload can leave pending changes; verify “Cloud synced” before leaving.
- Account workspaces are private from other normal accounts through RLS, not end-to-end encrypted. The service operator/database administrators may access stored information. Local drafts and session credentials reside on the browser; use a trusted device, sign out, and clear site data on shared devices (export pending changes first).
- The entire catalog is not saved per account; public catalog cache and game progress remain local. The workspace payload limit is approximately 1.8 MB client side, 2 MB database-side. Very large custom imports may exceed that limit. Export JSON backups regularly. No self-service account deletion UI is implemented; the operator can delete a user in Supabase, which cascades to their workspace. Publish a privacy notice and support contact before inviting users.

## 5. Automatic catalog downloader
On first visit, PartLab requests the 25 supported JSON categories from the public PC Part Dataset. Records appear in the existing library as categories finish. The site uses IndexedDB to cache successfully downloaded records, checks category age on startup, hourly while visible and when focused, and refreshes categories after 24 hours. Failed missing/stale downloads retry with exponential delay (1 minute to 1 hour), or immediately when connection returns. The manual refresh button remains available. Older variants are retained to preserve build references. The 542 bundled records remain available offline; no assumption is made that every upstream row has been independently verified. Catalog-only data is labeled accordingly. The existing offline downloader is included as an alternative.

The automatic downloader runs in the visitor's browser, not on a server after the site closes. If GitHub's raw endpoints are blocked, rate-limited or unavailable, the built-in records and already cached records remain usable. See source https://github.com/docyx/pc-part-dataset. Before public launch, confirm permission for redistribution/use of the underlying third-party data; the repository license may not cover all source data. If permissions are unclear, disable the automatic fetch and replace the bundled data with permitted records before publishing.

## 6. Pre-launch checklist
- Create two separate test accounts and verify that each can only read/write its own row (including attempting a direct API request using the other user ID). Verify anonymous requests cannot read or write workspaces.
- Confirm signup, password reset and email links from external email addresses. Test sign-in from another browser and verify build/price synchronization. Test simultaneous edits, disconnected drafts, sign-out and reload.
- Test real catalog download, cache persistence, mobile navigation, game loading, compatibility and marketplace links on the deployed site.
- Set up privacy notice, account deletion contact, rate limits, email provider, and review external data rights. Review quotas at https://supabase.com/pricing.

## Verification performed here
Both JavaScript files passed Node syntax checks. Chromium tests using simulated storage, mocked Supabase client, and fixture catalog responses passed: 25-category automatic load; sign-in; guest-to-account copy; cloud revision updates; simulated cross-device conflict and selecting the cloud version; sign-out; and separation of two account workspaces. Browser navigation is blocked in this environment, so live authentication, SQL execution/RLS enforcement, email delivery, persistent browser storage and real upstream network downloads have not been verified. This is a deployable integration that still needs a configured backend and live testing, not an already deployed service.

Official documentation: https://supabase.com/docs/reference/javascript/auth-signup ; https://supabase.com/docs/guides/database/postgres/row-level-security ; https://supabase.com/docs/guides/auth/auth-smtp ; https://supabase.com/docs/guides/getting-started/api-keys .
