# Setup checklist

Things only you can set up, because they are accounts in your own name. Do them in order. Each
step says roughly how long it takes. Prices and plans change, so check each company's current
pricing page before you sign up.

Keep a list of every account you create (website, username, what it's for) somewhere safe, such
as a password manager.

**Stuck on a step?** [HOW-TO-UPDATE.md](HOW-TO-UPDATE.md) has a ready-made prompt for each step
(section *Help with setting up*). Paste it into any AI assistant, free versions included, and it
will walk you through one click at a time. Never type a password, sign-in code or card number
into an AI chat.

---

## 1. Turn on two-step sign-in for your main email (10 minutes)

Before creating new accounts, protect the email that controls them.

- **Gmail:** go to myaccount.google.com, click **Security**, then **2-Step Verification**, and
  follow the steps. An authenticator app or your phone is fine.

## 2. Create your GitHub account (10 minutes)

1. Go to **github.com/signup** and sign up with your email. Pick a username you're happy to keep
   (for example `tompearson` or `tepsterstips`); it will appear in your GitHub web
   address.
2. Confirm your email.
3. Turn on two-step sign-in: click your picture (top right), **Settings**, **Password and
   authentication**, then **Enable two-factor authentication**. Save the recovery codes it gives
   you somewhere safe.

The free plan is all you need.

## 3. Get edit access to the site (5 minutes)

1. Send your GitHub username to the person who built the site (GitHub user `smpearson`).
2. You'll be added to the site's repository as a **collaborator**. Accept the invitation from
   GitHub's email.
3. You can now edit every file of the site. Its settings (publishing and the web address) stay
   with the current owner until the site moves into your account in step 6.

If the site is moved straight into your account instead, skip this step and go to step 6.

## 4. Your web address: tepsterstips.com (nothing to buy)

**tepsterstips.com** is registered for you, paid several years ahead, and connected to the
site, which is live at **https://www.tepsterstips.com**. For now the address is held in another
Porkbun account (Porkbun is the domain company); step 6 moves it into your own.

Your business card says www.tomtepster.com; use www.tepsterstips.com on new cards.

## 5. Create your Porkbun account (15 minutes)

1. Sign up at **porkbun.com** with your own email address.
2. In your account settings, turn on **two-factor authentication**.
3. If Porkbun asks you to verify your ID, do it. (Porkbun checks the ID of new accounts before
   domains can move between accounts.)
4. Send your Porkbun username to the person who built the site. Never send a password or a
   sign-in code.

## 6. Take ownership of the web address and the site (20 minutes)

**The web address:**

1. Porkbun emails you that **tepsterstips.com** is being pushed to your account. Click
   **ACCEPT TRANSFER** within 72 hours (after that it has to be sent again).
2. In Porkbun, open **Domain Management**, then **Details** next to tepsterstips.com:
   - update the **contact details** to your own name, address and email;
   - check that **WHOIS privacy** is on (it hides your details from public lookups);
   - turn on **auto-renew** with your own payment method, so the address never lapses when the
     prepaid years run out.
3. Leave the **DNS records** as they are. They are what connect the address to the site.

**The site:**

1. The site's repository is transferred to your GitHub account. Accept it from GitHub's email.
2. Verify the web address on your GitHub account, so no one else can use it for a GitHub site:
   click your picture, **Settings**, **Pages** (left list, under *Code, planning, and
   automation*), **Add a domain**, type `tepsterstips.com`, click **Add domain**. GitHub shows a
   TXT record. In Porkbun's DNS for tepsterstips.com add a record with **Type** `TXT`, **Host**
   the part GitHub shows before `.tepsterstips.com`, and **Answer** the value GitHub shows. Back on
   GitHub click **Verify** (if it fails, wait an hour and try again). Only one GitHub account can
   hold the verification, so the previous owner releases theirs before the move.
3. In Porkbun's DNS for tepsterstips.com, check the **CNAME** record whose Host is `www`: its
   Answer should be `YOUR-USERNAME.github.io` (your GitHub username). If it already is, leave it;
   if not, edit it. Leave the four **A** records as they are.
4. Open the repository's **Settings**, then **Pages**, and check: *Deploy from a branch*,
   **main**, **/ (root)**; **Custom domain** `www.tepsterstips.com`; **Enforce HTTPS** ticked.

## 7. Email at your web address (30 minutes)

You asked for a full, separate inbox (like `hello@tepsterstips.com`). Options:

- **Google Workspace** or **Microsoft 365**: full mailbox, monthly fee per user. Easy if you like
  Gmail or Outlook.
- **Zoho Mail**: has offered a free plan for one domain; check the current terms.
- **Porkbun's free email forwarding** (up to 20 addresses): for example `hello@tepsterstips.com`
  delivered to your Gmail. No separate inbox, but free, and you can switch to a full inbox later.

Each service shows the DNS records to add (usually **MX** and **TXT** records) in Porkbun's DNS
for tepsterstips.com. Until the address is in your own Porkbun account (step 6), send those
records to the person who built the site to add. Then put the address in `_config.yml` under
`contact:` → `email:`. It will appear on the Contact page and in the footer.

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

## 15. Help Google find your site (20 minutes)

The site is already open to search engines. This step helps Google find it sooner and shows you
which searches bring people to it.

1. Go to **search.google.com/search-console**, add your domain, and verify it (it gives you one
   more TXT record for Porkbun's DNS).
2. Under **Sitemaps**, submit `https://www.tepsterstips.com/sitemap.xml`.

---

**Done!** From here on it's just updates: see HOW-TO-UPDATE.md.

---

## For reference: how the web address is connected

These DNS records in Porkbun connect tepsterstips.com to the site. Keep them.

| Type | Host | Answer |
| --- | --- | --- |
| A | (blank) | `185.199.108.153` |
| A | (blank) | `185.199.109.153` |
| A | (blank) | `185.199.110.153` |
| A | (blank) | `185.199.111.153` |
| CNAME | `www` | `GITHUB-USERNAME.github.io` (the account that owns the site) |
| TXT | `_github-pages-challenge-GITHUB-USERNAME` | (the code GitHub shows when verifying) |

In `_config.yml` the matching settings are `url: "https://www.tepsterstips.com"` and
`baseurl: ""`.
