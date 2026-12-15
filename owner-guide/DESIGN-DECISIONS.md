# Design decisions

Why the site is built the way it is, so future changes keep the same spirit.

## From the survey

| You asked for | What the site does |
| --- | --- |
| Clean, modern, professional, warm, bold; "Science Meets Curiosity" | Deep-space navy, the amber of the TT logo, the cyan orbit glow, and the warm cream of the channel banner; a faint star field and orbit line echo the channel art |
| Minimal and magazine/editorial, light background | White and cream pages, big type, a magazine-style video grid (one big, a few small) |
| Modern and techy lettering | Space Grotesk for headings, Inter for text; both stored on the site itself |
| Separate pages, menu across the top | Videos, Books, Shop, About, Work with me, Contact; a Menu button on phones |
| Latest video front and center; visitors should buy a book | Latest video at the top of the home page, then the featured book with Buy on Amazon |
| Latest and hand-picked videos, open on YouTube, prominent Subscribe | Latest videos refresh from YouTube; favorites in `_data/featured_videos.yml`; red Subscribe button on every page |
| Professional Books page | Featured book, a page per book with full description, quotes, formats and back cover |
| Shop later, simple payment links, $0/month | Shop page live with books and "coming soon"; products and payment links switch on with one setting |
| Larger text, high contrast, captions, little motion | Text-size and contrast controls, follows device settings, no autoplay, almost no animation |
| Simple, privacy-friendly visitor counts | Optional GoatCounter: no cookies |
| No pop-ups, clutter, flashing, aggressive selling | None of these, and the rules file tells AI assistants to keep it that way |
| Own everything, low cost, easy with ChatGPT | Free GitHub Pages hosting, plain text files, guides and ready-made AI prompts |

## Technical choices

- **GitHub Pages + Jekyll:** free, fast and secure (no database or admin login to attack), and
  every change is saved in history. Content lives in simple text files any AI assistant can read.
- **No build workflow:** GitHub builds the site itself from the `main` branch, so there is less to
  break. The optional video auto-update is the only workflow.
- **Videos open on YouTube** (not embedded), so the site sets no YouTube cookies and loads fast.
- **Search** runs in the visitor's browser from a small index the site builds, so it needs no
  outside service.
- **Colors** were checked for contrast: the main text is at WCAG AAA level, links and buttons at AA or
  better.
