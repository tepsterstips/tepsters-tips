# Setup checklist

Things only you can set up, because they are accounts in your own name. There are three parts:
**Part 1** (your accounts, in order), **Part 2** (the main features, any order) and **Part 3**
(optional extras). Each step says roughly how long it takes. Prices and plans change, so check
each company's current pricing page before you sign up.

**Not sure what's left?** In the click editor, open **Settings**, then **Setup check**. About a
minute after each save, it lists anything half-finished (for example an email switch that's on
with no address) and says what to do next. **All clear** means none of the settings it checks
is half-done; it can't see your accounts at other companies.

Keep a list of every account you create (website, username, what it's for) somewhere safe, such
as a password manager.

**Stuck on a step?** [HOW-TO-UPDATE.md](HOW-TO-UPDATE.md) has a ready-made prompt for each step
(section *Help with setting up*). Paste it into any AI assistant, free versions included, and it
will walk you through one click at a time. Never type a password, sign-in code or card number
into an AI chat.

---

# Part 1: your accounts and the web address (do these first, in order)

About an hour in all. After this, the site, the editor and the web address are all in your name.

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

## 4. About your web address, tepsterstips.com (just reading, nothing to buy)

**tepsterstips.com** already works: it's registered, paid several years ahead, and the site is
live at **https://www.tepsterstips.com**. The only thing left is whose account it's in. For now
it's held in the site builder's account at Porkbun (the domain company). Steps 5 and 6 transfer
the ownership of the name into your own Porkbun account, so that you control it. The site itself
doesn't move and keeps working throughout.

Your business card says www.tomtepster.com; use www.tepsterstips.com on new cards.

## 5. Create your Porkbun account (15 minutes)

1. Sign up at **porkbun.com** with your own email address.
2. In your account settings, turn on **two-factor authentication**.
3. If Porkbun asks you to verify your ID, finish that **before** the next point. (Porkbun
   checks the ID of new accounts before domains can move between accounts, and the move in
   step 6 expires if it waits too long.)
4. Then send your Porkbun username to the person who built the site. Never send a password or
   a sign-in code.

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

# Part 2: switch on the main features (any order, whenever you like)

Each one is a few settings in the click editor. Skip any you don't want yet.

## 7. Email at your web address (30 minutes)

You asked for a full, separate inbox (like `hello@tepsterstips.com`). Options:

- **Google Workspace** or **Microsoft 365**: full mailbox, monthly fee per user. Easy if you like
  Gmail or Outlook.
- **Zoho Mail**: has offered a free plan for one domain; check the current terms.
- **Porkbun's free email forwarding** (up to 20 addresses): for example `hello@tepsterstips.com`
  delivered to your Gmail. No separate inbox, but free, and you can switch to a full inbox later.

Each service shows the DNS records to add (usually **MX** and **TXT** records) in Porkbun's DNS
for tepsterstips.com. Until the address is in your own Porkbun account (step 6), send those
records to the person who built the site to add. After that, add them at Porkbun yourself, or
in the click editor under **Settings**, **Domain records** once step 16 is done. Then, in the
click editor, open **Site settings** and type the address under **Contact**, **Email address
shown on the site**, and click **Save**. It will appear on the Contact page and in the footer.

## 8. Newsletter (30 minutes)

Pick a service with a free starter plan. As of December 2026: **Buttondown** is free for the
first 100 subscribers, **Kit** up to 10,000 subscribers, and **MailerLite** up to 250 subscribers
and 2,500 emails a month (check the current terms when you sign up). Then, in the click editor,
open **Site settings**, go to **Newsletter**, paste the link to the service's **sign-up page**
(most services have one; look for "hosted form", "landing page" or "share link") into **Link to
the newsletter's sign-up page**, and click **Save**. That's all most people need.

*Advanced, optional:* to have the site's sign-up boxes post straight to the service instead,
leave that link empty and paste the address its **embedded form** posts to (in the form's HTML
it's the `action="..."` part) into **Sign-up form address**, with the name of its email box in
**Name of the form's email box**.

The sign-up boxes across the site switch on by themselves. If the service gives you only a
code to paste (an "embed" form), you can instead add a **Code from another service** section
to a page and paste the code there. **Newsletter on**, in the same place, turns every sign-up
box and the Newsletter page off or on. US law (CAN-SPAM) requires a postal
address in marketing emails; a P.O. box is fine.

When you send an issue, you can also post it on the site so it shows in the archive: in the
editor, **Articles and newsletters**, **New article**, and choose **Newsletter issue** under
**Kind**.

**A free gift for signing up** (for example a book's first chapter) often gets more people to
sign up. Set up the newsletter service's welcome email (if it has one) to send the gift or a
link to it. Then tell visitors about it: in the editor, **Design**, **Words around the site**,
**Newsletter box**, fill in **Free gift line on every sign-up box** and, if you like, a
**Picture of the gift**. A single sign-up box can have its own gift line instead.

## 9. Keep "latest videos" updating by itself (1 minute)

The site already shows your latest videos as of the day it was built. To refresh them every
morning automatically: in the click editor, open **Site settings**, go to **YouTube**, turn on
**Update the latest videos every morning**, and click **Save**. From the next morning, GitHub
checks YouTube and updates the list when there's a new video. Turn it off the same way.

**If you start a podcast,** the Podcast page can fill itself in the same way: under **Site
settings**, **Podcast**, paste the podcast's **RSS feed address** (your podcast host shows it),
turn on **Fill in new episodes from the feed every morning**, and click **Save**. About a minute
later, and every morning after, new episodes appear on the Podcast page.

**To check that these are working,** open **Settings**, then **Automations: last results**. It
shows each job's result (Off, Working or Problem) and since when. It changes only when a result
changes, so an old date there is normal. If it says **Problem**, the details say what went wrong.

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

## 11. Amazon Author Page (15 minutes)

1. Sign in at **author.amazon.com** with your KDP login and claim both books.
2. Copy your Author Page link into **Site settings**, **Amazon**, **Amazon Author Page link**,
   and **Save**. The Author Page button appears on the Books page.

## 12. Help Google find your site (20 minutes)

The site is already open to search engines. This step helps Google find it sooner and shows you
which searches bring people to it.

1. Go to **search.google.com/search-console** and add a property. Choose **URL prefix** and
   type `https://www.tepsterstips.com/`.
2. When it asks how to verify, choose **HTML tag**. It shows a line like
   `<meta name="google-site-verification" content="abc123..." />`. Copy that whole line (the
   **Copy** button next to it does it).
3. In the click editor, open **Site settings**, paste it into **Google verification code** (the
   site uses only the code inside it, so pasting just the code works too; it's normal for the
   whole tag to stay in the box after you save), and
   click **Save**. Wait 2 minutes, then click **Verify** in Search Console.
4. Under **Sitemaps**, submit `https://www.tepsterstips.com/sitemap.xml`.

**Other search engines and services** (Bing, Pinterest, Facebook and others) ask for the same
kind of tag. Copy the **whole** tag they show, then in **Site settings**, under **Other services'
verification tags**, click **Add item**, type the service's name, paste the tag, and click
**Save**. If a service offers a DNS record instead, you can add that under **Domain records**
(step 16).

# Part 3: optional extras (only if and when you want them)

## 13. Amazon Associates (20 minutes, optional)

1. Apply at **affiliate-program.amazon.com**. Read their rules: new accounts must make qualifying
   sales within a set period, and affiliate links aren't allowed in emails.
2. Once approved, use the Associates toolbar on Amazon to get your tagged link for each book. In
   the click editor, open **Books**, click **Edit** next to each book, paste it into **Amazon
   link**, and **Save**.
3. In **Site settings**, **Amazon**, turn on **I'm an Amazon Associate** and **Save**. The
   required disclosure appears automatically.

## 14. Visitor counts (10 minutes, optional)

Sign up at **goatcounter.com** (privacy-friendly, no cookies; check that its plans fit a site that
sells books). Choose a code such as `tepsterstips`, then put it in **Site settings**, **Visitor
counts**, **GoatCounter code**, and **Save**. You'll see visits, popular pages, and clicks to YouTube and Amazon on your
GoatCounter dashboard. **Count visitors** in the same place turns counting off without deleting
the code.

## 15. Open the shop (when you're ready)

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
   brackets], delete the words in the **Reminder box at the top**, and **Save**. Finally, in **Site
   settings**, **Shop**, turn on **Shop is open** and **Save**.

## 16. Domain records from the editor (15 minutes, optional, after step 6)

Services sometimes ask you to add a record to your domain's DNS: an email service (step 7), a
search engine or a newsletter service proving the domain is yours. You can always add these at
Porkbun. This step lets you add them in the click editor instead. It is safe by design: the
editor only ever **adds** records, never changes or deletes one, refuses a record that would
clash with one already there (it says why), and can't touch the records that keep the website
working (the table at the end of this page).

1. **Porkbun, make a key:** sign in at **porkbun.com**, click **ACCOUNT** at the top right and
   choose **API Access**. Give the key a title (for example `website editor`), choose its
   permissions so it can change DNS records, and click **Create API Key**. A box shows your
   **API Key** and **Secret Key**. Keep the page open: the secret key is shown only once.
2. **Porkbun, allow it for this domain:** **ACCOUNT**, **Domain Management**, find
   tepsterstips.com, click **Details** at the far right, and turn on **API Access**. The key
   works only on domains where API Access is on.
3. **GitHub, store the key:** open **github.com/tepsterstips/tepsters-tips**, click **Settings**,
   then in the left menu **Secrets and variables**, **Actions**. Click **New repository
   secret**, type the name `PORKBUN_API_KEY`, paste the API Key, and click **Add secret**. Do it
   again with the name `PORKBUN_SECRET_API_KEY` and the Secret Key. Nobody can read a secret
   back once it's saved, not even you, and the site's code is public but the secrets are not.
4. **Try it:** in the click editor, **Settings**, **Domain records**. Click **Add item** under
   **Records to add** and fill in the record exactly as the service gave it (**Type**, **Host**,
   **Value**, and for an MX record its **Priority**). Leave **Test run only** on, turn on **Send
   these records to Porkbun**, and click **Save**.
5. About a minute later, open **Domain records: last result** (reload the page if it still shows
   the old result). It lists what would be added, and nothing has changed at Porkbun yet. If
   it looks right, go back, turn off **Test run only**, and click **Save**. The result page then
   says **Added**. DNS changes can take a while to reach everyone. If it says **Off: nothing
   sent**, **Send these records to Porkbun** was off when you saved.

To **change or remove** a record, do it at Porkbun (**Domain Management**, **Details**, **DNS**).
To have GitHub email you if a run fails: on github.com click your picture, **Settings**,
**Notifications**, and under **System**, **Actions** choose **Email** or **Only notify for failed
workflows**.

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
