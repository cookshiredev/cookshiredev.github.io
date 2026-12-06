# Development and releases

Cookshire has two copies online, built from the same code in this one repository:

| | Production (the live app) | Development (your sandbox) |
|---|---|---|
| Address | https://ash-hata.github.io/weekly-grocery-planner/ | https://cookshire-dev.github.io/ (the name you pick in setup) |
| Built from | the `main` branch | the `dev` branch |
| Published by | GitHub Pages, "Deploy from a branch" (unchanged) | `.github/workflows/deploy-dev.yml`, on every push to `dev` |
| Looks like | the normal app | orange frame, orange browser bar, "DEV · Cookshire" tab title, a **DEV** tab on the right edge |
| Saved data | real users' browsers, at `ash-hata.github.io` | only test data, at `cookshire-dev.github.io` |

There is one copy of the app code. `main` is what's live; `dev` is `main` plus whatever you're working on. A release is merging `dev` into `main`.

## Why the data can't mix

Browsers keep saved data (local storage) per **origin**: the scheme plus the full hostname, such as `https://ash-hata.github.io`. The path after it doesn't matter, so every repository under `ash-hata.github.io/…` shares one storage area. A dev copy at `ash-hata.github.io/cookshire-dev/` would read and write the same saved meal plans, settings and backups as the live app.

So the dev site lives under a **different GitHub owner**, a free GitHub organization. `cookshire-dev.github.io` is a different hostname, so the browser gives it its own empty storage. Nothing the dev copy does (saving, importing, clearing site data, a bug that wipes storage) can reach production data, and production users never load the dev copy.

Extra guards:

- The dev workflow refuses to publish to any repository owned by `ash-hata`.
- If the dev build is ever opened on the production address, it shows a red warning across the top.
- The dev copy is marked `noindex`, so search engines leave it out.
- The app's storage keys and data format are not changed by any of this.

## One-time setup (about 15 minutes, all on github.com)

1. **Create a free organization** for the dev site: your profile picture → Your organizations → New organization → Free. Name it something like `cookshire-dev`. The dev address will be `https://<that name>.github.io/`.
2. **Create the dev-site repository** in that organization, named exactly `<org name>.github.io` (for example `cookshire-dev.github.io`). Public, empty (no README).
3. **Make a deploy key** (lets the workflow publish to that one repository and nothing else). On your computer, in a terminal (PowerShell works):
   `ssh-keygen -t ed25519 -C cookshire-dev-deploy -f cookshire-dev-key -N ""`
   This makes two files: `cookshire-dev-key` (private) and `cookshire-dev-key.pub` (public).
   - In the **dev-site repository**: Settings → Deploy keys → Add deploy key. Paste the contents of `cookshire-dev-key.pub`, tick **Allow write access**, save.
   - In **this repository** (weekly-grocery-planner): Settings → Secrets and variables → Actions → **Secrets** → New repository secret. Name `DEV_SITE_DEPLOY_KEY`, value: the contents of `cookshire-dev-key` (the private one).
   - Then delete both key files from your computer.
4. **Tell the workflow where to publish.** Same page → **Variables** tab → New repository variable. Name `DEV_SITE_REPO`, value `cookshire-dev/cookshire-dev.github.io` (your names).
5. **Push the `dev` branch** (it holds this setup). The "Deploy development site" workflow runs under the Actions tab and makes the first commit in the dev-site repository.
6. **Turn on Pages for the dev site**: dev-site repository → Settings → Pages → Deploy from a branch → `main`, `/ (root)` → Save. After a minute or two the dev address works.

Production settings are not touched at any step.

## Everyday development

1. Work on the `dev` branch. When using an AI tool, say: "Work on the `dev` branch of ash-hata/weekly-grocery-planner. Don't touch `main`."
2. Each push to `dev` republishes the dev site in a minute or two (watch the Actions tab). Production doesn't change.
3. Open the dev site on your computer and your phone. The **DEV** tab on the right shows the version in this build, the version live in production, the commit, when it was built, and every change not in production yet.
4. Half-finished work can sit on `dev` as long as you like. Production users never see it.

**Test data.** The dev site starts empty, like a new visitor. For a filled-in app, open the DEV tab → download the sample backup → Settings → Your data → Import backup. It's made-up data: two "TEST" stores, a test budget and a test pantry item. Don't import a backup exported from the live app into dev; build test data in dev instead.

**Preview on your own computer** (optional): `python3 tools/build-dev.py --src . --out _dev_site`, then `python3 -m http.server 8001 --directory _dev_site` and open http://localhost:8001. `localhost` is yet another origin, so this is isolated too.

## Release: Development → Testing → Approved → Production

### 1. Get the release ready on `dev`

- Raise `APP_VERSION` in `index.html`: **patch** (1.5.0 → 1.5.1) for fixes and small changes, **minor** (1.5.0 → 1.6.0) for new features, **major** (1.x → 2.0.0) for big changes to the app or how it stores data.
- Add the release's patch notes at the top of `RELEASES` (see README → "Patch notes for a new release").
- Optional: switch on an advance warning in production's `notices.json` (README → "Update notices").
- Push to `dev` and check the DEV tab shows the new version.

### 2. Test on the dev site

Use the checklist in the pull request (below). The main points:

- New changes work, on a computer and on a phone.
- Old features still work: plan a week, recipes, shopping list, library, import, settings, backup export and import, light/dark.
- Saved data survives: import the sample backup on the old dev build, then push the new build and reload. Everything is still there.

### 3. Open a release pull request

On GitHub: Pull requests → New → **base: `main`**, **compare: `dev`**. Title it like "Release 1.6.0". The description fills in with the release checklist.

Opening it publishes nothing. GitHub runs **Release check** on it automatically (`tools/release-check.py`). It plays a returning visitor: saved data from the current live version, then the new version at the same address, then a reload. It fails if saved data is lost, changed or unreadable, if the pre-update backup copy wasn't made, or if any section shows a script error or sideways scrolling on a computer or phone screen. The result appears at the bottom of the pull request.

### 4. Approve and publish

When the checks are green and you're happy, tap **Merge pull request** (choose "Create a merge commit"). That's the release: GitHub Pages republishes production from `main` in a minute or two, exactly as it does today.

Nothing reaches production any other way. Nothing is scheduled, and pushing to `dev` never touches `main`.

Optional, to make rollbacks easy to find: Releases → Draft a new release → tag `v1.6.0` on `main` → Publish.

### 5. After the release

- Open the live app and check the version (ⓘ → Updates & dev notes) and the What's new popup.
- If you edited `notices.json` on `main`, bring it into `dev` so the two don't drift: Pull requests → New → base `dev`, compare `main` → merge.

## Rolling back a release

If a release causes a serious problem:

1. On GitHub, open the release's merged pull request and tap **Revert**. GitHub makes a new pull request that undoes it.
2. Merge that pull request. Production goes back to the previous version in a minute or two.

What happens to people's data: a rollback only changes the app's code. Saved data stays in each browser. Older versions of Cookshire read data saved by newer ones, as long as the newer version didn't change the format of saved data. If a release did change it (that should be a major version), test the rollback on the dev site before relying on it. Each browser also keeps one untouched copy from before the update, offered under Settings → What's new.

Afterwards:

- Fix the problem on `dev`. To get the reverted work back on `dev`, merge `main` into `dev`, then revert the "Revert" commit on `dev` (ask your AI tool: "merge main into dev, then revert the rollback commit on dev").
- Give the fixed release a **higher** version than the one you rolled back (rolled back 1.6.0 → release 1.6.1 or 1.7.0), so returning visitors see What's new again.

## Which files do what

| File | Used by | Purpose |
|---|---|---|
| `index.html`, `media/`, `notices.json` | both | The app. Same file in both; `dev` just runs ahead of `main`. |
| `.github/workflows/deploy-dev.yml` | development | Builds and publishes the dev site on pushes to `dev`. Never runs for `main`. |
| `tools/build-dev.py` | development | Makes the marked dev copy. The app's code isn't changed. |
| `tools/dev-data/sample-backup.json` | development | Made-up test data. |
| `.github/workflows/release-check.yml`, `tools/release-check.py` | release | The automatic saved-data and layout check on pull requests into `main`. |
| `.github/pull_request_template.md` | release | The release checklist. |
| Settings → Pages (this repository) | production | Unchanged: deploy from `main`. |
| Secret `DEV_SITE_DEPLOY_KEY`, variable `DEV_SITE_REPO` | development | Where and how the dev site is published. |

These files also end up on `main` after the first release. They don't change the live app: GitHub Pages serves `index.html` as before, and the workflows only run for `dev` and for pull requests.

## Limitations

- **The dev site is public.** Free GitHub Pages sites can't be private, so anyone who knows the dev address can open it. It's unlisted and marked `noindex`, but don't put anything secret in it. For fully private testing, use the local preview above.
- **Each device has its own dev data**, just like production: test data on your computer's dev copy doesn't appear on your phone. Import the sample backup on each device you test.
- **Your portfolio shares production's origin.** `ash-hata.github.io/html-portfolio` and the live app are the same origin. That's how it is today and it's harmless as long as the portfolio doesn't use storage names starting with `grocery-planner-` or `pantry-buddy-`.
- **One-time setup is manual**: the organization, deploy key and Pages setting have to be done by you on github.com.
