"""The SHE Collective: our own monthly digital publication.

One dictionary per edition. The newest edition is the first in EDITIONS and is shown as the latest;
the others are previous editions. To add an edition, add a dictionary at the top of EDITIONS (see the
December one) and give it its own slug: it gets its own page at /collective/<slug>/ and the landing
page, the Join page and the About page pick the newest one up by themselves.
Every link below was supplied by the founder. Nothing is invented.
"""
from __future__ import annotations

TALLY_FEEDBACK = "https://tally.so/r/KplPrK"
TALLY_HOSTING = "https://tally.so/r/RW5Z9P"
TALLY_CRAFT_FAIR = "https://tally.so/r/BEkLy4"
TALLY_STORY = "https://tally.so/r/jeZQrJ"
TALLY_STORY_ANON = "https://tally.so/r/4aQxE5"
EMAIL = "hello@sheishome.co.uk"
MAILTO = "mailto:" + EMAIL

QUOTE = "A community for women who are curious, open to what’s possible and ready for more."
QUOTE_SIDE = ["Real conversations", "Fresh perspectives", "Meaningful connections", "A brighter, more connected you"]

DECEMBER = {
    "slug": "december-2026", "month": "December 2026", "label": "Latest edition", "title": "December edition",
    "teaser": "A Christmas gathering, your feedback on Coffee Conversations, a craft fair idea, what’s coming in 2027 and a story worth sharing.",
    "desc": "The SHE Collective, December 2026: a little update from Emily on the Christmas Gathering, Coffee Conversations, a SHE craft fair, 2027 and stories worth sharing.",
    "bar": ["A little note from me to you", "December 2026 · Community update", "UK · UAE · Online · In person"],
    "cover": "ev-xmas", "cover_alt": "A velvet bow and candlelit tables inside the Christmas teepee",
    "note": {"hello": "Hey ladies,",
             "left": ["I wanted to share a little update on what’s been happening behind the scenes at SHE, what’s coming up and, more importantly, some exciting ideas I’d love to get your thoughts on.",
                      "It’s so lovely to see things beginning to grow and evolve. What started as an idea to bring women together is slowly becoming something much bigger."],
             "right": ["There are new conversations happening, collaborations developing and lots of ideas taking shape. It’s exciting, and I’m so grateful to everyone who has come along, supported, shared an idea or simply been part of the journey so far.",
                       "And there is plenty to look forward to in 2027.",
                       "So, here’s a little of what’s happening, what’s coming next and a few ways you can get involved..."],
             "sign": "Emily x", "image": "xmas-tree-banner", "image_alt": "Candlelight and Christmas greenery"},
    "sections": [
        {"num": "01", "title": "The SHE Christmas Gathering", "image": "xmas-teepee", "image_alt": "The Christmas teepee glowing with fairy lights",
         "blocks": [{"details": ["Friday 18 December", "7:30pm to 10:30pm", "The Moat House Teepee"],
                     "paras": ["The teepee is officially booked!",
                               "I’ve been busy putting together our Christmas gathering, and I’m really looking forward to bringing everyone together for an evening of connection, celebration and a little festive magic.",
                               "I know the ticket price might be a little more than some expected, so I wanted to share a little context. Between the teepee hire, food, drinks and all the little details, there’s quite a lot behind the scenes.",
                               "What I’m really hoping to create is an opportunity to meet new women, reconnect with familiar faces and enjoy an evening of lovely conversations."],
                     "ctas": [("Book your place", "https://www.sheishome.co.uk/christmas/", False)]}]},
        {"num": "02", "title": "Coffee Conversations", "image": "coffee-hero", "image_alt": "Two cups of coffee on a small table beside a sign reading Good People Brighter Days",
         "blocks": [{"paras": ["We’ve started taking SHE Coffee Conversations into different local spaces, and it’s been so lovely seeing women come together, sometimes without knowing a single person in the room.",
                               "For those who have attended, I’d love to hear your feedback. What have you enjoyed? Is there anything you’d change? What would you like to see more of?",
                               "I’d also love to explore having women host their own Coffee Conversations. Perhaps you have a beautiful space, a local business or simply an idea for bringing women together."],
                     "ctas": [("Share your feedback", TALLY_FEEDBACK, True), ("Explore hosting with SHE", TALLY_HOSTING, True)]}]},
        {"num": "03", "title": "SHE Craft Fair & Community Market", "image": "way-workshops", "image_alt": "Women talking and writing together at a long table",
         "blocks": [{"paras": ["I’ve been chatting with a few of the ladies about an idea I’d love to explore. What if we organised a SHE craft fair and community market?",
                               "A space where women-owned businesses, makers, creatives and local entrepreneurs could come together, showcase what they do, share their products and services and, most importantly, get to know one another.",
                               "Nothing is confirmed. Before I start looking at venues and dates, I’d love to know if there is interest.",
                               "Would you like to have a stall or showcase your business? Come along to browse, shop and network? Or both?"],
                     "ctas": [("Register your interest", TALLY_CRAFT_FAIR, True)]}]},
        {"num": "04", "title": "What’s coming in 2027?",
         "blocks": [{"h": "Receiving, Holding & Growing", "image": "ev-rhg", "image_alt": "An olive branch in a stone pot on a linen-covered table",
                     "paras": ["Our money workshop is coming in January. We’ll be exploring our relationship with money, how we receive it, how we hold it and how we create space to grow."],
                     "ctas": [("Join the waitlist", "https://www.sheishome.co.uk/gather/receiving-holding-growing/", False)]},
                    {"h": "SHE + ME", "image": "sheme-card", "image_alt": "A mother laughing with her two children as they make a dream catcher",
                     "paras": ["A new experience for two generations, with a little time for her and a magical moment together. Creating opportunities to connect, make memories and enjoy something shared.",
                              "16 January 2027."],
                     "ctas": [("Find out more", "https://www.sheishome.co.uk/gather/she-me/", False)]}]},
        {"num": "05", "title": "Stories that deserve to be heard", "image": "story-main", "image_alt": "A woman looking out over a calm sea at dusk",
         "blocks": [{"paras": ["I’d really love to start developing a SHE podcast or storytelling project.",
                               "I genuinely believe women have so many stories worth hearing: motherhood, relationships, identity, business, change and personal growth, and everything in between.",
                               "If you’d be interested in sharing your story, or being part of these conversations, I’d love to hear from you."],
                     "ctas": [("Share your story", TALLY_STORY, True), ("Share anonymously", TALLY_STORY_ANON, True)],
                     "note": "If you choose to share anonymously, your story will not be shared publicly without appropriate consent."}]},
        {"num": "06", "title": "Giving back", "image": "xmas-gift", "image_alt": "Hands holding a gift wrapped in brown paper with a velvet ribbon",
         "blocks": [{"paras": ["Through different connections and experiences, I’ve become increasingly aware of the challenges faced by children with additional needs and the families supporting them.",
                               "That’s why we’re raising money for BENS Groups, an incredible local charity doing important work in our community, through our Christmas raffle.",
                               "All of the money raised from the raffle goes directly to the charity."],
                     "ctas": [("Find out more", "https://www.sheishome.co.uk/christmas/charity/", False)]}]},
    ],
    "final": {"title": "A final note from Emily", "image": "xmas-candles-right", "image_alt": "A candle glowing beside Christmas greenery",
              "paras": ["I started SHE because I wanted to create opportunities for women to connect, experience new things and feel part of something. I don’t think we always realise how much we need those moments until we’re actually in them.",
                        "I’d love SHE to continue to be a community where we can share ideas, support one another, collaborate, discover new opportunities and create things together. And I’d love you to be part of shaping it.",
                        "Have an idea? Want to collaborate? Have a story to share? Or simply fancy coming along to something? My door is always open.",
                        "Thank you for being here and being part of this little community."],
              "sign": ["With love,", "Emily x", "SHE"]},
}

NOVEMBER = {
    "slug": "november-2026", "month": "November 2026", "label": "Our first edition", "title": "November edition",
    "teaser": "A note on where SHE began, Coffee Conversations, a podcast idea, a teaser for what’s ahead and a Christmas dinner.",
    "desc": "The SHE Collective, November 2026: our first edition. A little note from Emily on where SHE began, Coffee Conversations, the SHE podcast, retreats and a Christmas dinner.",
    "bar": ["A little note from me to you", "November 2026 · 4 min read", "UK · UAE · Online · In person"],
    "cover": "coffee-hero", "cover_alt": "Two cups of coffee on a round table beside a sign reading Good People Brighter Days",
    "note": {"hello": "Hey ladies,",
             "left": ["So, I’ve been thinking a lot about SHE lately, and I wanted to share a little more of what’s going on behind the scenes. The ideas, the plans, the things I’m excited about, and honestly, the things I’m still figuring out.",
                      "When I first started SHE, it was off the back of an event called Create Your Next Chapter. I wanted to see if women would be interested in being part of a community, and the response was incredible."],
             "right": ["It got me thinking. Maybe we’re all looking for something a little different. We can have friends, families, busy lives and plenty going on, but we’re still looking for those connections that just click. The people who challenge our thinking, encourage us to try something new, or simply make us feel a little more like ourselves.",
                       "I really believe we all need a hand to hold sometimes. And I want SHE to create more opportunities for those connections to happen."],
             "sign": "Emily x", "image": "way-coffee", "image_alt": "A coffee and a slice of cake on a table spread with photographs"},
    "sections": [
        {"num": "01", "title": "Coffee Conversations", "image": "cc-hero", "image_alt": "A cappuccino and a croissant in soft morning light",
         "blocks": [{"paras": ["This is where it all starts. The idea is simple: bring women together and create space for conversations that go a little deeper than the usual small talk.",
                               "But I’ve got bigger ideas for this, too. In the future, I’d love to create opportunities for women to host their own Coffee Conversations, bring people together in their own communities and potentially earn money doing something they enjoy.",
                               "I’m still working through the details, but imagine women all over the place creating their own little pockets of connection. I love that idea."]}]},
        {"num": "02", "title": "The SHE Podcast", "image": "story-mid", "image_alt": "A quiet table by a window",
         "blocks": [{"paras": ["I’d also love to explore a podcast where women can share their experiences, the things they’ve been through, the lessons they’ve learnt and the moments that have changed their lives.",
                               "Sometimes hearing someone else’s story is exactly what we need to feel less alone, see something differently or realise what’s possible for ourselves."],
                     "callout": ["I’d love to hear from women who might want to be guests.",
                                 "If there’s a story you’d like to share, an experience you’ve learnt from, or something you think could help another woman, email me and tell me a little about it."],
                     "ctas": [("Email Emily", MAILTO + "?subject=The%20SHE%20Podcast", False)]}]},
        {"num": "03", "title": "A little teaser...", "image": "way-retreats", "image_alt": "A rocky coastline above a calm sea",
         "blocks": [{"paras": ["I’ve also been exploring the idea of SHE retreats, and I’m starting to put some ideas together around what these could look like.",
                               "I’m really excited about the possibility of bringing women together for a little time away, new experiences, great conversations and the chance to connect in a different way.",
                               "There’s more to come on this one, but hopefully I’ll have some exciting things to share with you soon!"],
                     "tagline": "New places. New perspectives. Same great company."}]},
        {"num": "04", "title": "Shall we have a SHE Christmas dinner?", "wide": True, "image": "event-dinner", "image_alt": "A long candlelit table with women gathered for dinner",
         "kicker": "Community",
         "blocks": [{"paras": ["I’d really love to organise a pre-Christmas dinner where more of us can get together at the same time.",
                               "Coffee Conversations are intentionally small, which is lovely for getting to know people, but I think it would be so much fun to bring a bigger group together, meet some new faces, share a meal and celebrate the fact that we’ve found each other."],
                     "callout": ["Would you be interested in coming along?",
                                 "I’m putting out a little feeler to see who’s keen before I start looking at dates. If you’d like to come, just get in touch and let me know! We can explore dates that work for as many people as possible."],
                     "ctas": [("Email Emily", MAILTO + "?subject=SHE%20Christmas%20dinner", False)]}]},
    ],
    "final": {"title": "Let’s shape this together", "image": "xmas-candles-right", "image_alt": "A candle glowing in a glass holder",
              "paras": ["And while you’re getting in touch, I’d genuinely love to know what else you’d like to see from SHE.",
                        "What kinds of events would you come to? What have you been looking for that you haven’t quite found yet? Is there something you’d love to help create?"],
              "sign": ["With love,", "Emily x", "SHE"]},
}

EDITIONS = [DECEMBER, NOVEMBER]
LATEST = EDITIONS[0]

LANDING = {
    "kicker": "Community · Conversations · New experiences",
    "strap": "Our own monthly publication: a little glimpse into the world of SHE, what we’ve been creating and what’s coming next.",
    "latest_title": "The latest edition", "previous_title": "Previous editions",
    "about": "Community, conversations, events, stories and ideas, written by Emily as SHE grows.",
}
