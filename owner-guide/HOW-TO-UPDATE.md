# How to update your site

Everything is done in your web browser. No software to install. There are two ways:

- **The click editor (Pages CMS)**, the easy way, for almost everything: words, pictures,
  sections, the menu, books, videos, colors and fonts. Forms and buttons, no code.
- **Editing files on github.com**, for anything the editor doesn't cover (site-wide settings
  in `_config.yml`, the policy pages), usually with an AI assistant writing the new text.

## The click editor (Pages CMS)

**Open it:** go to **app.pagescms.org**, click **Sign in with GitHub**, and open
**tepsterstips / tepsters-tips**. It only opens for GitHub accounts that are owners or editors
of the site, so a visitor to the website can't get in. (The first time, it needs to be switched
on once; see step 3 of SETUP-CHECKLIST.md.)

**What's in the left menu:**

- **Pages:** Home, Videos, Books, Shop, About, Work with me, Contact, Newsletter, and
  **More pages** (make your own new pages here).
- **Theme:** the color scheme, the fonts and the text size for the whole site.
- **Menu:** the links across the top and bottom of every page.
- **Books**, **Articles and newsletters**, **Videos** (hand-picked videos, playlists and
  channel topics), **Shop items**.

**Change a page:** open it under **Pages**. Each page is a list of **sections** from top to
bottom (a banner, a featured book, videos, text, cards, a picture and so on).

- Click a section to open it and change its words, pictures, buttons or background.
- **Add a section:** click **Add item** at the bottom of the list. A new, empty numbered
  section appears; click it and choose the kind from the list (banner, text, quote, picture
  and so on), then fill it in.
- **Move a section:** drag it up or down by its handle.
- **Delete a section:** use its delete button. To take it off the page for now without losing
  it, turn on **Hide this section** instead.
- Click **Save**. The site updates in 1-2 minutes; reload it (Ctrl+F5) to see the change.

**Make a new page:** **Pages**, **More pages (make your own)**, **New page**. Give it a name,
add sections and click **Create entry**. Its address is `/its-file-name/` (for a page named "Speaking", that's
`www.tepsterstips.com/speaking/`). To put it in the menu, open **Menu** and add a line with the
page's name and that address.

**Pictures:** in any picture box click to choose one, or upload a new one from your computer.
Photos look best around 1200-1600 pixels wide. Always fill in the box that describes the
picture, for people who can't see it.

**Changed your mind before saving?** The editor remembers unsaved changes in your browser and
shows a **Draft** button next to **Save**. Click **Draft**, then **Discard**, to throw them
away. Nothing reaches the website until you click **Save**.

**Undo a mistake after saving:** every save is kept in the site's history. The clock button
next to **Save** lists every save of the page you have open; click one to see on github.com
exactly what changed (red was taken out, green was put in). To go back, open the file on
github.com, click **History**, open the earlier version and copy it back (see "If something
goes wrong" below), or ask your AI assistant to help.

**Good to know:** the editor rewrites the file it saves without the `#` notes some files have.
That doesn't change how the site works.

## Editing files on github.com (any change)

1. **Ask your AI assistant** for the change (prompts below). Always start by pasting the
   contents of `AI-INSTRUCTIONS.md` so it knows how your site works and what your rules are.
   (Open the file on github.com and click the **Copy raw file** button, two overlapping
   squares near the top right of the file.)
2. **Open the file** on github.com: go to the repository, click through the folders to the file.
3. Click the **pencil icon** (Edit this file), select everything in the box (Ctrl+A), and paste
   the complete new version your assistant gave you.
4. Click **Commit changes**, add a short note (for example "Add new book"), and confirm.
5. Wait 1-2 minutes, then reload your site (Ctrl+F5). The **Actions** tab shows a green check
   when the update is published.

**To add a picture:** open the folder `assets/images`, click **Add file**, then **Upload files**,
and drag the picture in. Use a lowercase name with dashes and no spaces, like
`new-book-cover.jpg`. Photos look best around 1200-1600 pixels wide.

**To make a new file:** open the right folder, click **Add file**, then **Create new file**, type
the name, paste the content, and commit.

**If something goes wrong:** open the file, click **History**, click the previous version, open
it, copy everything, and paste it back as in step 3. Nothing is ever lost.

**Editing several files at once:** on the repository page press the **.** (period) key. That
opens a full editor in your browser where you can change several files and commit them together.

**If your assistant offers to connect to GitHub** (not every plan can): give it access to this
one repository only, ask it to make the change as a **pull request**, read what it changed, and
click **Merge** only if you're happy.

## Using a free AI assistant

Everything here works with the free versions of ChatGPT, Gemini, Claude or Copilot. A few
habits make the free versions work well:

- **It can't see your site or your files.** Paste what it needs: `AI-INSTRUCTIONS.md` first,
  then the file you want changed. The prompts below say what to paste.
- **One task per conversation.** Start a new chat for each change. Free plans have daily limits
  and can lose track in long chats.
- **If your paste is too long,** send `AI-INSTRUCTIONS.md` in one message and wait for its
  reply, then send the file in a second message.
- **If an answer stops halfway,** type "continue". Ask for one file at a time.
- **Screens change.** Free assistants can be out of date about button names on GitHub or
  Porkbun. If what you see doesn't match, describe what's on your screen and ask again.
- **Check before you commit.** Read the new file; if anything looks odd, ask "what did you
  change, and why?"
- **Never** type a password, sign-in code, card number or ID photo into an AI chat.

---

## Help with setting up (one time)

These prompts go with [SETUP-CHECKLIST.md](SETUP-CHECKLIST.md). Each one already contains what
the assistant needs, so you don't need to paste `AI-INSTRUCTIONS.md` first. Copy the whole
prompt, fill in the blanks, and paste it into a new chat.

### Any setup step

> I'm setting up accounts for my website. I'm not a programmer and I use a Windows computer
> with ___ (Chrome, Edge...). Here is the step from my setup checklist: [paste the whole step
> from SETUP-CHECKLIST.md]. Walk me through it one action at a time. After each action, wait
> for me to say "done" or to describe what I see. Screens may have changed since you learned
> about them, so if I describe something different, help me from what I see. Never ask me for
> a password, sign-in code or card number.

### Create my GitHub account (checklist step 2)

> Help me create a free GitHub account, which I'll use to manage my website. I'm not a
> programmer and I use Windows. Walk me through one action at a time and wait for me to say
> "done" before the next: (1) sign up at github.com/signup with my own email; (2) choose a
> username I'll keep (it appears in web addresses, so short and lowercase is best); (3) confirm
> my email; (4) stay on the Free plan; (5) turn on two-factor authentication with an
> authenticator app or my phone, under my picture, Settings, Password and authentication; (6)
> save the recovery codes somewhere safe. If a screen doesn't match what you expect, I'll
> describe it. Never ask me for a password or code.

### Join the group that owns my site (checklist step 3)

> My website's GitHub repository, `tepsters-tips`, belongs to a GitHub organization called
> `tepsterstips`, and I've been invited to it as an owner. Walk me through one action at a
> time: (1) find the invitation in my email or at github.com/orgs/tepsterstips/invitation and
> click Join; (2) open github.com/tepsterstips/tepsters-tips and show me where the files are,
> without changing anything yet. Never ask me for a password or code.

### Create my Porkbun account (checklist step 5)

> My web address, tepsterstips.com, is registered at Porkbun (a domain company) and paid
> several years ahead. It's in someone else's Porkbun account for now, and they will move it
> into mine with Porkbun's "push domain" feature, which is free. First I need my own Porkbun
> account. Walk me through one action at a time and wait for me to say "done": (1) sign up at
> porkbun.com with my own email and real name and address; (2) turn on two-factor
> authentication in my account settings; (3) if Porkbun asks to verify my ID, do that (it
> checks new accounts before domains can move between accounts); (4) find my Porkbun username
> so I can send it to the person moving the domain. I don't need to buy anything. Never ask me
> for a password, code or card number.

### Accept the web address into my Porkbun account (checklist step 6)

> Porkbun emailed me that the domain tepsterstips.com is being pushed into my Porkbun account.
> Walk me through one action at a time: (1) click ACCEPT TRANSFER in the email (it expires
> after 72 hours); (2) sign in to Porkbun and open Domain Management, then Details next to
> tepsterstips.com; (3) update the domain's contact details to my own; (4) check that WHOIS
> privacy is on; (5) turn on auto-renew and add my own payment method, so the address never
> lapses; (6) tell me where to see the expiry date. The domain's DNS records connect it to my
> website: tell me not to change or delete them. Never ask me for a password, code or card
> number.

### Switch on the click editor (checklist step 3)

> My website is a Jekyll site on GitHub (repository `tepsterstips/tepsters-tips`, owned by a
> GitHub organization I'm an owner of). I want to edit it with Pages CMS at app.pagescms.org.
> Walk me through one action at a time: (1) go to app.pagescms.org and click Sign in with
> GitHub; (2) when it asks, install the Pages CMS GitHub app on the `tepsterstips`
> organization, for the `tepsters-tips` repository only; (3) open the repository in Pages CMS
> and show me the Pages list, without saving anything yet. Never ask me for a password or code.

### Set up email at my web address (checklist step 7)

> I own tepsterstips.com at Porkbun. I'd like an email address like hello@tepsterstips.com.
> Compare these for me in plain words, with current prices if you know them (tell me to check
> each company's pricing page): Porkbun's free email forwarding to my Gmail, Google Workspace,
> Microsoft 365, Zoho Mail. Then, for the one I pick, walk me through it one action at a time,
> including which DNS records to add in Porkbun. Don't change or delete the A, CNAME or
> `_github-pages-challenge` records, which keep my website working. Never ask me for a
> password or code.

---

## Ready-made prompts

Copy a prompt, fill in the blanks, and paste it into ChatGPT, Gemini or another assistant
**after** pasting `AI-INSTRUCTIONS.md`.

### Start of every conversation

> I maintain my website with GitHub Pages and Jekyll. Above are the instructions for my site.
> Follow them. Before suggesting any change, tell me in plain words what you'll change and which
> files, and wait for my OK. When I say OK, give me the complete new content of each file.

### Add a new book

> I have a new book to add. Title: ___. Subtitle: ___. Published: ___ (month and year). Formats:
> ___. Genre: ___. Amazon link: ___. Description: ___. Review quote (optional): ___ by ___.
> The cover picture is uploaded as `assets/images/___.jpg`. Here is my existing book file as an
> example: [paste `_books/pearson-ancestry.md`]. Make the new file for `_books/`, and tell me
> whether it should be the featured book.

### Change which book is featured on the home page

> Make "___" the featured book. Here are my book files: [paste them]. Only one should have
> `featured: true`.

### Feature a different video

> Here is my `_data/featured_videos.yml`: [paste it]. Replace ___ with this video: [YouTube link
> and title]. Give me the complete new file.

### Write an article

> Help me write a short article for my site about ___, in my voice: friendly, inspiring and
> professional, first person. It goes with my video [link] (optional). Give me the complete file
> for `_posts/` named with today's date, including the front matter.

### Post a newsletter issue in the archive

> Here is the newsletter I just sent: [paste it]. Turn it into an article for `_posts/` with
> `categories: [newsletter]`, without any Amazon affiliate links.

### Add a product to the shop

> Add a product. Name: ___. Price: ___. Category: ___. Short description: ___. Longer
> description: ___. Photo uploaded as `assets/images/products/___.jpg`. Payment link: ___.
> It appears in my video: [link] (optional). Here is my template:
> [paste `_products/example-product.md`]. Give me the new file for `_products/`.

### Fix or reword something

> On my ___ page it says "___". Change it to say ___. Here is the file: [paste it].

### Change a color

> The easy way: open **Theme** in the click editor and pick a color scheme. To fine-tune a
> color beyond those choices, use this prompt:
>
> Here is the top of `assets/css/site.css` with my color settings: [paste the `:root` part].
> I'd like ___ to be more ___. Keep the text contrast at WCAG AA or better.

---

## Monthly five-minute check

- Open the site on your phone and computer; click Books, Videos and Shop.
- Check the **Actions** tab for any red X.
- If you post videos and the auto-update is on (setup step 9), the latest videos refresh by
  themselves. Change the hand-picked favorites when you have a new one you're proud of.
