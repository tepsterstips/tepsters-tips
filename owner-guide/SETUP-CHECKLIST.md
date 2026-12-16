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

## 3. Join the group that owns the site, and open the editor (10 minutes)

The site lives in a free GitHub **organization** called **tepsterstips** (a shared account that
several people can own). You and the person who built the site are both owners, so either of
you can manage it and neither needs the other's permission.

1. GitHub emails you an invitation to join **tepsterstips**. Click **Join** (or go to
   **github.com/orgs/tepsterstips/invitation**).
2. You can now edit every file of the site at **github.com/tepsterstips/tepsters-tips** and
   change its settings.

**Then open the click editor, Pages CMS (2 minutes).**

Pages CMS is a free editor where you change the site by clicking: words, pictures, sections,
pages, the menu, books, videos, colors and fonts, the header and footer, and every label. It's
already switched on for your site; you only sign in.

1. Go to **app.pagescms.org** and click **Sign in with GitHub**. The first time, GitHub asks
   whether Pages CMS may use your account: click the green **Authorize** button.
2. Open **tepsterstips / tepsters-tips**. You'll see **Pages**, **Design**, **Books**,
   **Videos**, **Settings** and more in the left menu. HOW-TO-UPDATE.md explains each one.

If **tepsters-tips** isn't in the list, you haven't joined the group yet: do point 1 above,
then reload the page.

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

## 6. Take ownership of the web address (15 minutes)

**The web address:**

1. Porkbun emails you that **tepsterstips.com** is being pushed to your account. Click
   **ACCEPT TRANSFER** within 72 hours (after that it has to be sent again).
2. In Porkbun, open **Domain Management**, then **Details** next to tepsterstips.com:
   - update the **contact details** to your own name, address and email;
   - check that **WHOIS privacy** is on (it hides your details from public lookups);
   - turn on **auto-renew** with your own payment method, so the address never lapses when the
     prepaid years run out.
3. Leave the **DNS records** as they are. They are what connect the address to the site.

**The site (nothing to move):**

The site is already in the shared **tepsterstips** organization from step 3, and the www
address already points to it. Just check, in Porkbun's DNS for tepsterstips.com, that the
**CNAME** record whose Host is `www` has the Answer `tepsterstips.github.io`, and leave the four
**A** records as they are.

## 7. Email at your web address (30 minutes)

You asked for a full, separate inbox (like `hello@tepsterstips.com`). Options:

- **Google Workspace** or **Microsoft 365**: full mailbox, monthly fee per user. Easy if you like
  Gmail or Outlook.
- **Zoho Mail**: has offered a free plan for one domain; check the current terms.
- **Porkbun's free email forwarding** (up to 20 addresses): for example `hello@tepsterstips.com`
  delivered to your Gmail. No separate inbox, but free, and you can switch to a full inbox later.

Each service shows the DNS records to add (usually **MX** and **TXT** records) in Porkbun's DNS
for tepsterstips.com. Until the address is in your own Porkbun account (step 6), send those
records to the person who built the site to add. Then, in the click editor, open **Site
settings** and type the address under **Contact**, **Email address shown on the site**, and click
**Save**. It will appear on the Contact page and in the footer.

## 8. Newsletter (30 minutes)

Pick a service with a free starter plan, for example **Buttondown**, **MailerLite** or **Kit**.
Then, in the click editor, open **Site settings**, go to **Newsletter**, and either:

- paste the link to its **hosted sign-up page** into **Link to the newsletter's sign-up page**,
  **or**
- paste the address its **embedded form** posts to (in the form's HTML it's the `action="..."`
  part) into **Sign-up form address**, and put the name of its email box in **Name of the form's
  email box**.

Click **Save**.

The sign-up boxes across the site switch on by themselves. US law (CAN-SPAM) requires a postal
address in marketing emails; a P.O. box is fine.

When you send an issue, you can also post it on the site so it shows in the archive: in the
editor, **Articles and newsletters**, **New article**, and choose **Newsletter issue** under
**Kind**.

## 9. Keep "latest videos" updating by itself (1 minute)

The site already shows your latest videos as of the day it was built. To refresh them every
morning automatically: in the click editor, open **Site settings**, go to **YouTube**, turn on
**Update the latest videos every morning**, and click **Save**. From the next morning, GitHub
checks YouTube and updates the list when there's a new video. Turn it off the same way.

## 10. Contact form (15 minutes)

Pick a form service with a free plan (for example **Formspree**). Create a form that sends to
your new email address, copy its form address (looks like `https://formspree.io/f/abcdwxyz`),
and paste it into **Site settings**, **Contact**, **Contact form address**, then **Save**. The form
appears on the Contact page.

## 11. Visitor counts (10 minutes, optional)

Sign up at **goatcounter.com** (privacy-friendly, no cookies; check that its plans fit a site that
sells books). Choose a code such as `tepsterstips`, then put it in **Site settings**, **Visitor
counts**, **GoatCounter code**, and **Save**. You'll see visits, popular pages, and clicks to YouTube and Amazon on your
GoatCounter dashboard.

## 12. Amazon Author Page (15 minutes)

1. Sign in at **author.amazon.com** with your KDP login and claim both books.
2. Copy your Author Page link into **Site settings**, **Amazon**, **Amazon Author Page link**,
   and **Save**. The Author Page button appears on the Books page.

## 13. Amazon Associates (20 minutes, optional)

1. Apply at **affiliate-program.amazon.com**. Read their rules: new accounts must make qualifying
   sales within a set period, and affiliate links aren't allowed in emails.
2. Once approved, use the Associates toolbar on Amazon to get your tagged link for each book. In
   the click editor, open **Books**, click **Edit** next to each book, paste it into **Amazon
   link**, and **Save**.
3. In **Site settings**, **Amazon**, turn on **I'm an Amazon Associate** and **Save**. The
   required disclosure appears automatically.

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
6. Add products in the click editor (**Shop items**, **New shop item**). Then open **Settings**,
   **Policy pages**, **Shipping, returns and refunds**, fill in everything in [square
   brackets], empty the **Reminder box at the top**, and **Save**. Finally, in **Site
   settings**, **Shop**, turn on **Shop is open** and **Save**.

## 15. Help Google find your site (20 minutes)

The site is already open to search engines. This step helps Google find it sooner and shows you
which searches bring people to it.

1. Go to **search.google.com/search-console** and add a property. Choose **URL prefix** and
   type `https://www.tepsterstips.com/`.
2. When it asks how to verify, choose **HTML tag**. It shows a line like
   `<meta name="google-site-verification" content="abc123..." />`. Copy only the code inside the
   quotes after `content=`.
3. In the click editor, open **Site settings**, paste it into **Google verification code**, and
   click **Save**. Wait 2 minutes, then click **Verify** in Search Console.
4. Under **Sitemaps**, submit `https://www.tepsterstips.com/sitemap.xml`.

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
| CNAME | `www` | `tepsterstips.github.io` (the organization that owns the site) |

In `_config.yml` the matching settings are `url: "https://www.tepsterstips.com"` and
`baseurl: ""`.
