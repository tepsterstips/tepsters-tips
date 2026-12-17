"""Setup check: lists half-finished settings for Settings > Setup check in Pages CMS.

Run by .github/workflows/setup-check.yml after each save of the settings, the
policy pages or the shop items. The workflow first turns those files into one
JSON file with Ruby (the same YAML reader the site uses):

    {"config": {..._config.yml...},
     "pages": {"privacy": {...front matter...}, ...},
     "products": [{...front matter...}, ...]}

Usage: python3 tools/setup_check.py <bundle.json>

It writes _data/setup_check.yml only when the list of things to fix changes,
so an unchanged result makes no commit. It never looks anything up online.
"""

import datetime
import json
import os
import sys

STATUS_FILE = "_data/setup_check.yml"

POLICY_PAGES = [
    ("privacy", "Privacy policy"),
    ("terms", "Terms of use"),
    ("cookies", "Cookie notice"),
    ("accessibility", "Accessibility"),
    ("affiliate-disclosure", "Affiliate disclosure"),
    ("shop-policies", "Shipping, returns and refunds"),
]


def text(value):
    """A setting as stripped text; empty for missing, None or non-text."""
    if value is None or isinstance(value, (dict, list)):
        return ""
    return str(value).strip()


def on(value):
    """Switched on: like a template's `== true`."""
    return value is True or text(value).lower() in ("true", "yes", "on")


def not_off(value):
    """Not switched off: like a template's `!= false` (missing or empty counts as on)."""
    return value is not False and text(value).lower() not in ("false", "no", "off")


def section(config, name):
    value = config.get(name)
    return value if isinstance(value, dict) else {}


def find_problems(bundle):
    config = bundle.get("config") or {}
    pages = bundle.get("pages") or {}
    products = bundle.get("products") or []
    problems = []

    contact = section(config, "contact")
    if not_off(contact.get("show_email")) and not text(contact.get("email")):
        problems.append(
            "Contact: Show my email address is on, but no address is typed in. "
            "Type it in Site settings > Contact > Email address shown on the site, "
            "or turn the switch off."
        )
    # Same rules as _includes/contact-form-state.html: the form shows only with
    # another service's https:// address, a FormSubmit code, or an email address.
    form_ready = (
        text(contact.get("form_action")).startswith("https://")
        or text(contact.get("form_code")).replace(" ", "") != ""
        or "@" in text(contact.get("form_email"))
    )
    if on(contact.get("form_on")) and not form_ready:
        problems.append(
            "Contact form: it is on, but has no working address to send to, so it "
            "doesn't show. Type an email address in Site settings > Contact > Email "
            "address that receives the messages."
        )

    youtube = section(config, "youtube")
    # An empty Channel id is fine: tools/update_latest_videos.py then uses the
    # channel the site was built for. A value not starting with UC is ignored.
    channel_id = text(youtube.get("channel_id"))
    if on(youtube.get("update_latest_videos")) and channel_id and not channel_id.startswith("UC"):
        problems.append(
            "Latest videos: the Channel id under Site settings > YouTube doesn't start "
            "with UC, so it's ignored. Paste the channel id (it starts with UC; YouTube "
            "shows it under Settings, Advanced settings), not the @name or the link."
        )

    podcast = section(config, "podcast")
    # tools/update_podcast.py stops unless the feed address starts with https://
    if on(podcast.get("update_from_feed")) and not text(podcast.get("feed_url")).startswith("https://"):
        problems.append(
            "Podcast: filling in episodes from the feed is on, but the RSS feed address "
            "is empty or doesn't start with https:// . Paste it from your podcast host "
            "under Site settings > Podcast."
        )

    shop_on = on(section(config, "shop").get("enabled"))
    if shop_on:
        has_item = False
        for item in products:
            if not isinstance(item, dict):
                continue
            # Jekyll's own rule: hidden when published is false or present but empty.
            if item.get("published", True) in (None, False):
                continue
            links = item.get("buy_links") or []
            if text(item.get("buy_url")) or any(
                isinstance(l, dict) and text(l.get("url")) and not on(l.get("hide"))
                for l in links
            ):
                has_item = True
                break
        if not has_item:
            problems.append(
                "Shop: it is open, but no shop item is shown with a Buy link. Add one "
                "under Shop items, or turn off Shop is open in Site settings > Shop."
            )

    for key, label in POLICY_PAGES:
        page = pages.get(key)
        if not isinstance(page, dict):
            continue
        if key == "shop-policies" and not shop_on:
            continue  # only linked once the shop is open
        if not not_off(page.get("show_page")):
            continue
        if text(page.get("template_note")):
            problems.append(
                f"{label}: the yellow reminder box still shows at the top of the page. "
                f"Check the page, then delete the words in Reminder box at the top under Settings > "
                f"Policy pages > {label}."
            )

    return problems


def quote(value):
    return json.dumps(value, ensure_ascii=False)


def read_current():
    """The result and details already saved, to skip a rewrite when nothing changed."""
    try:
        with open(STATUS_FILE, encoding="utf-8") as f:
            lines = f.read().splitlines()
    except OSError:
        return None, None
    found = {}
    for line in lines:
        for key in ("result", "details"):
            prefix = key + ":"
            if line.startswith(prefix):
                raw = line[len(prefix):].strip()
                try:
                    found[key] = json.loads(raw)
                except ValueError:
                    found[key] = raw
    return found.get("result"), found.get("details")


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 tools/setup_check.py <bundle.json>")
    with open(sys.argv[1], encoding="utf-8") as f:
        bundle = json.load(f)

    problems = find_problems(bundle)
    if problems:
        result = "1 thing to finish" if len(problems) == 1 else f"{len(problems)} things to finish"
        details = "\n".join("- " + p for p in problems)
    else:
        result = "All clear"
        details = "Nothing half-finished in Site settings, the policy pages or the shop."

    if read_current() == (result, details):
        print("Setup check unchanged: " + result)
        return

    checked = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    os.makedirs(os.path.dirname(STATUS_FILE), exist_ok=True)
    with open(STATUS_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write("# Filled in by the site after each save of the settings, policy pages or\n")
        f.write("# shop items (.github/workflows/setup-check.yml). Changes here do nothing.\n")
        f.write(f"checked: {quote(checked)}\n")
        f.write(f"result: {quote(result)}\n")
        f.write(f"details: {quote(details)}\n")
    print("Setup check: " + result)
    if problems:
        print(details)


if __name__ == "__main__":
    main()
