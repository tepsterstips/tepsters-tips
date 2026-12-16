---
# TEMPLATE: copy this file to add a product, or use "New shop item" in Pages CMS
# (see owner-guide/HOW-TO-UPDATE.md). "published: false" keeps this example
# switched off: it never appears on the site.
published: false
title: Example product name
order: 10
featured: true                 # featured products appear first and on the home page
category: Merch                # Merch, Prints, Bookmarks, Audiobooks, Signed books, Gear from the videos...
price: "$24"
was_price: ""                  # an old price to show crossed out during a sale (optional)
sold_out: false
summary: One sentence that appears on product cards.
image: /assets/images/products/example.jpg   # upload the photo to assets/images/products/
image_alt: Describe the photo for people who can't see it.
pictures: []                   # more photos (picture + alt)
buy_links:                     # one Buy button per place to buy it
  - label: Buy now
    url: ""                    # a payment link (Stripe, Square, PayPal) or the item's page on Etsy, Shopify, Gumroad...
    style: auto                  # auto: the first button dark, the others white
    icon: cart
buy_note: ""                   # a short note under the buttons (optional)
hide_shipping_note: false      # true for downloads, e.g. audiobooks
video: ""                      # the video this item appears in: its YouTube link or id (optional)
video_title: ""                # that video's title (optional)
---
A longer description of the product: what it is, what it's made of, sizes,
and anything else a buyer should know.
