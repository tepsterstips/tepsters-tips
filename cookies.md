---
title: Cookie notice
description: Cookies on the Tepsters Tips website.
permalink: /cookies/
show_page: true
updated: 2026-12-15
template_note: "This describes the site as built. If you ever add a service that sets cookies (for example an embedded video player or an advertising tool), this page and the privacy policy need updating, and you may then need a cookie consent banner."
---
**This website does not set any cookies.** That's why you don't see a cookie banner here.

- Videos open on YouTube rather than playing inside this site, so YouTube's cookies are not set while you browse here.
{%- if site.analytics.enabled != false and site.analytics.goatcounter and site.analytics.goatcounter != "" %}
- Visitor counting uses GoatCounter, which works without cookies.
{%- endif %}
- If you change the text size or contrast, or close the announcement strip at the top, your choice is saved in your browser's local storage, not in a cookie, and never leaves your device.
{%- include uses-embeds.html %}{% if uses_embeds %}
- Some pages can show a box from another website, such as a map or a player. It loads only if you click **Show it**, and that website may then set cookies of its own.
{%- endif %}{% if uses_code %}
- Some pages include a button or form from another service, such as a store or payment service. It loads with the page, and that service may set cookies of its own.
{%- endif %}
{%- if site.shop.enabled %}
- When you check out, you go to the payment service's own page, which may use cookies of its own to process the payment securely.
{%- endif %}

Other websites you visit from here, such as YouTube and Amazon, have their own cookie policies.

See the [privacy policy]({{ '/privacy/' | relative_url }}) for more.
