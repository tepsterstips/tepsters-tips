---
title: Privacy policy
description: How the Tepsters Tips website handles your information.
permalink: /privacy/
updated: 2026-12-15
template_note: "This is a plain-language starting point, not legal advice. Read it through, and if anything about how the site works changes (a new newsletter service, a shop, visitor counting), update it. The sections that depend on settings update themselves."
---
This website belongs to {{ site.author_name }} ("I", "me"), the creator of Tepsters Tips. I want this site to be a calm, useful place, and that includes respecting your privacy. In short: **this site does not use advertising, does not sell your information, and does not set tracking cookies.**

## What happens when you visit

- **Hosting.** The site is hosted by GitHub Pages. Like most web hosts, GitHub records basic technical information about each visit, such as your IP address, for security and to keep the service running. See [GitHub's privacy statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- **Video pictures.** Video thumbnails are loaded from YouTube's image servers. When your browser fetches them, YouTube (Google) receives the same basic technical information any website receives.
- **Fonts and scripts.** The site's fonts and code are served from this site itself, not from third parties.
{%- if site.analytics.goatcounter and site.analytics.goatcounter != "" %}
- **Visitor counts.** I use [GoatCounter](https://www.goatcounter.com/), a privacy-friendly counter, to see how many people visit, which pages are popular, and which links people follow to YouTube or Amazon. It uses no cookies and does not collect personal information.
{%- else %}
- **Visitor counts.** The site does not currently count or track visitors.
{%- endif %}
- **Your display choices.** If you change the text size or contrast, or close the announcement strip at the top, that choice is saved in your own browser (local storage) so it is remembered next time. It never leaves your device.
{%- include uses-embeds.html %}{% if uses_embeds %}
- **Boxes from other websites.** Some pages can show a box from another website, such as a map or a player. Nothing is loaded from that website until you click **Show it**; after that, its own privacy policy applies.
{%- endif %}

## Information you choose to share

{% assign nl_form = site.newsletter.form_action | default: "" %}{% assign nl_link = site.newsletter.signup_url | default: "" %}{% if nl_form != "" or nl_link != "" -%}
- **Newsletter.** If you subscribe, your email address is stored by my newsletter service so I can send you occasional updates. Every email has an unsubscribe link, and you can ask me to delete your address at any time.
{% else -%}
- **Newsletter.** When the newsletter starts, subscribing will store your email address with a newsletter service so I can send you occasional updates. Every email will have an unsubscribe link.
{% endif -%}
{% if site.contact.form_action and site.contact.form_action != "" -%}
- **Contact form.** If you send a message, your name, email and message are delivered to me through a form service. I use them only to reply to you.
{% endif -%}
{% if site.contact.email and site.contact.email != "" -%}
- **Email.** If you email me, I use your message only to reply.
{% endif -%}
{% if site.shop.enabled -%}
- **Shop.** If you buy something, the payment is handled by the payment service on its own secure page. I never see or store your card number. I receive your name, shipping address and order details so I can fulfill your order, and keep them as required for tax and accounting records.
{% endif %}
I don't sell, rent or trade your information.

## Links to other sites

This site links to YouTube, Amazon and other services. When you follow a link, you are on their site and their privacy policies apply.

## Children

This site is meant for adults and is not directed at children under 13.

## Your choices

You can ask me what information I have about you, or ask me to delete it, using the [contact page]({{ '/contact/' | relative_url }}).

## Changes

If this policy changes, the date below will change too.
