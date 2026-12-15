# How to update your site

Everything is done on **github.com** in your web browser. No software to install.

## The basic routine (any change)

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

### Accept the invitation to edit my site (checklist step 3)

> I've been invited as a collaborator to a GitHub repository called `tepsters-tips`, which holds
> my website. Explain what accepting does, then walk me through accepting it from GitHub's
> email or from github.com/notifications, one action at a time. Then show me how to open a file
> in the repository and find the pencil icon (Edit this file), without changing anything yet.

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

### Take over my website on GitHub (checklist step 6)

> My website's GitHub repository, `tepsters-tips`, is being transferred into my GitHub account.
> It's published with GitHub Pages at www.tepsterstips.com, and the domain is in my Porkbun
> account. Walk me through one action at a time: (1) accept the repository transfer from
> GitHub's email; (2) verify my domain for GitHub Pages: my picture, Settings, Pages, Add a
> domain, type tepsterstips.com, and GitHub shows a TXT record; (3) add that TXT record in
> Porkbun's DNS for tepsterstips.com (in Porkbun the Host is only the part before
> .tepsterstips.com); (4) click Verify on GitHub (if it fails, wait an hour and try again);
> (5) in the repository's Settings, Pages, check: Deploy from a branch, main, / (root); Custom
> domain www.tepsterstips.com; Enforce HTTPS ticked. Also tell me to change the CNAME record
> for www in Porkbun to point to MY-GITHUB-USERNAME.github.io (I'll tell you my username), and
> not to touch the four A records. Never ask me for a password or code.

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

> Here is the top of `assets/css/site.css` with my color settings: [paste the `:root` part].
> I'd like ___ to be more ___. Keep the text contrast at WCAG AA or better.

---

## Monthly five-minute check

- Open the site on your phone and computer; click Books, Videos and Shop.
- Check the **Actions** tab for any red X.
- If you post videos and the auto-update is on (setup step 9), the latest videos refresh by
  themselves. Change the hand-picked favorites when you have a new one you're proud of.
