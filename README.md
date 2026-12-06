# Cookshire

A single-file web app that plans a week of meals, turns them into one grocery list rounded to real package sizes, and keeps the week inside a budget. It works on its own in any modern browser. AI tools help through copy and paste; the app itself never depends on one.

## Layout: six sections

The app is one page with a navigation bar: tabs under the header on a computer, a bar along the bottom on a phone. Switching sections doesn't reload anything, and the address changes (`#/plan`, `#/shopping`…), so the browser's Back button, bookmarks and refresh all land on the same section.

| Section | What's there |
|---|---|
| **Meal plan** | A summary of the week's chosen meals and whether the plan is set. Tap a meal to open its recipe, and tap Mark cooked when you've made it so its ingredients come out of What I already have. Nothing is planned or changed here. |
| **Recipes** | Where the week is planned: the weekly budget and how the week compares to it, a summary of household and food settings, Plan my week to fit my budget, Shuffle dinners, and Replace meals that don't fit. Each day has Cooking, Home all day (holiday) on weekdays (on, lunch is picked from a menu; off, kids get the school lunchbox and adults have leftovers), and dinner guests. Each meal can be opened, swapped, removed, favorited or marked cooked. Set this week's plan / Change plan / Start a new week appear at both the top and the bottom of the page. While the plan is set, swapping, removing and the day settings are paused. |
| **Shopping** | The grocery list with totals, store choice and the store comparison; What I already have; and the store price check. |
| **Recipe library** | Browse and search every recipe with all the filters, sources and attribution, plus your own recipes and favorites. |
| **Import recipes** | Paste text, upload a file or photo, use a link, or type a recipe, then review it before saving. Cancel or Escape goes back to where you were. |
| **Settings** | Household size, portion size, where you usually shop, the weekly budget, lunchboxes, food preferences, your grocery stores, and backup, restore and data. |

Everything reads from one saved copy of your data, so a change in one section shows up everywhere straight away. For example, a budget changed on Recipes is the same budget in Settings, and a meal removed on Recipes is gone from Meal plan and the shopping list. The counts on the Recipes and Shopping tabs update as you go. Your saved data and backup files are the same as before the redesign.

## Files

| File | What it is |
|---|---|
| `index.html` | The complete app. One file, no build step. |
| `media/cookshire-tutorial.mp4` | The 2½-minute tutorial video shown in the welcome popup. |
| `media/cookshire-tutorial.vtt` | English captions. Both videos share the same narration, so they use this one file. |
| `media/cookshire-tutorial-poster.jpg` | The video's cover image. |
| `media/cookshire-tutorial-mobile.mp4` | The same tutorial recorded on the phone layout, as a vertical (9:16) video. Phones play this one. |
| `media/cookshire-tutorial-mobile-poster.jpg` | The vertical video's cover image. |
| `grocery-planner-prompt.md` | A prompt that turns any AI into a meal planner, with the RECIPE and PRICES formats the app reads. |
| `README.md` | This guide. |

Keep the `media` folder next to `index.html`. Without it the app still works; the welcome popup just says the video couldn't load.

## Update notices and patch notes

Cookshire has three kinds of popups. They never stack: only one shows at a time, in this order.

1. **Welcome (first visit only).** The tutorial video and tips. Nothing else appears on a first visit, and the ⓘ button reopens it any time.
2. **Upcoming update warning.** Shown to returning visitors while you have one switched on in `notices.json`.
3. **What's new (patch notes).** Shown once to a returning visitor after the app version changes. If they missed several updates, all of them are listed, newest first.

Each browser keeps its own notes, separate from the saved recipes and plans:

| Saved in the browser as | What it remembers |
|---|---|
| `pantry-buddy-intro-seen` | the welcome popup was closed |
| `pantry-buddy-last-version` | the version whose patch notes this browser has seen |
| `pantry-buddy-notice-seen` | the id of the warning whose popup was closed |

An update never clears or resets saved data. On the first visit after a new version, the app keeps one untouched copy of the saved data from before. Settings → What's new offers it as a backup download. If saved data ever can't be read, it's set aside under its own name instead of being replaced, and the app says so.

### Where the warning lives

`notices.json`, in the top folder of the repository, next to `index.html`:

- On GitHub: `https://github.com/ash-hata/weekly-grocery-planner/blob/main/notices.json`
- Live: `https://ash-hata.github.io/weekly-grocery-planner/notices.json`

The app reads it every time it opens. Editing only this file is enough: the app itself doesn't change. It's public, so put nothing private in it.

| Field | What it does |
|---|---|
| `enabled` | `true` shows the warning, `false` hides it. |
| `id` | Any short name. **Change it when you publish a new warning**, so people who closed the old one see the new one. Keep it the same for small wording fixes. |
| `title` | The heading. |
| `updateDate` | The day of the update, as `YYYY-MM-DD`. |
| `updateTime` | Optional, written however you like ("8:00 PM Central"). |
| `message` | The text. `{date}` is replaced with the date and time. |
| `showFrom` | Optional first day to show it, as `YYYY-MM-DD`. |
| `expires` | **Required.** The last day it shows (through the end of that day), as `YYYY-MM-DD`. A date and time also works, such as `2026-12-12T20:00:00-06:00`. |
| `endsWithVersion` | Optional. Once the app reaches this version (the update happened), the warning stops even before `expires`. |
| `exportReminder` | `true` adds the "Export a backup" button. It downloads the backup straight away. |
| `exportHelp` | Optional text for the backup tip. |
| `previewNotice` | Optional draft, shown only with `?notice-preview` (see below). |
| `releases` | Optional patch-note corrections, matched by `version`. |

`notices.example.json` has a filled-in, active example. The app never reads it.

### Publish, edit or remove a warning

1. Open `notices.json` on GitHub and tap the pencil (Edit this file).
2. To publish: set `"enabled": true`, fill in `updateDate`, `message` and `expires`, and give it a new `id`.
3. Tap **Commit changes**, then commit directly to `main`.
4. To edit: change the text and commit again. Keep the same `id` unless you want everyone to see the popup again.
5. To remove it: set `"enabled": false` and commit. It also disappears on its own after `expires`, or once the app reaches `endsWithVersion`.
6. If the file has a typo that breaks it, the app treats it as "no warning" and works normally. Check it by opening the live `notices.json` link above: if the browser shows it neatly, it's valid.

### Try it before everyone sees it

Leave `"enabled": false` (or use `previewNotice`) and open:

`https://ash-hata.github.io/weekly-grocery-planner/?notice-preview`

It shows the warning to you, marked **Preview**, ignoring `enabled` and the dates. Previewing doesn't mark it as seen.

### How fast changes show up

- **Saving on GitHub:** GitHub Pages republishes the site, usually within a minute or two. You can watch it under the repository's **Actions** tab.
- **Fetching:** the app asks for `notices.json` with a unique address each time and tells the browser not to use a stored copy. On December 5, 2026, GitHub returned a fresh copy for those requests rather than its stored one (it normally keeps copies for 10 minutes). So everyone sees the change as soon as the Actions run finishes.
- **Small download:** checking downloads only this small file, not the whole app.
- **Open pages:** someone with Cookshire already open sees the change the next time they open or refresh it.
- **Offline:** if the file can't be reached (offline, opened from a file, or blocked), no warning shows and everything else works.

### Patch notes for a new release

1. In the app code, raise `APP_VERSION` (currently `1.3.0`). Use a higher number every release, such as 1.3.1 for fixes or 1.4.0 for new features.
2. Add an entry at the top of `RELEASES` in the update-notice script, with `version`, `date` (`YYYY-MM-DD`), `title`, and any of `new`, `improved`, `fixed` and `action` (things people should do, shown first as "Please note").
3. Publish the app as usual. Returning visitors see the notes once. A release with no entries shows no popup.
4. To fix wording after release without republishing, add the corrected lists under `releases` in `notices.json` with the same `version`.
5. If an advance warning announced this release, set its `endsWithVersion` to the new version so it stops on its own.

## Choosing recipes for the week

On **Recipes**, each meal has a search box instead of a long menu. Click it to see every choice, grouped as Favorites, Your recipes, App shopping lists, Recipe library, and Not in your current settings. Or type a few letters (a name, cuisine, protein or site) to narrow it down, with names that match listed first. Use the arrow keys and Enter, or click.

- **Your recipes are always offered.** Imported and saved recipes appear even when your Settings would leave them out, such as a cuisine you didn't pick. Those are listed under "Not in your current settings" with the reason, and you can still choose them.
- **Library recipes you haven't saved** are in the list too. Picking one saves it to My recipes and puts it in that meal.
- **From the Recipe library:** each card has "Plan it on [day]" and "Add to dinner". A message at the bottom of the screen confirms where it went, with a link to Recipes. While the week's plan is set, you're told to tap Change plan first.

## Finding stores near you

Under **Settings → Your grocery stores**:

1. Enter your ZIP code, choose how far (5, 10 or 20 miles), and tap **Copy store-finder request**.
2. Paste it into any AI that can search the web.
3. Paste its STORES reply and tap **Review stores**.

Each store is listed with its address, a choice of how you shop there (only the ways the reply says it offers) and a fee. Tick the ones you use and tap **Add selected stores**. Stores you already added are marked and can't be added twice. Nothing is added until you choose. Inside Claude, the older one-tap "Suggest stores" button still appears.

## Shopping views

**Shopping → Show prices for** has:

- **Estimates:** the app's starting or your own prices.
- **Shopping plans** (when you have two or more stores):
  - **Cheapest by item:** each item where it costs least, counting store fees, however many stores that takes.
  - **Most convenient (one store):** everything at the single cheapest store for this list.
  - **Most efficient (fewest stops):** balances price against the number of stores. Each extra stop counts as $5 of time and gas by default, which you can change in the note under the menu. At $0 it matches Cheapest by item; set it high and it becomes one store. It considers up to four stores together (fewer if you have many).
- **One store:** prices at that store only.

In the shopping plans, the list is grouped by store ("At Aldi · 16 items · $67.00"), then by aisle. A note explains the choice and what more stops would save. Fees are included in the checkout total, and Copy list follows the same grouping. A price you type in a plan view is saved to the store that item is bought at.

**Why an item has no "cheapest" tag:** the item says so: "about the same at all 3 stores" (within 3%), "only Publix has a price", or "no store prices yet". When two stores tie, both are named.

## Welcome popup and tutorial

- **First visit:** the popup opens over the app the first time Cookshire is opened in a browser. It holds the tutorial video and "A Few Things to Know Before You Get Started."
- **Remembered per browser:** closing it (✕, Start planning, Escape, or the dimmed area) saves `pantry-buddy-intro-seen` in that browser's local storage, a separate key from your saved data. It doesn't open by itself again in that browser. Another browser or device shows it once on its own first visit.
- **Info button:** the ⓘ button in the header, next to light/dark mode, opens the Help & developer menu. Its first item, **Welcome & tutorial video**, reopens this popup any time. Reopening doesn't change the first-visit setting.
- **Computer:** centered with a dimmed background. The expand button switches to a larger view and back.
- **Phone:** fills the screen and plays the vertical version of the tutorial, recorded on the phone layout with the same narration. It plays right in the popup, so there's no need to go full screen or turn the phone, and it stays large in in-app browsers like Facebook's. The player's own full-screen button still works if you want it. Tapping Close stops the video, closes the popup and leaves you on the screen you were on, with nothing reset.
- **Video:** never plays sound by itself. It has standard controls (play, pause, volume, full screen) and English captions. Closing the popup in any way stops it.
- **Accessibility:** keyboard reachable, with visible focus rings and labeled buttons. The opening animation is skipped when the device asks for reduced motion.

## Help & developer menu (the ⓘ button)

The ⓘ button opens a small menu. Everything in it opens in one panel with tabs, so people can move between them.

| Menu item | What's there |
|---|---|
| **Welcome & tutorial video** | The welcome popup (video and "A Few Things to Know"). |
| **How-to guides** | Short step-by-step guides: plan your first week, add recipes, check prices, use what you already have, back up or move devices. |
| **Updates & dev notes** | The current version, any upcoming-update notice, dated dev notes, and every release's patch notes. |
| **Make your own Cookshire** | Download the app file, the AI meal-planner prompt, or the whole project as a .zip; how to run a copy or put it on GitHub Pages; a copyable prompt for customizing it with any AI; and a reminder to export a backup, since a new copy starts with its own empty data. |
| **Report a bug** | Tips on what to leave out (name, contact details, stores, ZIP code, budget, household) and a note that screenshots are welcome, then a button that opens the Google bug-report form. An optional helper drafts the report on the device so it can be copied into the form. |

**The bug-report form** is a Google Form owned by the developer: [Cookshire bug report](https://docs.google.com/forms/d/e/1FAIpQLSfi_FVsXZqpsCW2T3cZ06BYwd4jGl11WIMfTFzdzk0woF-hTg/viewform). It doesn't collect email addresses or require sign-in. It has no file-upload question on purpose, because Google makes everyone sign in once a form has one; people can paste a link to a screenshot they've shared instead. Answers appear under the form's Responses tab.

**Bug reports stay private.** Cookshire never sends a report anywhere; people choose what to type into the form and whether to submit it. Without a form link set, the panel falls back to copy, save, and GitHub issue. Saved recipes, plans, budget, stores and prices are never added. "Technical details" (app version, browser and system name, window size, which section is open, light or dark mode) can be turned off, and the whole report can be edited before it's shared. GitHub issues are public, and the panel says so.

### Adding guides, dev notes and a bug-report form

No app change needed: add these to `notices.json` (see `notices.example.json`).

| Field | What it does |
|---|---|
| `guides` | Extra how-to guides, shown above the built-in ones. Each has `title`, optional `minutes`, `steps` (a list) or `text`, and an optional `link` (https only) with `linkLabel`. Plain text only. |
| `devNotes` | Dated notes for Updates & dev notes: `{"date": "YYYY-MM-DD", "text": "…"}`. Shown newest first with the built-in ones. |
| `support.formUrl` | Optional https link to a form (Google Forms, Microsoft Forms, Tally…). Adds a **Copy and open the bug-report form** button. The app copies the report and opens the form; the person pastes it. Whatever they submit there follows that form provider's privacy policy. |
| `support.email` | Optional address. Adds **Email it from my mail app**, which opens the person's own mail app with the report filled in. Nothing is sent until they press Send. |

Leave `formUrl` and `email` empty to offer only Copy, Save and GitHub.

## Development and releases

Changes are built and tested on a separate development copy first, then released to this live app when approved. The dev copy has its own address, so its saved data never mixes with yours. See [RELEASING.md](RELEASING.md) for the addresses, the release steps and how to roll back.

## Put it online (free)

**GitHub Pages**
1. Create a public repository and upload the HTML file renamed to `index.html`.
2. Settings → Pages → Source: "Deploy from a branch", branch `main`, folder `/ (root)`. Save.
3. Your link appears on that page after a minute or two.

**Netlify**
1. Rename the file to `index.html` and put it in a folder.
2. Drag the folder onto app.netlify.com/drop.

No server, account, API key or paid service is needed. The only outside request is for the Fredoka and Inter fonts from Google Fonts; without internet the app falls back to system fonts.

## Where your data lives

- Everything saves automatically to **this browser on this device** (browser local storage).
- It does **not** sync. Your phone, another computer, another browser, or a private window each start empty.
- Clearing your browser's site data deletes it.
- **Your data → Export backup** downloads a `.json` file with all recipes, meal plans, settings, budget, stores, prices and ingredients. **Import backup** restores it after checking the file and asking before anything is replaced. **Undo restore** puts back what you had.
- If a page host blocks downloads (some AI canvases do), use **Copy backup text** and keep the text somewhere safe.
- If the browser refuses to save (some private modes), the app says so and warns you before you close the page.

When the app runs inside Claude as a Claude artifact, it also saves to your Claude account. The portable copy never does.

### Backup file format (version 1)

```json
{
  "app": "weekly-grocery-planner",
  "backupVersion": 1,
  "appBuild": "2026-12-05",
  "exportedAt": "2026-12-05T19:40:00.000Z",
  "theme": "auto",
  "photos": { "recipeId": "data:image/jpeg;base64,…" },
  "data": { "days": [/* 7 days */], "kitchen": [{ "name": "thick sliced pork chops", "amt": "4 pack", "k": "porkch", "q": 2, "est": true }], "pantry": { "porkch": 2 }, "custom": { "recipes": {}, "items": {} }, "stores": [], "sp": {}, "pm": {}, "...": "..." }
}
```

A backup is rejected, with nothing changed, if it isn't valid JSON, wasn't made by this app, comes from a newer backup version, or has a damaged meal plan, recipe, store list or price table.

## Using any AI

The app does all the math: quantities, package rounding, unit prices, budgets and validation. AI only finds and reads things.

### Recipes

### Uploading a recipe file

**Add a recipe → Upload a file** works anywhere, with no AI needed. It accepts:

- **PDF:** read with pdf.js. Scanned PDFs are read with text recognition.
- **Word .docx:** unzipped right in the browser.
- **Text files:** .txt, .md and .rtf.
- **Photos or screenshots:** read with Tesseract text recognition. Inside Claude, Claude reads photos instead.

pdf.js and Tesseract are free and load from jsDelivr the first time they're needed, so that first use needs internet. The file itself is read in your browser and never uploaded anywhere. Older .doc files need to be saved as .docx or PDF first.

The app's built-in reader then fills in the recipe form:

- **Basics:** the name, servings, prep and cook times, and steps.
- **Ingredient matching:** lines are matched to the app's ingredients ("1 (14.5 oz) can diced tomatoes" → 1 can of diced tomatoes, "2 chicken breasts" → about 1 lb, marked as an estimate).
- **No guessing:** amounts that can't be converted exactly, like cups of shredded cheese into ounces, are left blank and highlighted.
- **Skipped:** salt, pepper, oil and small amounts of spices.
- **Kept as new ingredients:** things the app doesn't know, like cream cheese.

You check everything before saving. Plain recipe text pasted on the Paste text tab now goes through the same reader, so an AI is optional.

1. **Add a recipe → Paste text → Copy prompt for any AI.**
2. Paste the prompt into Claude, ChatGPT, Gemini or another assistant, along with the recipe text, a link it can open, a video caption or screenshots.
3. Paste the `RECIPE` block it returns and tap **Read recipe**. The app reads the block itself.
4. Review the form. The app never fills in missing information:
   - Missing servings or recipe name: you must fill them in before saving.
   - Missing quantities, units that can't be converted (like cups of shredded cheese into ounces), missing package details for new ingredients, or no instructions: highlighted, listed, and saved only after **Save anyway**.
   - Ingredients without a quantity are kept with the recipe but left off the grocery list, and the recipe is marked **Incomplete** until you finish it.

Inside Claude, **Read recipe** can also read plain recipes and screenshots directly. Those results go through the same review.

### Prices
1. Add your stores under **My stores**.
2. **Copy price-check request** (tick "Only missing or old prices" to refresh just those) and paste it into an AI that can browse websites, such as Claude with Claude in Chrome or ChatGPT agent mode.
3. Paste its `PRICES` reply and tap **Review prices**. Every line is checked and shown before anything is saved:
   - **Can't be used:** unknown item, no usable price, no store line.
   - **Flagged:** no product name, no package size, size that can't be compared with the item, product name that doesn't look like the item, unusual price, out of stock, no date, date in the future, date more than 14 days old, no source link.
4. Untick anything you don't want, then import.

### Price status

| Status | Meaning |
|---|---|
| Verified | You typed the price or marked it checked ("I checked this price, mark verified"). |
| AI-researched | Reported by an AI with an https source link. Not confirmed by the app. |
| Estimated | Starting estimates, your own estimates, or AI prices without a source link. |
| Unavailable | The AI reported it couldn't find a price. The estimate is used and labeled. |

AI prices are never marked Verified automatically. Prices more than 14 days old, or with no date, show a warning wherever they appear. In the "Estimates" view every price is labeled as an estimate, including ones based on a store's recent price. In a store view, items without a price from that store say so.

### Unit prices and package sizes

The app reads package sizes (oz, lb, g, kg, fl oz, gallons, quarts, pints, ml, liters, counts and dozens) and compares stores by price per ounce, fluid ounce or item, not by package price. Each store's total uses that store's own package size, so a 32 oz bag is bought once instead of two 16 oz bags. When sizes can't be compared (for example "each" against ounces), the price is used per package and flagged. A simple word check flags products whose names don't match the list item.

## What I already have

Use the **What I already have** section, just below Household, to tell the app what's already in your kitchen. Type it the way you'd say it:

| What do you have? | How much? | The app reads it as |
|---|---|---|
| thick sliced pork chops | 4 pack | Pork chops, about 2 lb (4 × about 0.5 lb, an estimate) |
| thin sliced porkchops | 8 pack | Pork chops, about 2 lb (8 × about 0.25 lb, an estimate) |
| honey ham | 8 oz pack | Deli ham, 8 oz |
| rice | 5 lb bag | Rice, 11.25 cups dry (from the usual 3 lb bag = 6.75 cups) |
| eggs | 1 dozen | 12 eggs |
| ground beef | 1 1/2 lb | Ground beef, 1.5 lb |

- **Matching:** before you add an entry, the app shows which ingredient it **counts as** and the **amount for planning**. You can change either.
- **Estimates:** when you give a count of meat with no weight, the weight is estimated from the cut and marked "estimated weight". Use the weight on the package if you have it.
- **Notes:** if nothing in the recipes matches, the entry is kept as a note and doesn't change your list. You can also pick an ingredient it can stand in for.
- **Separate entries:** each entry keeps your own words. Thick and thin pork chops stay separate but both count toward pork chops.
- **Grocery list:** if what you have covers this week's need, the line says "Covered by what you already have" and costs nothing. If it covers only part, the line buys the rest.
- **Recipe ideas:** each ingredient lists up to 3 recipes that use it and fit your settings. Tapping one puts it on a free day.
- **Planning:** "Plan my week to fit my budget" treats what you have as free and says which items it used.
- **Discover:** "Only recipes that use what I already have" filters to recipes that use them.
- **Updating amounts:** "Cooked this week? Subtract what was used" lowers the amounts. They never change on their own.

Deli ham and bacon were added as ingredients, with 10 recipes that use them (breakfasts, lunches and dinners).

### Specific cuts, bone-in vs. boneless, and swaps

Common cuts are their own ingredients, each with recipes written for it:

- **Chicken:** drumsticks, bone-in thighs, leg quarters, wings, whole chicken, ground chicken
- **Pork:** bone-in pork chops, pork tenderloin, pork shoulder
- **Beef:** stew meat, chuck roast, steak

Typing "chicken drumsticks" or "bone-in pork chops" matches that exact cut, never chicken breasts or boneless chops. Weights for bone-in cuts include the bone.

A cut is used only by recipes made for it until you tick **Also use in place of** on its entry. For example, you might tick chicken breasts on your drumsticks. Then:

- **Bone is accounted for.** 1 lb of drumsticks counts as about 0.65 lb of boneless meat.
- **Grocery list:** the line says which of your items it used.
- **Cooking notes:** the day's meal shows a note on how cooking changes. For example, bone-in drumsticks take about 40–45 min at 425°F, compared with 20–25 for breasts, and chicken should reach at least 165°F. Pork should reach 145°F and rest 3 minutes.

### Snacks and drinks for lunchboxes

Under Household, **In each lunchbox** sets what goes in each kid's school lunchbox, one of each per school day. The choices are deli turkey, cookies, fruit, juice box, fruit snacks, applesauce pouch, granola bar, snack crackers, string cheese and yogurt tube.

Snacks you add under What I already have are used first. The app recognizes names like Capri Sun, Gushers, Goldfish and Go-Gurt. Anything it doesn't recognize can be ticked "It's a snack or drink" to become a lunchbox item.

The older **Have it** checkbox on each grocery line still works. It marks a whole line as owned.

## This week: set the plan, shop, cook, open recipes

- **Set the plan:** "This week's meals" has a status bar. When the meals look right, tap **Set this week's plan**. The menus lock, and "Plan my week", "Shuffle" and "Replace" are turned off so nothing changes by accident. Tap **Change plan** to edit again. **Start a new week** clears the cooked marks and keeps what's in your kitchen.
- **Open a recipe:** tap any planned meal. The recipe view shows your photo, the source, the ingredients scaled to that day's servings (you can change the servings), and the instructions:
  - **Linked recipes** have a button that opens the original page.
  - **Your imported recipes** show your own steps.
  - **The app's dishes** link to the matching recipe on a site, or say there isn't one (see below).
- **After shopping:** tick items on the grocery list as you get them, then tap **Add ticked items to What I already have**, or tap **I bought everything on the list**. What you bought moves into What I already have, the list shows it as covered, and the bar shows when you shopped.
- **Cooking:** **Mark cooked** on a meal takes what it used out of What I already have. Cooked meals stop counting toward the grocery list, and tapping again undoes it.

## The app's dishes and their recipes

The app doesn't write its own cooking instructions. Each of its dishes is a **shopping list**: the app's own estimate of the ingredients, so the grocery list, budget and diet filters work.

- **72 dishes are matched** to 65 different recipes on Budget Bytes, RecipeTin Eats or Love & Lemons. Opening one links to that recipe for the instructions.
- **Use the recipe's ingredients:** this saves a copy linked to the site in My recipes and puts it in that meal's place. Its ingredients are labeled "estimated" until you paste in the recipe's own list (the AI prompt helps) or type the real amounts. That copy is for your own use and stays in your browser.
- **Dishes with no close match** are tagged **No site recipe match**. They keep their shopping list and offer a web search for a recipe.
- **In Discover**, "Only dishes with a site recipe" hides the unmatched ones.

The shopping list for a matched dish is an estimate, so amounts and some ingredients can differ from the site's recipe.

## Favorites, cooked meals and photos

- **On each day:** every planned meal has a ♥ Favorite button and a Mark cooked button. Tapping Mark cooked again the same day undoes it.
- **Favorites:** they're listed first in the meal menus with a ♥. Discover has a **Favorites only** filter. Favoriting a linked recipe saves it to My recipes with its link.
- **Photos:** once a meal has been cooked, or if it's a recipe you added yourself, an **Add photo** spot appears. On a phone it opens the camera or photo library. Your own recipes also have a photo area at the top of the recipe editor.
- **Where they show up:** photos appear on the day card, in Discover and in My recipes. **Favorites and recipes you've cooked** in My recipes lists the app's own recipes you've favorited or cooked, with how many times and when.
- **Storage:** photos are shrunk (to 640 px wide) so many fit in browser storage. They're kept in this browser under their own key and included in backups. If storage fills up, the app says so and doesn't save the photo.

## Recipe library

Recipes: the app's own dish shopping lists (with ingredients, no instructions; see above) and 84 linked recipes, with no duplicates by recipe or link. They include 282 dinners, 24 breakfasts, 19 lunches, 10 sides and 8 snacks.

Every meal has at least 5 choices in the weekly menus for each diet setting and common pairs. Numbers are the menu options for breakfast / lunch / dinner:

| Diet setting | Options | Diet setting | Options |
|---|---|---|---|
| None | 24 / 19 / 200 | Vegan + gluten-free | 6 / 7 / 20 |
| Vegetarian | 22 / 14 / 54 | Vegetarian + gluten-free | 12 / 9 / 28 |
| Vegan | 10 / 9 / 34 | Gluten-free + dairy-free | 9 / 10 / 67 |
| Pescatarian | 22 / 16 / 91 | Vegetarian + dairy-free | 12 / 10 / 37 |
| Gluten-free | 13 / 12 / 108 | Pescatarian + gluten-free | 12 / 10 / 48 |
| Dairy-free | 13 / 13 / 119 | Pescatarian + dairy-free | 12 / 12 / 59 |

The same holds when any single food group is set to "Avoid completely" (eggs, dairy, gluten, nuts, soy, legumes, onions, tomatoes or any meat or seafood). In Discover, each meal type (breakfast, lunch, dinner, side, snack) has at least 5 recipes for every diet. Gluten-free breakfasts use corn tortillas, potatoes, eggs, rice and certified gluten-free oats, because regular oats are treated as containing gluten.

Very narrow combinations can still come up short, such as Indian + beans, or three diets at once with a cuisine. Sides and snacks can be browsed and saved but not yet planned on a day.

Dinner coverage by cuisine:

Every cuisine has at least 5 dinners for each of chicken, beef, pork and seafood, and at least 5 for each diet (vegetarian, vegan, gluten-free and dairy-free). Counts are of original and linked recipes together:

| Dinners | Chicken | Beef | Pork | Seafood | Meatless | Vegetarian | Vegan | Gluten-free | Dairy-free |
|---|---|---|---|---|---|---|---|---|---|
| American & Southern | 8 | 7 | 7 | 9 | 12 | 12 | 7 | 14 | 14 |
| Mexican | 27 | 11 | 7 | 8 | 19 | 16 | 7 | 28 | 17 |
| Italian | 6 | 6 | 6 | 7 | 11 | 11 | 6 | 5 | 10 |
| Asian | 9 | 7 | 6 | 7 | 7 | 7 | 5 | 6 | 29 |
| Indian | 7 | 5 | 5 | 5 | 13 | 12 | 10 | 26 | 17 |
| Mediterranean | 7 | 6 | 5 | 5 | 11 | 9 | 5 | 14 | 14 |
| Other | 5 | 5 | 5 | 5 | 6 | 5 | 5 | 15 | 17 |

**Mexican dinners: 72** (39 original, 33 linked). By protein: chicken 27 (13 original, 14 linked), beef 11, pork 7, seafood 8. Vegetarian: 16 (11 original, 5 linked), of which 7 are vegan. Three meatless linked recipes aren't counted as vegetarian because their sources don't label them that way. Chicken enchiladas appear 3 times (this app's own, Budget Bytes and RecipeTin Eats) and beef enchiladas twice. These are different recipes, but if you count by dish name there are 69 different Mexican dinners.

How recipes are classified:

- **Main protein:** for recipes with ingredients, this is the first protein among the main ingredients. If no main ingredient is a protein, it's the strongest protein that isn't only mixed in, so egg in pancake batter doesn't count but sausage on the side does. For linked recipes, it's the protein shown on the source's recipe card.
- **Diet:** for recipes with ingredients, this is worked out from the ingredients. For linked recipes, a diet label appears only where the source states it. When you set a diet, linked recipes the source doesn't label that way are left out of your meal menus.
- **Time and method:** original recipes show the app's own estimate ("about 35 min"). Linked recipes show the times on the source's recipe card.

The 61 linked recipes added in December 2026 were each checked on the source's recipe card: servings, prep and cook time, and main protein. That check caught two cases where the title alone would have misled: Egg Roll in a Bowl uses turkey, and the Doner Kebab uses beef. One recipe (Tajín Shrimp Tacos) lists no servings or times, so the app says so.

Linked recipes don't include the source's ingredient list or instructions, because the sites ask that these not be republished. Instead, each shows the main ingredients named in its title, so it can match your grocery list and avoid lists. Use **Add ingredients** to put one on your grocery list.

New ingredients added for these recipes include corn tortillas, salsa, enchilada sauce, peppers, pork, tilapia, gluten-free oats, hash browns and others, 48 in all. Deli ham and bacon were added later. All of their starting prices are typical discount-grocer estimates that weren't checked at a store, and they show as Estimated until you or an AI check them.

## Recipe discovery and outside sources

Tap **Discover recipes** (in the week section and above My recipes) to browse three kinds of recipes:

| Type | What it is | What the app stores |
|---|---|---|
| **App list** | The app's shopping list for a dish, linked to a matching site recipe where one exists | Its own estimated ingredients, no instructions |
| **Linked** (↗) | Recipes on Budget Bytes, RecipeTin Eats or Love & Lemons | Title, source name, link, and the app's own labels (meal, cuisine, main protein, cooking method). Prep and cook time and servings only where the site lists them. Diet labels only where the site states them. **No ingredients, instructions, descriptions or photos.** |
| **Imported** (★) | Recipes you add yourself | What you enter, saved only in your browser |

Filters cover meal (breakfast, lunch, dinner, sides, snacks), cuisine, main protein, total time, cooking method, diet, recipe type or source, and ingredient or keyword. "Best match" sorts recipes that use items already on this week's list, or ones you've marked "Have it", to the top.

Every linked recipe has a **View Original Recipe** button and its source name. Both stay with it in My recipes and on the day it's planned for. A linked recipe can go in the plan right away. Its ingredients aren't on the grocery list until you add them through **Add ingredients**, where you type them while reading the original or paste a RECIPE block from any AI. Instructions are never kept for linked recipes; the editor hides that field. Opening the instructions always needs internet.

Simply Recipes and Serious Eats appear only as search buttons. They block automated readers, so no pages from them were checked or listed.

### What was checked (December 2026)

| Source | robots.txt / API / feed | Policy | How the app uses it |
|---|---|---|---|
| Budget Bytes | Blocks AI training crawlers; no public API | Permission needed to use recipes or photos on other sites | Links and our own labels |
| RecipeTin Eats | No public API | One photo with a link back is allowed; sharing ingredients or directions is not; no commercial use | Links and our own labels, no photo |
| Love & Lemons | Open; has its own app for ChatGPT and Claude | That app's terms don't allow republishing | Links and our own labels |
| Simply Recipes | Blocks automated access (People Inc.) | Not reviewed (blocked) | Search link only |
| Serious Eats | Blocks automated access (People Inc.) | Not reviewed (blocked) | Search link only |

None of these sites offer a free API that a static web page can call. Their RSS feeds can't be read from a GitHub Pages site because browsers block reading other sites' pages (CORS); a server or proxy would be needed for that, which adds hosting work and isn't included. So the catalog is a fixed list bundled in the app, and new linked recipes are found through the search buttons. Bare ingredient lists are generally not protected by US copyright, but these sites' own terms still ask people not to republish them. That's why the app doesn't ship them, and leaves adding them to each user for their own planning.

## Tests run on this version

Run in a headless Chromium browser with no Claude features available. 122 of 122 checks passed, plus 43 navigation checks, 40 welcome-popup checks 42 checks for recipe picking, stores and shopping views, and 42 checks for update notices:

- Exporting a backup, changing data, re-importing with confirmation, and undoing the restore.
- Rejecting malformed JSON, JSON from another app, a backup with a damaged meal plan, and a backup from a newer version, each with data left untouched.
- Reading an incomplete RECIPE block: blank servings stay blank, missing quantities aren't invented, cups of cheese aren't converted to ounces, 16 oz of beef becomes 1 lb, saving is blocked without servings and needs "Save anyway" for warnings, and unfinished ingredients stay off the list.
- Reviewing an incomplete PRICES reply: unknown items and bad prices rejected, missing sources saved as estimates, old dates flagged, nothing saved before import, nothing auto-verified.
- Package sizes: a 32 oz bag at $6.95 beats a 16 oz bag at $3.65 on unit price, and the store total buys one 32 oz bag.
- A 30-day-old price shows "checked 30 days ago" in the list, the totals and the store comparison.
- Older saved data (recipes, meal plan, stores, prices) loads unchanged after the upgrade.
- The budget planner, price request and recipe import all work without Claude.
- **Discovery:** 14 new checks. Discover opens with all sources, and the three recipe types are labeled. Every View Original Recipe link opens the source in a new tab. Protein, diet, time and source filters work, and there are search buttons for all five sites. Adding a linked recipe to Saturday saves its link and source but no instructions, ingredients or images. Its day card keeps "From RecipeTin Eats" and the original link. The editor hides steps for linked recipes. Pasted ingredients are merged in, the link is kept, and pasted steps are dropped.
- **Cuts and lunchbox snacks:** 10 checks. Drumsticks are their own ingredient. Bone-in chops stay apart from boneless. Swaps are off until you tick them. A ticked swap covers chicken breasts with the bone accounted for, and the cooking note appears on the day. Capri Sun counts as juice boxes. Juice boxes go into lunchboxes from what you have. Picking fruit snacks adds them to the list. An unknown snack can become a lunchbox item.
- **Favorites, cooked and photos:** 8 checks. Mark cooked counts and asks for a photo. The photo is saved small and shows on the day. A favorite gets a ♥ in the menu. My recipes lists favorites and cooked recipes. The Discover favorites filter works. Favoriting a linked recipe saves it. The editor has a photo area. Backups include photos and favorites.
- **This week and recipes:** 13 checks. Setting the plan locks the menus, and Change plan unlocks them. An unmatched dish shows its shopping list and the no-match tag, with no app-written steps. A matched dish opens the Budget Bytes recipe. "Use the recipe's ingredients" puts a linked copy in the plan, labeled estimated. Servings can be changed. A linked recipe opens its source. Ticked and "bought everything" items move into What I already have. Marking a meal cooked uses up its ingredients without putting them back on the list, and undo restores them. Discover can show only dishes with a site recipe.
- **Recipe files:** 6 checks. A text file and a Word file are both read: name, servings and ingredients. Cups of cheese aren't guessed as ounces. Old .doc files get a clear message. Pasted plain text is read without an AI. The upload tab shows without Claude.
- **Library coverage:** 3 checks through the Discover filters. Mexican dinners number at least 20, with at least 10 chicken. Every cuisine has 5+ dinners for chicken, beef, pork and each diet. Protein is worked out from ingredients (for example, sausage in Breakfast for dinner).
- **Diet coverage:** 2 checks. Every diet, 6 diet pairs and each avoided food group leave 5+ breakfasts, lunches and dinners in the menus. Discover has 5+ of each meal type per diet, and gluten-free breakfast and lunch were 1 each before.
- **What I already have:** 16 checks. Typed "thick sliced pork chops, 4 pack" reads as about 2 lb, marked as an estimate, and keeps your wording. "Thin sliced porkchops, 8 pack" becomes a separate entry that also counts toward pork chops. "Honey ham, 8 oz pack" counts as deli ham. Anything unmatched is kept as a note. A suggested recipe goes into the plan and comes off the list. A partial amount buys only the rest. 24 oz of chicken converts to 1.5 lb. The planner uses what you have. The Discover filter works. "Cooked this week" subtracts what was used. The section keeps its padding on desktop and phone.

- **Navigation and shared data:** 43 checks. Each of the six sections shows on its own with its tab marked current. Back, refresh and an unknown address all behave. Switching doesn't reload the page, and the keyboard works. Adults changed in Settings show on Recipes, the budget set on Recipes matches Settings, a diet set in Settings appears on Recipes, Meal plan shows no planning controls but keeps Open recipe and Mark cooked, Home all day, dinner guests and Cooking on Recipes are saved, Set and Change plan work from the top and bottom of Recipes and show on Meal plan, a meal swapped or removed on Recipes matches Meal plan and the counts, and cooked on Recipes shows on Meal plan. Food added to What I already have comes off the list. Import opens from the library, and Cancel and Escape return. On a 375-px phone the bar sits at the bottom with six tappable tabs and no sideways scrolling.

- **Welcome popup:** 40 checks.
  - **Computer:** it opens on the first visit, dimmed and centered, with the video and all the text. It doesn't autoplay, and the video has captions. Focus moves into it, and the expand button makes it larger. Escape, ✕ and Start planning close it and stop the video, and you're returned to the same screen.
  - **Later visits:** after closing, it stays closed, and the info button reopens it from every section without changing that. A separate browser profile sees it on its own first visit. An existing user sees it once with their data intact.
  - **Reduced motion:** the opening animation is skipped.
  - **Phone:** it opens full screen with a large Close button and loads the vertical video, sized to fit the screen with the text below. Playing doesn't ask for full screen or sideways. Turned sideways, the video fills the height.

- **Recipe picking, stores and shopping views:** 42 checks.
  - **Picker:** every meal has a search box. Typing filters as you go, with the match highlighted. Your recipe in a cuisine you didn't pick is still offered, with the reason. Enter picks it, and it shows on Meal plan too. Library recipes are offered and saved when picked. Arrow keys and Escape work, "no match" offers Import, and the boxes lock while the plan is set.
  - **Library:** Add explains Change plan when the plan is set, otherwise it confirms where the recipe went.
  - **Store finder:** it asks for a ZIP first and copies the request. The pasted reply becomes a review list, and nothing is added until you choose. Addresses, ways to shop and fees are kept, and duplicates are blocked.
  - **"Cheapest" tags:** same price, one store only, and no prices are each explained.
  - **Plans:** all three group by store. Most efficient costs no more than one store and matches Cheapest by item when extra stops are worth $0. Copy list and typed prices follow the plan. The single-store and Estimates views still work.
  - **Phone:** the suggestion list fits the screen.
- **Update notices:** 42 checks, run on a local web server with `notices.json` swapped for each case, so the app files never changed:
  - A brand-new browser sees the welcome only, and nothing pops up after closing it. On reopening, the welcome doesn't return.
  - A returning visitor sees an active warning, with the date and time filled in, and "Export a backup" downloads a file.
  - After closing, a banner keeps the warning reachable, and "Details" and Escape both work. The popup doesn't repeat, and the banner can be hidden.
  - Settings lists the warning and past updates.
  - Editing `notices.json` alone publishes a new warning. Setting it off removes it, and so does the expiry date or reaching `endsWithVersion`. `showFrom` makes it wait.
  - `?notice-preview` shows a switched-off warning, marked Preview, without marking it seen.
  - After a version change, patch notes appear with New, Improved and Fixed. Onboarding isn't reset, saved data is unchanged, and a copy from before the update is kept and offered.
  - Dismissed notes don't return. Someone who missed several releases sees all of them, newest first.
  - When a warning and patch notes are both due, the warning comes first and the notes follow, one at a time.
  - If `notices.json` is unreachable, missing or broken, the app works, patch notes still show, and nothing errors. A copy opened from a file skips the check.
  - Unreadable saved data is set aside, not lost.
  - On a phone, both popups fill the screen and close back to the same section.
  - Saved data and the welcome setting survive closing and reopening the browser. pages opened straight from a file in the test browser occasionally start with empty storage after a reload. The same steps over a web server, which is how GitHub Pages serves the app, kept the data every time.

## Limitations

- Linked recipes are a fixed list of 84 that ships with the app. Finding more uses web search; the app can't fetch new ones by itself.
- Linked recipe links can break if a site moves a page. Sides and snacks can be saved but not yet planned on a day.
- **No automatic price lookups.** Browsers don't let a web page read other websites (CORS), and grocery sites block automated access. Prices come from you or from an AI you run yourself. Automatic lookups would need a server and usually a paid data service; none is included.
- **The app can't check an AI's sources.** It can't open links, so "AI-researched" means an AI said so and gave a link. Only you can mark a price Verified.
- **No sync across devices** without a backup file. Real sync would need an account and a server.
- **Unit conversion is limited** to weight, volume and counts. Converting between them (cups of shredded cheese to ounces) depends on the food, so it's flagged for you instead.
- **Product matching is a simple word check.** It can miss differences in brand, quality or organic versus regular. Read the product names in the review.
- **Location isn't used** for store suggestions. Add stores by name; store ideas by ZIP are only available inside Claude.
- **Downloads may be blocked** inside some AI canvases and app previews. Copy backup text works everywhere.
- **Starting prices** come from one Aldi in Birmingham, AL, in December 2026, scaled by the "Where you usually shop" setting. They are estimates, not current local prices.
