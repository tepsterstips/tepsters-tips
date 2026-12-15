# How to update your site

Everything is done on **github.com** in your web browser. No software to install.

## The basic routine (any change)

1. **Ask your AI assistant** for the change (prompts below). Always start by pasting the
   contents of `AI-INSTRUCTIONS.md` so it knows how your site works and what your rules are.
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

**If your assistant can connect to GitHub** (some ChatGPT and Gemini plans can): give it access to
this one repository only, ask it to make the change as a **pull request**, read what it changed,
and click **Merge** only if you're happy.

---

## Ready-made prompts

Copy a prompt, fill in the blanks, and paste it into ChatGPT or Gemini **after** pasting
`AI-INSTRUCTIONS.md`.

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
