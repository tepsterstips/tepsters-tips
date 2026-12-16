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

Pick a service with a free starter plan. As of December 2026: **Buttondown** is free for the
first 100 subscribers, **Kit** up to 10,000 subscribers, and **MailerLite** up to 250 subscribers
and 2,500 emails a month (check the current terms when you sign up). Then, in the click editor,
open **Site settings**, go to **Newsletter**, and either:

- paste the link to its **hosted sign-up page** into **Link to the newsletter's sign-up page**,
  **or**
- paste the address its **embedded form** posts to (in the form's HTML it's the `action="..."`
  part) into **Sign-up form address**, and put the name of its email box in **Name of the form's
  email box**.

Click **Save**.

The sign-up boxes across the site switch on by themselves. If the service gives you only a
code to paste (an "embed" form), you can instead add a **Code from another service** section
to a page and paste the code there. **Newsletter on**, in the same place, turns every sign-up
box and the Newsletter page off or on. US law (CAN-SPAM) requires a postal
address in marketing emails; a P.O. box is fine.

When you send an issue, you can also post it on the site so it shows in the archive: in the
editor, **Articles and newsletters**, **New article**, and choose **Newsletter issue** under
**Kind**.

## 9. Keep "latest videos" updating by itself (1 minute)

The site already shows your latest videos as of the day it was built. To refresh them every
morning automatically: in the click editor, open **Site settings**, go to **YouTube**, turn on
**Update the latest videos every morning**, and click **Save**. From the next morning, GitHub
checks YouTube and updates the list when there's a new video. Turn it off the same way.

## 10. Contact form (10 minutes)

The Contact page can have a message form that emails you what people write. The messages are
delivered by **FormSubmit**, a free service with no account to create.

1. In the click editor, open **Site settings**, **Contact**. Turn on **Show the message form on
   the Contact page**, type the address that should receive the messages under **Email address
   that receives the messages** (it can be different from the one shown on the site), and click
   **Save**.
2. After 2 minutes, open the Contact page on the site and send yourself a test message.
3. FormSubmit emails that address once, asking you to confirm it. Click the button in that
   email. From then on, messages arrive by email, and replying to one answers the person who
   sent it. People see your **Message sent** page after sending.
4. Optional: after you confirm, FormSubmit gives you a code of random letters and numbers.
   Paste it into **Code from FormSubmit to hide that address** and **Save**, so the address no
   longer appears in the page's code.

**Ask senders to tick "I'm not a robot"** is on at first, to cut down on spam; turn it off if
you'd rather people skip that step. To use a different form service (for example Formspree),
paste the form address it gives you into **Use a different form service instead**. To stop
the form, turn off **Show the message form on the Contact page**.

## 11. Visitor counts (10 minutes, optional)

Sign up at **goatcounter.com** (privacy-friendly, no cookies; check that its plans fit a site that
sells books). Choose a code such as `tepsterstips`, then put it in **Site settings**, **Visitor
counts**, **GoatCounter code**, and **Save**. You'll see visits, popular pages, and clicks to YouTube and Amazon on your
GoatCounter dashboard. **Count visitors** in the same place turns counting off without deleting
the code.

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

The site shows your items and their **Buy** buttons; a store or payment service takes the
payment and tells you about the order. Each **Buy** button is the link that service gives you
for the item, and an item can have several (see **How the shop works** in HOW-TO-UPDATE.md).

1. **Pick where people pay.** Fees as of December 2026; check the current terms before you
   sign up:
   - **Stripe Payment Links:** no monthly fee; 2.9% + 30¢ per sale; no code needed. Create an
     account as an individual, then each product and a **Payment Link** for it. For physical
     items, turn on address collection, limited to the US and Canada.
   - **Square Payment Links:** no monthly fee; 3.3% + 30¢ per sale. Also offers ready-made Buy
     buttons.
   - **Gumroad:** no monthly fee; 10% + 50¢ per sale. It is the seller of record, so it
     handles sales tax. Good for downloads such as audiobooks.
   - **Payhip:** a free plan with a 5% fee per sale; it collects and pays US and Canadian
     sales tax.
   - **Fourthwall:** no monthly fee; it is the seller of record and delivers downloads.
   - **Shopify:** a full online store, from $39 a month (Basic); its **Buy Button** can put
     items on other sites.
   - **Etsy, PayPal, Ko-fi** and others work the same way: paste the item's link.

   If a service gives you code instead of a link, add a **Code from another service** section
   to the Shop page and paste it there.
2. **Sales tax:** Oregon has no state sales tax, but selling to other states or to Canada can
   create tax obligations once sales pass certain levels. With Stripe, **Stripe Tax** can
   calculate it automatically (0.5% of each sale on its basic plan). Ask a tax professional
   what applies to you.
3. **Merch and prints:** a print-on-demand company (for example Printful, which has no monthly
   fee: you pay for each item as it's made) can make and ship items as they're ordered, so
   you hold no stock.
4. **Audiobooks:** if you publish through ACX (Audible), choose **non-exclusive** distribution if
   you want to sell audiobooks yourself. Exclusive distribution doesn't allow it.
5. **Ebooks:** while they're in KDP Select (Kindle Unlimited), don't sell the ebook editions here.
6. Add products in the click editor (**Shop items**, **New shop item**), with a **Buy
   buttons** line for each place to buy. Then open **Settings**,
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
