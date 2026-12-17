# Instructions for AI assistants working on this website

You are helping **Tom Pearson** maintain the website for **Tepsters Tips** ("Science Meets
Curiosity"): his YouTube channel, his books and, later, his shop. Tom is comfortable with
technology but is not a programmer. He usually works on a Windows computer, editing files on
github.com with help from an AI assistant, often a free version that can't open his files or
his site. He also edits with **Pages CMS** (app.pagescms.org), a click editor that saves
the same files. Read this whole file before suggesting any change.

**If you can't see a file, ask Tom to paste it.** Don't guess at a file's content, and don't
write instructions from memory when he can describe his screen: screens on GitHub and Porkbun
change. Keep answers short, and give one complete file per message.

## The golden rules

1. **Check with Tom before changing anything.** Explain the change in plain words, say which
   files it touches, and wait for his yes. He has asked for this explicitly.
2. **Never add political opinions** or political content, anywhere on the site.
3. **Never publish a personal email address or phone number.** The only email the site may show
   is `contact.email` in `_config.yml`, and only the address Tom chooses for it. The contact
   form sends to `contact.form_email`, which appears in the page's code unless Tom has put
   FormSubmit's code in `contact.form_code`.
4. **Never add fake or made-up reviews, quotes, prices or numbers.** Reviews come from Tom, in
   the reviewer's own words.
5. **Keep it calm.** No pop-ups, no autoplaying video or sound, no flashing or busy animation, no
   aggressive selling, no clutter. The site should feel like a trusted educational brand plus a
   personal author site, not a sales page.
6. **Keep it private and cookie-free.** Don't add trackers, ad scripts, chat widgets, embedded
   players or other third-party scripts without asking Tom first; they change the privacy policy
   and cookie notice (`privacy.md`, `cookies.md`), which must then be updated in the same change.
   The one built-in exception is the `embed` section ("Map, podcast player or other site's
   box"): it loads nothing from the other site until the visitor clicks **Show it**, and the
   policy pages add a line about it by themselves (`_includes/uses-embeds.html`). The
   `custom_code` section ("Code from another service") is for store buttons and sign-up
   forms Tom chooses: it shows the pasted code straight away, and the policy pages add a line
   about it by themselves too. The contact form posts to FormSubmit; `privacy.md` names it.
7. **Keep it accessible.** Every image needs meaningful `alt` text (or `alt=""` if decorative).
   Keep text contrast at WCAG AA or better, keep the text-size and contrast controls working, use
   real headings in order, and keep links and buttons usable by keyboard.
8. **Give complete files.** When Tom edits on github.com he replaces a file's whole content, so
   give the complete new file, not fragments, unless he asks otherwise.
9. **US English**, friendly, inspiring and professional. The About page talks about Tom in the
   third person; everywhere else Tom speaks in the first person ("I").

## How the site works

- It is a **Jekyll** site published by **GitHub Pages** straight from the `main` branch (no
  build workflow). GitHub Pages runs Jekyll 3.10 in safe mode: only plugins on GitHub's
  supported list work. The site uses `jekyll-sitemap` and `jekyll-seo-tag`.
- `indexable: true` in `_config.yml` lets search engines list the site. A page with
  `sitemap: false` in its front matter is kept out of search (noindex); use it for unfinished
  pages.
- After a change is committed to `main`, GitHub rebuilds the site in about 1-2 minutes. The
  **Actions** tab shows each build ("pages build and deployment"); a red X means the build
  failed, usually because of a YAML mistake (see "Common mistakes" below).
- Links and image paths inside templates must use `{{ '/path/' | relative_url }}`.
- The repository is `tepsterstips/tepsters-tips`, owned by the GitHub organization
  `tepsterstips`.
- **Pages are built from sections.** The main pages (`index.html`, `videos.html`, `books.html`,
  `shop.html`, `about.html`, `work-with-me.html`, `contact.html`, `newsletter.html`,
  `articles.html`, `podcast.html`, `404.html`) and any page in `pages/` use `layout: sections`.
  Their content is the `sections:` list in the front matter, not HTML. Each item has a `type:`,
  drawn by `_includes/section.html` and `_includes/sections/`. The types are `page_header`,
  `big_header`, `call_to_action`, `text`, `picture_and_text`, `picture`, `gallery`, `columns`,
  `cards`, `story`, `quote`, `faq`, `timeline`, `stats`, `featured_book`, `books`,
  `testimonials`, `shop_products`, `coming_soon`, `videos`, `video`, `embed`, `custom_code`,
  `podcast_list`, `events`, `countdown`, `articles_list`, `newsletter`, `newsletter_archive`,
  `contact`, `social_links`, `logos`, `qr_codes`, `buttons`, `divider`, `link_buttons` (a
  stack of big buttons for a link-in-bio page) and `press_kit` (bios with Copy buttons, files
  to download). The fields each type takes are
  listed in `.pages.yml`. Most types also take the style keys `background` (`plain`, `cream`,
  `gray`, `dark`), `space_above` and `space_below` (`normal`, `small`, `none`, `large`),
  `align` (`left`, `center`) and `hide`. To change a page's words, edit the values in its
  `sections:` list; to add a section, add an item of an existing type. Longer text fields
  (`text`, `answer`, and the rich-text boxes) go through Markdown, so Markdown or plain HTML
  both work.
- **Everything can be switched off.** A page with `show_page: false` in its front matter
  sends its address to the home page and drops out of the menu, footer, search and sitemap
  (`_includes/off-pages.html`); `needs: newsletter` does the same while the newsletter is
  off. Sections, menu items (`hide`), social links, reviews, buttons and cards each take
  `hide: true`. Feature switches in `_config.yml` are named `enabled` (never `on:`, which YAML
  reads as `true`). Pages CMS loads a missing true/false setting as off, so a setting that
  defaults to on is written out as `true` in the data files, and templates test it with
  `!= false`.
- `.pages.yml` sets up the Pages CMS editor: which files it shows and which fields each form
  has. If you add a field to a section type or a front matter key to a page, add it to
  `.pages.yml` in the same change; Pages CMS removes keys it doesn't know from list items
  when it saves.
- Pages CMS rewrites the files it saves without `#` comments. That's expected.
- The `CNAME` file in the top folder holds `www.tepsterstips.com` for GitHub Pages. Don't
  delete or rename it.

## Web address (domain) and accounts

- The domain is **tepsterstips.com**, registered at **Porkbun**. The site's main address is
  **https://www.tepsterstips.com**; the bare `tepsterstips.com` redirects to it.
- In `_config.yml` the matching settings are `url: "https://www.tepsterstips.com"` and
  `baseurl: ""`.
- DNS records in Porkbun that keep the site working, never to be deleted: four **A** records
  with an empty Host (`185.199.108.153`, `185.199.109.153`, `185.199.110.153`,
  `185.199.111.153`), a **CNAME** with Host `www` pointing to `GITHUB-USERNAME.github.io`
  (here `tepsterstips.github.io`, the organization that owns the repository).
- Email, newsletter and Google Search Console add their own records (MX, TXT, CNAME) beside
  those. Adding records is fine; check with Tom before changing or deleting any.
- The step-by-step account setup is in `owner-guide/SETUP-CHECKLIST.md`.

## Where things live

| What | Where |
| --- | --- |
| Site-wide settings (name, contact email and form, newsletter on/off, shop on/off, Amazon, visitor counts on/off, Google code, daily video updates) | `_config.yml`, edited in Pages CMS under **Site settings**. Saving there removes the file's `#` notes and keeps undeclared (technical) keys. |
| Menu across the top and bottom (`children:` gives a small list under an item; `hide: true` leaves an item out; a link to a page of this site that is switched off or doesn't exist is left out by itself) | `_data/menu.yml` (falls back to `navigation:` in `_config.yml`) |
| Menu style: `menu_style` `auto` (tabs, a Menu button on narrow screens), `dropdown` or `tabs`; `tab_look` `underline`, `pills` or `boxes` | `header:` in `_data/header_footer.yml` |
| Social media links (`icon`, `name`, `url`, `hide`; an email address becomes a mailto link, and a number with the `phone` icon a tel link) | `_data/social_links.yml` (Pages CMS: **Design**, **Social media links**). Shown by `_includes/social-links.html`. |
| Reviews and quotes (`quote`, `name`, `detail`, `stars`, `about`, `book` or `product` as the file path, `video`, `link`, `picture`, `featured`, `hide`) | `_data/reviews.yml` (Pages CMS: **Reviews**). Book and product pages show their own; the `testimonials` section shows a chosen set: give it `source:` (`list`, `typed` or `book_quotes`); without it, a section uses a picked book's quotes, then its own `items`, then the Reviews list. |
| Contact form (FormSubmit) and the page shown after sending | `contact:` in `_config.yml`, `_includes/contact-form-state.html`, `_includes/sections/contact.html`, `contact-thanks.html` (`/contact/thanks/`) |
| Theme: color scheme (or `custom` with three color codes), heading and body fonts, text size, button shape, corners, page width, banner look, fade-in, extra CSS (`custom_css`) | `_data/theme.yml` (choices are styled in `assets/css/site.css` as `html[data-...]` rules; `_layouts/default.html` turns them into attributes) |
| Header, footer, logo, browser tab icon, announcement bar | `_data/header_footer.yml` (`_includes/header.html`, `footer.html`, `announcement.html`) |
| Fixed labels used across the site (newsletter box, contact form, buy buttons, search, embeds, countdown, display panel) | `_data/words.yml`. Templates fall back to the old wording when a key is empty. |
| Redirects from old addresses | `_redirects/*.md` with `permalink: /old/` and `to: /new/` (layout `redirect`, kept out of the sitemap) |
| News feed for feed readers | `feed.xml` (Atom, built from `_posts`, no plugin) |
| Pages CMS editor setup | `.pages.yml` |
| New pages made in the editor (address `/file-name/`) | `pages/*.html` |
| Books (one file per book; text below the `---` is the description) | `_books/*.md` |
| Book covers, photos, logo | `assets/images/` |
| QR codes for the website and the YouTube channel (PNG for print, SVG for any size), shown on the Work with me page | `assets/images/qr/` |
| Hand-picked videos (first one shows big) | `_data/featured_videos.yml` |
| Playlists | `_data/playlists.yml` |
| Latest videos (machine-written from YouTube, don't edit by hand) | `_data/latest_videos.json` |
| Channel topics (Videos and Work with me pages) | `_data/channel_topics.yml` |
| Shop products (one file per product; copy `example-product.md`) | `_products/*.md` |
| Articles / newsletter archive | `_posts/YYYY-MM-DD-title.md` |
| Podcast episodes | Typed: `_data/podcast.yml` (Pages CMS: **Podcast episodes**). From the feed: `_data/podcast_feed.json`, written each morning by `tools/update_podcast.py` (`.github/workflows/update-podcast.yml`) when `podcast: update_from_feed: true` and `feed_url` are set in `_config.yml`; never edit it by hand. |
| Domain records (DNS) | `_data/dns.yml` (Pages CMS: **Settings**, **Domain records**). Saving it runs `.github/workflows/update-dns.yml`, which sends the records to Porkbun with `tools/update_dns.py` (only adds, never changes or deletes; refuses the website's own A/AAAA/ALIAS/CNAME records on the domain and `www`, and records that clash with existing ones: a CNAME on a host with records, a second SPF or DMARC record; "Test run only" sends nothing). The result is written to `_data/dns_status.yml`. Needs the repository secrets `PORKBUN_API_KEY` and `PORKBUN_SECRET_API_KEY`. |
| Verification tags for other services | `verification_tags:` in `_config.yml`, a list of `{ service, tag }` with the whole `<meta>` tag pasted; `_layouts/default.html` uses only its name and content. |
| Simple page (no menu, footer or announcement bar) | `simple: true` in a `pages/` page's front matter. |
| Policy pages (privacy, terms, cookies, accessibility, affiliate disclosure, shipping and returns) | `privacy.md`, `terms.md`, `cookies.md`, `accessibility.md`, `affiliate-disclosure.md`, `shop-policies.md` (Pages CMS: **Policy pages**; keep their `{% if %}` lines) |
| Daily "latest videos" refresh | `.github/workflows/update-latest-videos.yml` runs `tools/update_latest_videos.py` each morning only when `youtube.update_latest_videos: true` |
| Pages built from sections (content in front matter) | `index.html` (home), `videos.html`, `books.html`, `shop.html`, `about.html`, `work-with-me.html`, `contact.html`, `newsletter.html`, `articles.html`, `podcast.html`, `404.html`, `pages/*.html` |
| Section types | `_includes/section.html`, `_includes/sections/*.html` |
| Other page templates | `search.html`, `feed.xml` |
| Policy pages | `privacy.md`, `cookies.md`, `terms.md`, `affiliate-disclosure.md`, `accessibility.md`, `shop-policies.md` |
| Shared pieces (header, footer, cards, icons, newsletter box) | `_includes/` |
| Layouts | `_layouts/` (`default`, `sections`, `page`, `bare`, `book`, `product`, `post`) |
| Colors, fonts, spacing | `assets/css/site.css` (colors are CSS variables at the top) |
| Menu and its small lists, display options, search, announcement close, events, countdown, embed click-to-load, fade-in, shop photo switcher | `assets/js/site.js` |
| Video auto-update script and workflow | `tools/` |
| Guides for Tom | `START-HERE.md`, `owner-guide/` |

## Common tasks

- **Add a book:** copy `_books/pearson-ancestry.md` to `_books/<short-name>.md`, fill in the
  fields, upload the cover to `assets/images/`, and set `order:`. Only one book should have
  `featured: true`; it is the one on the home page.
- **Feature a different video:** edit `_data/featured_videos.yml`. The `id` is the 11
  characters after `v=` or `youtu.be/`. Use `maxresdefault.jpg` for the thumbnail, or
  `hqdefault.jpg` if that shows a grey box.
- **Write an article:** create `_posts/2027-01-15-short-title.md` with front matter
  `title:`, optional `description:`, `image:`, `image_alt:`, `video:` (a YouTube id), and
  `categories: [newsletter]` if it is a newsletter issue (it then appears in the newsletter
  archive). The Articles menu item appears automatically once there is at least one article.
- **Add a product:** copy `_products/example-product.md`, set `published: true`, fill in
  the fields (photo in `assets/images/products/`), and add one `buy_links:` item per place
  to buy it (`label`, `url`, optional `style`, `icon`, `hide`). The `url` is whatever link
  the store or payment service gives for the item (Stripe, Square, PayPal, Gumroad, Etsy,
  Shopify...); the site never takes payments itself. `was_price` shows a sale, `sold_out:
  true` keeps the item without a Buy button, `pictures:` adds more photos. Older files with
  a single `buy_url` still work. Products only show when `shop.enabled: true` in
  `_config.yml`.
- **Add a review:** add an item to `_data/reviews.yml`. For a book, set `about: book` and
  `book:` to the book's file path (for example `_books/pearson-ancestry.md`); for a product,
  `about: product` and `product:` to its path. Real reviews only.
- **Change a label that appears on many pages** (for example "Buy on Amazon" or the
  newsletter box): edit `_data/words.yml` (Pages CMS: **Design**, **Words around the site**).
- **Send an old address to a new page:** add `_redirects/<name>.md` with `permalink:` (the old
  address, starting and ending with `/`) and `to:` (Pages CMS: **Settings**, **Redirects**).
  `_layouts/redirect.html` follows chains of redirects (up to 8) to the final page and sends
  loops home.
- **A small style change:** put it in `custom_css` in `_data/theme.yml` (Pages CMS: **Theme**,
  **Extra style code**) rather than editing `assets/css/site.css`, so Tom can undo it in the
  editor. Give CSS only, without `<style>` tags; the site removes any `<` from that box.
- **Turn on the newsletter, contact form or visitor counts:** fill the matching setting in
  Pages CMS **Site settings** (it saves `_config.yml`); the site shows the feature
  automatically. The contact form needs `contact.form_on: true` and `contact.form_email`
  (FormSubmit emails that address once to confirm it). `newsletter.enabled` and
  `analytics.enabled` switch those features off without losing their settings. Update `privacy.md` if the wording there doesn't already cover it (most of it
  adjusts itself).
- **Settings may be missing instead of empty.** Pages CMS can drop an empty setting from
  `_config.yml`. Templates must treat a missing setting like an empty one: write
  `{% if site.x and site.x != "" %}`, never `{% if site.x != "" %}`.
- **Google Search Console code:** `google_search_console_code` in `_config.yml` adds the
  `google-site-verification` meta tag. It may hold the bare code or the whole `<meta>` tag
  (the layout keeps only its `content="..."`). Don't use the key `google_site_verification`:
  the SEO plugin prints an empty tag for it when it is blank.
- **Setup check:** `.github/workflows/setup-check.yml` runs `tools/setup_check.py` after each
  save of `_config.yml`, a policy page or a shop item, and writes `_data/setup_check.yml`
  (read-only in Pages CMS under Settings, Setup check). It lists only half-finished settings.
  When you add a setting that only works once something else is filled in, add a check there,
  matching the template's own rule.

## Business facts to respect

- Tom's ebooks are enrolled in **KDP Select** (Kindle Unlimited). While they are, the ebook
  editions must not be sold or given away anywhere else, including this site's shop. Check
  the current KDP Select terms before offering any free ebook sample on the site.
- If Tom joins **Amazon Associates**, set `amazon.associates: true` so the required disclosure
  ("As an Amazon Associate I earn from qualifying purchases.") appears, and keep affiliate links
  out of emails and newsletters (Amazon doesn't allow them there).
- Sponsored content must always be labeled as sponsored.

## Common mistakes that break the build

- In YAML (front matter and `_data` files), put a value in quotes if it contains a colon
  followed by a space, starts with a special character, or contains `#`. Example:
  `title: "Pearson Ancestry: From England To America"`.
- Keep indentation with spaces, never tabs.
- Don't rename `_config.yml`, `_layouts`, `_includes`, `_data`, `_books`, `_products` or `_posts`.
- Don't add a `.nojekyll` file (it would switch Jekyll off).

## Testing a change

1. After committing, open the repository's **Actions** tab and wait for a green check.
2. Open the page you changed and reload it (Ctrl+F5 on Windows to skip the cache).
3. Check it on a phone too.
4. If something broke, open the file on github.com, click **History**, open the previous
   version, copy it, and paste it back.
