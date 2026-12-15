# Setup checklist

Things only you can set up, because they are accounts in your own name. Do them in order. Each
step says roughly how long it takes. Prices and plans change, so check each company's current
pricing page before you sign up.

Keep a list of every account you create (website, username, what it's for) somewhere safe, such
as a password manager.

---

## 1. Turn on two-step sign-in for your main email (10 minutes)

Before creating new accounts, protect the email that controls them.

- **Gmail:** go to myaccount.google.com, click **Security**, then **2-Step Verification**, and
  follow the steps. An authenticator app or your phone is fine.

## 2. Create your GitHub account (10 minutes)

1. Go to **github.com/signup** and sign up with your email. Pick a username you're happy to keep
   (for example `tompearson` or `tepsterstips`); it will appear in the website's temporary
   address.
2. Confirm your email.
3. Turn on two-step sign-in: click your picture (top right), **Settings**, **Password and
   authentication**, then **Enable two-factor authentication**. Save the recovery codes it gives
   you somewhere safe.

The free plan is all you need.

## 3. Move the website into your account (10 minutes)

1. Send your GitHub username to the person who built the site (GitHub user `smpearson`).
2. They transfer the repository to you (on GitHub: **Settings**, then **Transfer ownership**).
3. You'll get an email from GitHub. Click the link to accept.
4. On github.com, open the repository **tepsters-tips**, then **Settings**, then **Pages**.
   Check that **Source** says *Deploy from a branch* and the branch is **main** with **/ (root)**.
   Click **Save** if you had to change anything.
5. Your temporary address becomes `https://YOUR-USERNAME.github.io/tepsters-tips/`. Open
   `_config.yml`, click the pencil icon, and change the `url:` line to
   `url: "https://YOUR-USERNAME.github.io"`. Click **Commit changes**.

## 4. Decide on your web address (5 minutes)

Your survey ideas were **tepsterstips.com**, **tepster.com** and **tompearson.com**, and your
business card says **www.tomtepster.com**. Pick one main address. Check which are still
available on any domain company's website. If a short one is taken, the matching name of your
channel (tepsterstips.com) is a strong choice because it's what viewers will search for.

If your business card uses a different address than the one you choose, buy that one too and
forward it to the main one (most domain companies offer free forwarding).

## 5. Buy the web address (15 minutes)

Use a well-known domain company (for example Cloudflare, Porkbun, Namecheap or Squarespace
Domains). When buying:

- Choose **1 year** or more, and turn on **auto-renew** so it never lapses.
- Make sure **WHOIS privacy** (hiding your home address from public lookups) is on. Most include
  it free.
- You don't need any add-ons (website builders, hosting, SSL certificates). GitHub provides the
  hosting and the secure padlock for free.

## 6. Connect the web address to the site (20 minutes, then up to a day of waiting)

Example below uses `tepsterstips.com`; use your own.

**On GitHub, first verify you own the address** (protects it from being misused):

1. Click your picture, **Settings**, **Pages** (in the left list, under *Code, planning, and
   automation*), then **Add a domain**.
2. Type `tepsterstips.com` and click **Add domain**. GitHub shows a **TXT record**. Keep this page
   open.

**At your domain company, open the DNS settings** for your address and add:

| Type | Name / Host | Value |
| --- | --- | --- |
| TXT | (the name GitHub showed, starting `_github-pages-challenge-`) | (the value GitHub showed) |
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |
| CNAME | `www` | `YOUR-USERNAME.github.io` |

Delete any existing "parking" A or CNAME records the company added for `@` or `www`.

**Back on GitHub:**

1. On the verify page, click **Verify** (if it fails, wait an hour and try again).
2. Open the **tepsters-tips** repository, **Settings**, **Pages**. Under **Custom domain** type
   `www.tepsterstips.com` and click **Save**.
3. When the check turns green (can take up to a day), tick **Enforce HTTPS**.
4. Edit `_config.yml`: set `url: "https://www.tepsterstips.com"` and `baseurl: ""`. Commit.

## 7. Email at your web address (30 minutes)

You asked for a full, separate inbox (like `hello@tepsterstips.com`). Options:

- **Google Workspace** or **Microsoft 365**: full mailbox, monthly fee per user. Easy if you like
  Gmail or Outlook.
- **Zoho Mail**: has offered a free plan for one domain; check the current terms.
- **Free forwarding** from your domain company: no separate inbox (mail arrives in your Gmail),
  but no cost. You can upgrade later.

Each service shows the DNS records to add (usually **MX** and **TXT** records), in the same DNS
page as step 6. Then put the address in `_config.yml` under `contact:` → `email:`. It will appear
on the Contact page and in the footer.

## 8. Newsletter (30 minutes)

Pick a service with a free starter plan, for example **Buttondown**, **MailerLite** or **Kit**.
Then either:

- copy the link to its **hosted sign-up page** into `_config.yml` → `newsletter:` → `signup_url:`,
  **or**
- copy the address its **embedded form** posts to (in the form's HTML it's the `action="..."`
  part) into `newsletter:` → `form_action:`, and set `email_field:` to the name of its email box.

The sign-up boxes across the site switch on by themselves. US law (CAN-SPAM) requires a postal
address in marketing emails; a P.O. box is fine.

When you send an issue, you can also post it on the site as an article with
`categories: [newsletter]` so it shows in the archive (see HOW-TO-UPDATE.md).

## 9. Keep "latest videos" updating by itself (3 minutes)

The site already shows your latest videos as of the day it was built. To refresh them every day
automatically:

1. Open the repository on github.com, click **Add file**, then **Create new file**.
2. In the name box, type exactly: `.github/workflows/update-latest-videos.yml`
3. Open the file `tools/update-latest-videos.yml` in another tab, click **Raw**, copy all of it,
   and paste it into the new file.
4. Click **Commit changes**.
5. To test it: **Actions** tab, **Update latest videos**, **Run workflow**. A green check means
   it worked.

## 10. Contact form (15 minutes)

Pick a form service with a free plan (for example **Formspree**). Create a form that sends to
your new email address, copy its form address (looks like `https://formspree.io/f/abcdwxyz`),
and paste it into `_config.yml` → `contact:` → `form_action:`. The form appears on the Contact
page.

## 11. Visitor counts (10 minutes, optional)

Sign up at **goatcounter.com** (privacy-friendly, no cookies; check that its plans fit a site that
sells books). Choose a code such as `tepsterstips`, then put it in `_config.yml` → `analytics:` →
`goatcounter:`. You'll see visits, popular pages, and clicks to YouTube and Amazon on your
GoatCounter dashboard.

## 12. Amazon Author Page (15 minutes)

1. Sign in at **author.amazon.com** with your KDP login and claim both books.
2. Copy your Author Page link into `_config.yml` → `amazon:` → `author_page_url:`.

## 13. Amazon Associates (20 minutes, optional)

1. Apply at **affiliate-program.amazon.com**. Read their rules: new accounts must make qualifying
   sales within a set period, and affiliate links aren't allowed in emails.
2. Once approved, use the Associates toolbar on Amazon to get your tagged link for each book, and
   paste it into the book's `amazon_url:` in `_books/`.
3. Set `amazon:` → `associates: true`. The required disclosure appears automatically.

## 14. Open the shop (when you're ready)

1. **Payments:** create a **Stripe** account as an individual. Create each product and a
   **Payment Link** for it (no monthly fee; Stripe takes a fee per sale). Turn on address
   collection for physical items, limited to the US and Canada.
2. **Sales tax:** Oregon has no state sales tax, but selling to other states or to Canada can
   create tax obligations once sales pass certain levels. **Stripe Tax** can calculate it
   automatically for a per-sale fee. Ask a tax professional what applies to you.
3. **Merch and prints:** a print-on-demand company (for example Printful or Printify) can make
   and ship items as they're ordered, so you hold no stock.
4. **Audiobooks:** if you publish through ACX (Audible), choose **non-exclusive** distribution if
   you want to sell audiobooks yourself. Exclusive distribution doesn't allow it.
5. **Ebooks:** while they're in KDP Select (Kindle Unlimited), don't sell the ebook editions here.
6. Add products (see HOW-TO-UPDATE.md), fill in everything in [brackets] in
   `shop-policies.md`, then set `shop:` → `enabled: true` in `_config.yml`.

## 15. Go live in search engines (20 minutes, after steps 6 and your review)

1. In `_config.yml`, set `indexable: true`. Commit.
2. Go to **search.google.com/search-console**, add your domain, and verify it (it gives you one
   more TXT record for your DNS).
3. Under **Sitemaps**, submit `https://www.tepsterstips.com/sitemap.xml`.

---

**Done!** From here on it's just updates: see HOW-TO-UPDATE.md.
