"""All the words on sheishome.co.uk, transcribed from the approved mockups in
SHE_Website_Page_Map_Canva_Ready_FIXED. Edit here; run build.py; the site updates.
Images are the crops made by tools/crop_assets.py (names without .webp)."""
from __future__ import annotations

import datetime
import json

CHAPTERS = [
    {"slug": "becoming", "close": "becoming-4", "name": "Becoming", "tag": "Discover what's possible", "tile": "tile-becoming", "card": "tile-becoming",
     "sub": "A deeper you is already here.", "intro": "It's time to listen, get curious and reconnect with what really matters to you.",
     "sections": [
         {"k": "What do I actually want?", "paras": ["In the busyness of everyday life, it's easy to lose touch with yourself. This is a space to pause, get honest and start asking deeper questions.", "Because change often begins with awareness."], "img": "becoming-1"},
         {"k": "Give yourself the space to explore.", "paras": ["You don't need to have all the answers. You just need to be open to the questions.", "This is about reconnecting with yourself, your values and what truly matters to you."], "img": "becoming-3"},
         {"k": "A more aligned you", "paras": ["The more you understand yourself, the easier it becomes to make choices that feel right.", "This is the beginning of a deeper, more intentional life."], "img": "becoming-4"},
     ],
     "here_img": "becoming-2",
     "here": ["you feel like something is missing", "you're going through a period of change", "you're questioning what you want", "you're ready to understand yourself better", "you're craving more meaning, alignment or fulfilment", "you want to feel more like you again"],
     "ways": {"explore": "Stories, conversations and ideas about self-discovery and intentional living.", "gather": "Experiences that help you connect, reflect and feel more like you.", "tools": "Practical resources to help you go deeper and get clearer on what you want."},
     "closing": "It starts with you."},
    {"slug": "resetting", "close": "resetting-4", "name": "Resetting", "tag": "Create space and clarity", "tile": "tile-resetting", "card": "tile-resetting",
     "sub": "Sometimes you need space to move forward.", "intro": "Step away, slow down and give yourself the time and space you need.",
     "sections": [
         {"k": "It's okay to pause.", "paras": ["You don't have to keep pushing.", "Sometimes the most productive thing you can do is stop.", "Stepping away can help you see things more clearly, reduce overwhelm and create the space you need for what's next."], "img": "resetting-1"},
         {"k": "A calmer, clearer you", "paras": ["When you give yourself space, you create room to breathe, reflect and make decisions that feel right for you.", "Resetting isn't about doing less. It's about making space for what matters."], "img": "resetting-3"},
         {"k": "From overwhelm to perspective", "paras": ["A different pace can help you see things more clearly.", "It can give you the perspective you need to move forward with more intention, more energy and a renewed sense of what you want."], "img": "resetting-4"},
     ],
     "here_img": "resetting-2",
     "here": ["you feel overwhelmed or burnt out", "you need a break from your usual routine", "you're feeling stuck or unsure", "you're craving more space, time or clarity", "you know something needs to change", "you're ready to slow down and reset"],
     "ways": {"explore": "Stories, conversations and ideas about slowing down, clarity and simpler living.", "gather": "Experiences that give you space to reflect, reset and reconnect.", "tools": "Practical resources to help you manage overwhelm and create more balance."},
     "closing": "Sometimes a break is the beginning."},
    {"slug": "blooming", "close": "blooming-4", "name": "Blooming", "tag": "Feel your life open up", "tile": "tile-blooming", "card": "tile-blooming",
     "sub": "You're not too much, you're becoming more you.", "intro": "A space to embrace who you are, celebrate your growth and let more of you into your life.",
     "sections": [
         {"k": "It's time to let more of you in.", "paras": ["You've done the inner work. You've created space. Now it's time to embrace your growth and explore what's possible.", "This is about confidence, self-expression and living more fully."], "img": "blooming-1"},
         {"k": "Grow at your own pace.", "paras": ["Blooming isn't about being perfect. It's about giving yourself permission to grow, explore and become more of who you are, in your own time, in your own way."], "img": "blooming-3"},
         {"k": "A brighter, more open you", "paras": ["When you allow yourself to bloom, new opportunities, connections and possibilities naturally start to appear.", "You don't have to do it all. You just have to keep showing up."], "img": "blooming-4"},
     ],
     "here_img": "blooming-2",
     "here": ["you're starting to feel more like yourself", "you're ready to embrace change", "you want to build more confidence", "you're excited about what's next", "you're ready to say yes to more", "you want to live a life that feels good (and true to you)"],
     "ways": {"explore": "Stories, conversations and ideas about confidence, self-expression and living more fully.", "gather": "Experiences that bring women together to celebrate growth and new possibilities.", "tools": "Practical resources to help you build confidence and take the next step."},
     "closing": "More you. That's a beautiful thing."},
    {"slug": "rising", "close": "rising-1", "name": "Rising", "tag": "Speak, act, take up space", "tile": "tile-rising", "card": "tile-rising",
     "sub": "You're ready to take up more space.", "intro": "You've found something you want. Now you're ready to trust yourself enough to go after it.",
     "sections": [
         {"k": "Maybe you're ready for more.", "paras": ["More responsibility.\nMore freedom.\nMore honesty.\nMore creativity.\nMore space.\nMore of the things you've been telling yourself you'll do \"one day.\"", "You know what you want. Or perhaps you have a pretty good idea.", "Now the question is whether you believe in yourself enough to actually go for it."], "img": "rising-1"},
         {"k": "Say it.", "h": "Sometimes rising starts with your voice.", "paras": ["Saying what you mean.\nAsking for what you want.\nSaying no when you mean no.\nSaying yes when you mean yes.\nLetting yourself be heard."], "img": "rising-3"},
         {"k": "What if you actually believed you could?", "paras": ["Not because you know exactly how it's going to work.\nNot because you're guaranteed to succeed.\nBecause you trust yourself enough to try.", "You don't need everyone else to believe in you first.\nYou need to believe in you.", "You get to decide what happens next."], "img": "rising-4"},
         {"k": "So what are you going to do?", "h": "Sometimes the biggest shift is deciding you're no longer going to wait.", "paras": ["Take the opportunity.\nHave the conversation.\nMake the decision.\nPut yourself forward.\nStart the thing.", "You don't have to know exactly how it will unfold.\nYou just have to take the first step."], "img": "", "wide": True},
     ],
     "here_img": "rising-2",
     "here": ["you've been playing it safe for longer than you'd like", "there's something you've wanted to do for ages", "you're ready to speak up about what you really want", "you're tired of waiting for someone else to give you permission", "you're ready to take a risk", "you know you're capable of more", "you're ready to trust yourself"],
     "ways": {"explore": "Stories, conversations and ideas about confidence, self-belief, voice and stepping into more.", "gather": "Experiences that bring women together to connect, challenge themselves and take up space.", "tools": "Practical resources to help you move from thinking about it to doing something about it."},
     "closing": "You don't need permission.\nYou just need to decide."},
    {"slug": "letting-go", "close": "letting-go-5", "name": "Letting Go", "tag": "Release what no longer belongs", "tile": "tile-letting-go", "card": "tile-letting-go",
     "sub": "Something is ending, and you're learning how to let it go.", "intro": "You don't have to keep carrying what no longer belongs to you. There's freedom in release.",
     "sections": [
         {"k": "What are you still carrying?", "paras": ["Sometimes you know something has run its course.", "Sometimes it's a person. A relationship. A job. A habit. A fear. A belief. An expectation.", "Sometimes you can't quite explain why you're still holding onto it.", "You just know it's taking up space that you want for something else."], "img": "letting-go-1"},
         {"k": "You don't have to carry it with you.", "paras": ["Letting go doesn't mean it didn't matter. It means you accept what it was, and choose what happens next.", "Some things need to be understood.\nSome things need to be felt.\nSome things simply need to be released."], "img": "letting-go-3"},
         {"k": "What are you ready to put down?", "paras": ["You get to decide what comes with you.", "You don't have to keep a person, a pattern, a fear or an old story simply because it's been part of your life.", "Sometimes freedom begins with deciding that something has had enough of your energy."], "img": "letting-go-4"},
         {"k": "Make room.", "paras": ["When you stop carrying what no longer belongs to you, there's room for something else.", "More energy.\nMore choice.\nMore freedom.", "And eventually, a new page."], "img": "letting-go-5"},
     ],
     "here_img": "letting-go-2",
     "here": ["something from your past still has a hold on you", "you're repeating a habit you know you want to leave behind", "you're carrying someone else's expectations", "you've outgrown a relationship, role or version of yourself", "you're ready to stop giving your energy to something that no longer belongs in your life", "you keep saying \"I know I need to let this go\""],
     "ways": {"explore": "Stories, conversations and ideas about endings, change, release and moving forward.", "gather": "Experiences that give you space to reflect, release and reconnect.", "tools": "Practical resources to help you explore what you're ready to leave behind."},
     "closing": "You don't have to take everything with you."},
    {"slug": "beginning-again", "close": "beginning-again-4", "name": "Beginning Again", "tag": "A fresh page, on your terms", "tile": "tile-beginning-again", "card": "tile-beginning-again",
     "sub": "You're starting again, perhaps differently this time.", "intro": "A fresh page. A new chapter. The freedom to create a life that feels like you.",
     "sections": [
         {"k": "There's nothing wrong with starting again.", "paras": ["Maybe something ended.\nMaybe something changed.\nMaybe you simply decided that the life you were living wasn't the life you wanted anymore.", "Starting again doesn't mean starting from scratch.\nYou bring everything you've learned with you."], "img": "beginning-again-1"},
         {"k": "You get to choose what comes with you.", "paras": ["You don't have to erase who you've been.", "Keep what you love.\nKeep what you've learned.\nKeep the parts of yourself that feel true.", "Leave the rest behind.\nAnd begin from there."], "img": "beginning-again-3"},
         {"k": "Imagine having no idea what happens next, and being completely okay with that.", "paras": ["There is something freeing about a beginning.", "You don't have to know exactly how it will unfold.\nYou get to explore.\nTry something.\nChange your mind.\nPaint another layer.\nSee what happens."], "img": "beginning-again-4"},
         {"k": "This is your page.", "paras": ["You already have the picture in your mind.", "Now you get to start creating it."], "img": "beginning-again-5"},
     ],
     "here_img": "beginning-again-2",
     "here": ["you're standing at the beginning of something unfamiliar", "you've made a decision that changes what's next", "you're creating a new life after an ending", "you've realised you want to do things differently this time", "you're excited about what's ahead, even if you don't have it all figured out", "you're ready to see what happens when you give yourself permission to begin"],
     "ways": {"explore": "Stories, conversations and ideas for new starts and new directions.", "gather": "Experiences for women stepping into something new.", "tools": "Practical resources to help you turn possibility into something real."},
     "closing": "You don't have to know exactly how it will unfold.\nYou just have to begin."},
]

CONVERSATIONS = [
    # Emily's own story. Her words and her photographs come from the page she designed
    # ("is this it?" in her pictures folder). It stops where her draft stops, at the phone call.
    {"slug": "is-this-it", "cat": "Founder conversation", "title": "Is This It?", "read": "10 min read",
     "img": "conv-isthisit", "chapter": "becoming", "has_page": True,
     "side": "isthisit-side", "main": "isthisit-main", "band": "isthisit-band"},
    {"slug": "i-left-my-career-at-42", "cat": "Career", "title": "I left my career at 42, and found myself again.", "read": "12 min read", "img": "conv-1", "chapter": "becoming", "has_page": True},
    {"slug": "until-i-became-a-mother", "cat": "Motherhood", "title": "I didn't realise how lost I felt until I became a mother.", "read": "10 min read", "img": "conv-2", "chapter": "resetting"},
    {"slug": "starting-again-at-50", "cat": "Identity", "title": "Starting again at 50, and finally choosing myself.", "read": "14 min read", "img": "conv-3", "chapter": "beginning-again"},
]
QUESTIONS = [
    {"slug": "five-years", "title": "Where do you think you'll be in five years if you keep going the way you are now?", "read": "4 min read", "img": "q-1", "chapter": "becoming"},
    {"slug": "couldnt-fail", "title": "What would you do if you knew you couldn't fail?", "read": "3 min read", "img": "q-2", "chapter": "rising"},
    {"slug": "living-or-managing", "title": "Are you living your life, or just managing it?", "read": "5 min read", "img": "q-3", "chapter": "resetting"},
]
# What a SHE gathering can be. Retreats have their own page, so they are not repeated here.
EXPERIENCES = [
    {"name": "Workshops", "sub": "Practical tools for a more intentional life.", "img": "exp-workshops", "href": "/gather/create-your-next-chapter/"},
    {"name": "Walks", "sub": "Time in nature, with conversation that goes deeper.", "img": "exp-walks", "href": "/gather/experiences/"},
    {"name": "Coffee mornings", "sub": "Casual meet-ups, real conversations.", "img": "exp-coffee", "href": "/gather/experiences/"},
    {"name": "Suppers", "sub": "A long table, good food and honest talk.", "img": "exp-suppers", "href": "/gather/experiences/"},
]
# ---------------------------------------------------------------------------------------------
# LINKS THE FOUNDER WILL ADD (website update, November 2026)
# Each one is a single line to fill in. Until it is filled, the button either goes to a working
# interim page (/join/) or, where there is none, shows plainly that it is not open yet. Nothing
# is invented and no button leads nowhere.
#   RETREATS_TALLY_URL  the Tally questionnaire behind "Register Your Interest" on the Retreats page
#   CYNC_TALLY_URL      the Tally questionnaire for Create Your Next Chapter
#   SHE_ME_FORM_URL     the embedded form for SHE + ME (if empty, the form on the page posts to the SHE list)
#   XMAS_RAFFLE_URL     where "Buy a Raffle Ticket" goes (set further down, beside the other Christmas settings)
# ---------------------------------------------------------------------------------------------
RETREATS_TALLY_URL = ""
CYNC_TALLY_URL = ""
SHE_ME_FORM_URL = ""
SHE_ME_SOURCE = "SHE + ME interest"
INTERIM_INTEREST_URL = "/join/#contact"
SHE_ME = {"url": SHE_ME_FORM_URL, "source": SHE_ME_SOURCE}
DISCOVERY_CALL_URL = "https://shop.beacons.ai/sacredhumanexperience/c1c4c05b-bca3-4be7-9797-eeb9ba9348ac"   # founder, 28 November 2026 (tracking parameters removed)       # the booking link for the complimentary 20-minute call (Tools page). Empty: the button is off and says the link is coming
SHE_ME_PAGE = {
    "title": "SHE + ME", "kicker": "Dream catcher Workshop", "lede": "Two experiences. One shared moment.",
    "date": "16 January 2027", "where": "Location not confirmed", "time": "Event time to be confirmed", "ages": "Suitable for ages 4+",
    "intro": ["What if you could give yourself a little time to dream, while creating a magical memory together?",
              "SHE + ME is a creative experience designed for two generations to enjoy both a little time for themselves and meaningful time together."],
    "cta": "Book Your Place", "hero": "sheme-card",
    "alt": "A mother laughing with her two children as they make a dream catcher together at a wooden table",
    "split_title": "A little time for SHE.\nA little time for ME.", "split_sub": "Because connection starts with having the space to be yourself, too.",
    "she_k": "The SHE experience", "she": ["A moment to pause, reflect and reconnect with the things that matter to you.",
        "You\u2019ll spend time exploring your own manifestation, setting intentions and giving some thought to the dreams and possibilities you\u2019d love to bring into your next chapter."],
    "me_k": "The ME experience", "me": ["While SHE takes her moment, ME has their own creative space.",
        "With age-appropriate activities such as drawing, colouring, creative journalling and other little projects, they\u2019ll have the freedom to explore their imagination and express themselves.",
        "Suitable for children aged 4+."],
    "together_title": "Then, it\u2019s time\nto come together.", "together_k": "The shared experience",
    "together": ["Once you\u2019ve both enjoyed your individual activities, it\u2019s time to reconnect.",
        "Together, you\u2019ll create your very own dream catcher.",
        "A chance to share ideas, get creative, work together and make something beautiful that you can take home.",
        "Not just something you\u2019ve made, but something that reminds you of the time you spent together."],
    "more_title": "A little more\nthan an afternoon.",
    "more": ["SHE + ME is about celebrating the relationship between two people, creating space for individuality and making memories along the way.",
        "Whether it\u2019s mum and daughter, grandma and granddaughter, auntie and niece, or another special pairing, everyone deserves a little time together."],
    "more_close": "Come as you are. Create separately. Reconnect together.",
    "book_k": "Your SHE + ME experience", "book_title": "Come and make a memory together.",
    "book_note": "Booking is not open yet. Leave your details and we will contact you first with the time, the location and how to book.",
    "done_title": "You are on the list", "done_note": "We will be in touch with the time, the location and how to book.",
    "form_cta": "Register Your Interest", "source": SHE_ME_SOURCE, "url": SHE_ME_FORM_URL, "form_id": "e8b9f401-583c-4835-98dd-eb4fe9016cd9",
}
TOOLS_CALL = {
    "k": "A gift from me to you", "title": "Create space for\nyour next chapter", "lead": "And now, a little gift from me to you.",
    "sub": "A complimentary 20 minute discovery call.",
    "paras": ["Sometimes, all you need is 20 minutes to pause, take a breath and put yourself first.",
              "No pressure. No expectations. Just time focused entirely on you.",
              "I\u2019ll guide you through what\u2019s on your mind, help you see things from a different perspective and uncover the obvious next steps that might be right in front of you.",
              "Because if there\u2019s one thing you can do for yourself, it\u2019s give yourself those 20 minutes."],
    "close": "You deserve that space.", "cta": "Book your complimentary 20-minute call", "url": DISCOVERY_CALL_URL,
    "pending": "Booking link coming soon",
}
EVENTS = [
    *([{"date": "Friday 18 December", "place": "The Moat House Teepee, near Alcester", "name": "The SHE Christmas Gathering",
        "sub": "An evening of connection, conversation and festive celebrations with the SHE community.",
        "img": "ev-xmas", "href": "/gather/christmas-gathering/", "cta": "View event"}]
      if datetime.date.today() <= datetime.date(2026, 12, 18) else []),
    *([{"date": "16 January 2027", "place": "Location to be confirmed", "name": "SHE + ME: Dream catcher Workshop",
        "sub": "Two experiences. One shared moment. A little time for her, a magical memory together.",
        "img": "sheme-card", "href": "/gather/she-me/", "cta": "Find out more"}]
      if datetime.date.today() <= datetime.date(2027, 1, 16) else []),
    {"date": "Coming January 2027", "place": "", "name": "Receiving, Holding & Growing",
     "sub": "Money, self-worth and sustainable abundance. Waitlist now open.",
     "img": "ev-rhg", "href": "/gather/receiving-holding-growing/", "cta": "Join the waitlist"},
    {"date": "Date to be announced", "place": "To Be Confirmed", "name": "Create Your Next Chapter",
     "sub": "A half-morning workshop with practical tools and meaningful conversation.",
     "img": "way-workshops", "href": "/gather/create-your-next-chapter/"},
    # Nothing is booking yet. These say so plainly rather than pretending there is a date.
    {"date": "Coming soon", "place": "", "name": "SHE Retreats",
     "sub": "No retreats are booking just now. Join SHE and you will hear first.",
     "img": "way-retreats", "href": "", "soon": True},
]

# SHE Coffee Conversations: the featured block at the top of Upcoming gatherings.
# Each link was confirmed by the founder against its own Beacons page on 7 October 2026 (an earlier
# pairing by list order was wrong). Towns, dates and links are the founder's, from her poster (6 October 2026); venues added 7 October 2026 (she will confirm every date, time and place before sharing the page). Each date has its
# own booking page on the SHE shop. Only what the poster and the founder state is shown: no
# venue, time or "what is included" until she supplies them for these three dates. A date drops
# off the page by itself once it has passed; when none are left the block says the next ones
# are coming soon.
_COFFEE_DATES = [
    {"on": datetime.date(2026, 11, 14), "town": "Alcester", "venue": "Lounge 26",
     "url": "https://shop.beacons.ai/sacredhumanexperience/3b40c55c-c44b-419e-8c80-1a375ac52a61"},
    {"on": datetime.date(2026, 11, 22), "town": "Stratford-upon-Avon", "venue": "Bobbys",
     "url": "https://shop.beacons.ai/sacredhumanexperience/c3c23cd9-975d-4ac9-8c10-c03f51617c0c"},
    {"on": datetime.date(2026, 11, 29), "town": "Warwick", "venue": "The Happy Witch",
     "url": "https://shop.beacons.ai/sacredhumanexperience/d5f92dc0-ec51-4f04-a138-286b0884c407"},
]
COFFEE_CONVERSATIONS = {
    "title": "Coffee Conversations",
    "strap": "A different kind of coffee morning.",
    "tagline": "Good coffee. Better questions. Conversations worth having.",
    "intro": ["A small table. A handful of carefully chosen questions. And a space where you don't have to know anyone before you arrive.",
              "Come on your own or bring someone you know."],
    "close": "You don't need to know anyone.\nYou just need to be open.",
    "find": "Find your coffee conversation",
    "what": {"k": "What it is", "title": "A space to meet and\nhave better conversations.",
             "paras": ["We all know how easy it is to fall into the usual small talk. SHE Coffee Conversations is a simple way to get beyond that and have conversations that feel more interesting, more meaningful and, at times, completely unexpected.",
                       "Some will make you laugh. Some will make you think. And sometimes, you might leave having met someone who feels like a friend you just hadn't met yet.",
                       "There's no pressure to share more than you want to. Just come, sit down and see where the conversation takes you."]},
    "steps": [("01", "Take a seat", "Come alone or bring someone you know. You'll join a small table and settle in with your coffee, tea and something sweet."),
              ("02", "Pick a question", "Choose the one that makes you lean in."),
              ("03", "Start talking", "The questions give you somewhere to start. From there, let the conversation go where it naturally wants to."),
              ("04", "See where it goes", "You might discover something new about yourself, have a conversation you weren't expecting, or simply enjoy a really lovely morning.")],
    "questions": {"k": "The questions", "title": "Options for where the\nconversation takes you.",
                  "paras": ["A carefully curated selection of questions gives you options, from light and easy to more curious and thought-provoking.",
                            "Not every question is for everyone, and that's the point. You choose what feels right in the moment.",
                            "The idea isn't to force connection. It's simply to give it a chance to happen."]},
    "notebook": {"k": "Your SHE Coffee Notebook", "title": "A notebook for\nwhat stays with you.",
                 "paras": ["Your first Coffee Conversation includes a SHE Coffee Notebook.",
                           "A place to capture the thoughts, ideas and moments you want to remember.",
                           "Inside, you'll also find your SHE Coffee Journey, a record of the conversations you've been part of and the places you've shared them."]},
    # The founder, 6 October 2026: a 90 minute session starting at 10am, so 10:00 to 11:30.
    "time": "10:00 to 11:30", "length": "90 minutes",
    "includes": ["Coffee, tea and cake", "SHE Coffee Notebook included"],
    "where": "Where would you like to join us?",
    "cta": "Book your place",
    "end": {"title": "Come as you are.", "lines": ["Come alone. Bring someone you know.", "Or simply come open to meeting someone you didn't know you were going to meet."], "cta": "Find your table"},
    "dates": [
        {"dow": d["on"].strftime("%A"), "day": d["on"].day, "mon": d["on"].strftime("%B"),
         "town": d["town"], "venue": d["venue"], "url": d["url"]}
        for d in _COFFEE_DATES if d["on"] >= datetime.date.today()
    ],
}

# ---------------------------------------------------------------------------------------------
# COFFEE CONVERSATIONS: THREE VERSIONS OF ONE PAGE, AND THE SWITCH BETWEEN THEM
#
#   The public address, /gather/coffee-conversations/, shows ONE of these, chosen by COFFEE_PAGE:
#     "soon"  the temporary Coming Soon page (templates/coffee_conversations_soon.html, COFFEE_SOON)
#     "first" the first-gathering page: the story, then Coughton Court on Friday 6 November, with
#             Warwick, Leamington Spa and Stratford-upon-Avon coming soon
#             (templates/coffee_conversations_first.html, COFFEE_FIRST)
#     "full"  the earlier full page with three towns, dates and booking cards
#             (templates/coffee_conversations.html, COFFEE_CONVERSATIONS). Kept exactly as it was.
#   The Coffee Conversations card on the Gather page and the QR code follow the same switch.
#
#   Before turning "first" on, fill in the two settings below. The build refuses to publish "first"
#   without the booking link, so a Book button can never lead nowhere.
# ---------------------------------------------------------------------------------------------
COFFEE_PAGE = "first"
COUGHTON_BOOK_URL = "https://shop.beacons.ai/sacredhumanexperience/3b40c55c-c44b-419e-8c80-1a375ac52a61"   # confirmed by the founder, 10 October 2026
WARWICK_BEACONS_FORM = ""       # the Beacons form id for Warwick's register-your-interest form
                                # (empty: Warwick shows only "Coming soon", with no register link)

COFFEE_SOON = {
    "kicker": "SHE Coffee Conversations",
    "title": "A different kind of\ncoffee morning.",
    "lines": ["Good coffee.", "Better questions.", "Conversations worth having."],
    "soon": "Coming soon",
    "soon_line": "We're currently putting the first SHE Coffee Conversations dates together.",
    "columns": [
        ("One conversation\nat a time", "You'll meet people one conversation at a time, with carefully chosen questions to get things moving."),
        ("Meaningful\nconnections", "You'll have the chance to chat, listen, switch things up and see where each conversation takes you."),
        ("Conversations\nthat go deeper", "Some questions will make you laugh. Some might make you think. And some might take you somewhere you weren't expecting."),
    ],
    "invite": "Come on your own or\nbring someone you know.",
    "open": "You don't need to know anyone.\nYou just need to be open.",
    "cta": "Join SHE",
    "cta_url": "/join/",
    "whatsapp": "Join our WhatsApp community to hear about the first dates and locations.",
    "final": "More dates and locations coming soon.",
}

# The first-gathering page. It borrows the story, steps, questions and notebook words from the full
# page's content (read only) and adds the event and the towns.
HAPPY_WITCH_BOOK_URL = "https://shop.beacons.ai/sacredhumanexperience/d5f92dc0-ec51-4f04-a138-286b0884c407"   # supplied by the founder, 20 October 2026
_EVENT_DETAILS = ["Small tables", "Coffee, tea and cake", "SHE Coffee Notebook included"]
# Each event drops off the page once its date has passed.
_FIRST_EVENTS = [e for e in (
    {"date": datetime.date(2026, 11, 6), "dow": "Fri", "day": 6, "mon": "Nov", "weekday": "Friday", "full_date": "6 November 2026",
     "time": "10:00 am to 11:30 am, 90 minutes", "venue": "Coughton Court", "area": "Warwickshire",
     "details": _EVENT_DETAILS, "price": "\u00a315", "img": "coughton-court", "url": COUGHTON_BOOK_URL, "cta": "Book this conversation"},
    {"date": datetime.date(2026, 11, 14), "dow": "Sat", "day": 14, "mon": "Nov", "weekday": "Saturday", "full_date": "14 November 2026",
     "time": "10:00 am to 11:30 am, 90 minutes", "venue": "The Happy Witch", "area": "Warwick",
     "details": _EVENT_DETAILS, "price": "\u00a315", "img": "happy-witch", "url": HAPPY_WITCH_BOOK_URL, "cta": "Book this conversation"},
) if e["date"] >= datetime.date.today()]

# ---------------------------------------------------------------------------------------------
# COFFEE CONVERSATIONS BOOKING (the "Where would you like to join us?" section)
# One row per date. The guest picks a location, then a date, then First Visit or Returning Guest, and
# "Book Your Place" opens the Beacons checkout matched to ALL THREE. A row with no link for a booking
# type never sends her anywhere: the button stays off and says that type is not open yet.
# A date drops off by itself once it has passed. To add a date, copy a row. Founder to supply: dates,
# times, venues and the two Beacons checkout links per date (one for First Visit, one for Returning).
#   {"on": datetime.date(2026, 12, 5), "loc": "Warwick", "time": "10:00 am to 11:30 am",
#    "venue": "The Happy Witch", "first_url": "https://shop.beacons.ai/...", "returning_url": "https://shop.beacons.ai/..."},
# ---------------------------------------------------------------------------------------------
CC_LOCATIONS = ["Leamington Spa", "Evesham", "Warwick", "Stratford Upon Avon"]
CC_SESSIONS = [
    # Dates and times from the founder, 25 November 2026. Beacons links (first_url for First Visit, returning_url
    # for Returning Guest) supplied by the founder, 27 November 2026. Venues supplied 28 November 2026.
    {"on": datetime.date(2026, 12, 6),  "loc": "Leamington Spa", "time": "10:00 am to 11:30 am", "venue": "Style Architects", "first_url": "https://shop.beacons.ai/sacredhumanexperience/153d714c-3c4d-452b-9604-dbd20b563475", "returning_url": "https://shop.beacons.ai/sacredhumanexperience/b77762de-8c3e-4d08-862b-adfd608dfe87"},
    {"on": datetime.date(2026, 12, 10), "loc": "Leamington Spa", "time": "7:00 pm to 8:30 pm",   "venue": "Style Architects", "first_url": "https://shop.beacons.ai/sacredhumanexperience/3cb811e9-18a6-4ff5-9834-236888c43a8b", "returning_url": "https://shop.beacons.ai/sacredhumanexperience/a0482892-a525-4a10-b69d-104bc449734e"},
    {"on": datetime.date(2026, 12, 13), "loc": "Warwick",        "time": "10:00 am to 11:30 am", "venue": "The Happy Witch", "first_url": "https://shop.beacons.ai/sacredhumanexperience/5b19bc88-b389-4da7-8412-27d6cf057067", "returning_url": "https://shop.beacons.ai/sacredhumanexperience/775dd350-2cac-4ff6-bba0-413e7ad3fd4b"},
    {"on": datetime.date(2026, 12, 16), "loc": "Evesham",        "time": "6:30 pm to 8:00 pm",   "venue": "Corn Mill Yard", "first_url": "https://shop.beacons.ai/sacredhumanexperience/0f3df01a-5624-4f5f-bdc0-08adc635ead4", "returning_url": "https://shop.beacons.ai/sacredhumanexperience/06625787-aa28-4a2e-872d-57b0be0ddc30"},
    {"on": datetime.date(2027, 1, 21),  "loc": "Evesham",        "time": "6:30 pm to 8:00 pm",   "venue": "Corn Mill Yard", "first_url": "https://shop.beacons.ai/sacredhumanexperience/8bb065c6-e2ca-4e68-97d5-f2d84153e7c2", "returning_url": "https://shop.beacons.ai/sacredhumanexperience/ab88c062-5d6a-494f-b958-af3f7b3fc376"},
]
CC_BOOKING = {
    "kicker": "Book your place",
    "title": "Where would you like\nto join us?",
    "loc_label": "Choose your location", "loc_ph": "Select a location",
    "date_label": "Choose your date", "type_label": "Is this your first visit?",
    "types": [("first", "First Visit", "I am new to SHE Coffee Conversations and my notebook is included."),
              ("returning", "Returning Guest", "I have joined before and I already have my notebook.")],
    "cta": "Book Your Place",
    "hint": "Choose a location, a date and your booking type to continue.",
    "empty": "New dates for this location are being finalised. Join SHE and you will hear first.",
    "closed": "Booking for this option is not open just yet. Join SHE and you will hear first.",
    "img": "cc-notebooks", "alt": "Three SHE Coffee Conversations notebooks on a round table beside a candle and a vase of olive leaves",
    "locations": CC_LOCATIONS,
    "sessions": [{"id": f"s{n}", "loc": s["loc"], "iso": s["on"].isoformat(), "dow": s["on"].strftime("%A"), "day": s["on"].day,
                  "mon": s["on"].strftime("%B"), "time": s["time"], "venue": s["venue"],
                  "first": s.get("first_url", ""), "returning": s.get("returning_url", "")}
                 for n, s in enumerate(sorted((x for x in CC_SESSIONS if x["on"] >= datetime.date.today()), key=lambda x: x["on"]))],
}

COFFEE_FIRST = dict(
    COFFEE_CONVERSATIONS,
    title="A different kind of\ncoffee morning.",
    reg_title="Not a Coffee Conversation near you?",
    reg_text="We\u2019d love to hear from you. Email us at hello@sheishome.co.uk and let us know where you\u2019d like to see SHE Coffee Conversations next.",
    reg_email="hello@sheishome.co.uk",
    where_note="Our first gatherings are at Coughton Court and The Happy Witch in Warwick, with more locations across Warwickshire coming soon.",
    events=_FIRST_EVENTS,
    towns=[{"name": "Leamington Spa", "href": ""},          # register link to be added later
           {"name": "Stratford-upon-Avon", "href": ""}],    # register link to be added later
)
COFFEE_WARWICK = {
    "kicker": "SHE Coffee Conversations", "title": "Warwick", "sub": "Coming soon.",
    "label": "Register your interest",
    "paras": ["We're bringing SHE Coffee Conversations to Warwick, and we'd love to know if you'd like to join us.",
              "If you'd like to be among the first to hear when tickets become available, leave your details below and we'll keep you in the loop."],
    "note": "We'll only use your details to send you updates about SHE Coffee Conversations in Warwick. No spam, just good things.",
    "form": WARWICK_BEACONS_FORM,
}

def _days(dates):
    """'14, 22 and 29 November' (or '14 November' for one date, or both months if they differ)."""
    parts = [(d["day"], d["mon"]) for d in dates]
    if not parts:            # every date has passed: nothing to list (this used to crash the build)
        return ""
    if len({m for _, m in parts}) == 1:
        days = [str(day) for day, _ in parts]
        return (days[0] if len(days) == 1 else ", ".join(days[:-1]) + " and " + days[-1]) + " " + parts[0][1]
    return ", ".join(f"{day} {m}" for day, m in parts[:-1]) + f" and {parts[-1][0]} {parts[-1][1]}"


# Upcoming gatherings, side by side: Coffee Conversations first (while any date is still ahead),
# then the workshop and the retreats. Its card takes you down to the full section and the dates.
_COFFEE_CARD_FULL = [{"date": _days(COFFEE_CONVERSATIONS["dates"]),
                      "place": " · ".join(d["town"] for d in COFFEE_CONVERSATIONS["dates"]),
                      "name": "Coffee Conversations",
                      "sub": "A different kind of coffee morning. Carefully chosen questions and real conversations.",
                      "img": "way-coffee", "href": "/gather/coffee-conversations/", "cta": "Choose your date"}]
_COFFEE_CARD_FIRST = [{"date": _days([{"day": e["day"], "mon": e["full_date"].split()[1]} for e in _FIRST_EVENTS]), "place": " · ".join(e["venue"] for e in _FIRST_EVENTS),
                       "name": "Coffee Conversations",
                       "sub": "A different kind of coffee morning. Good coffee, better questions, conversations worth having.",
                       "img": "way-coffee", "href": "/gather/coffee-conversations/", "cta": "Find out more"}] if _FIRST_EVENTS else []
# While the page is Coming Soon the card carries no dates and no towns: none are confirmed.
_COFFEE_CARD_SOON = [{"date": "New dates released", "place": "",
                      "name": "Coffee Conversations",
                      "sub": "A different kind of coffee morning. Good coffee, better questions, conversations worth having.",
                      "img": "way-coffee", "href": "/gather/coffee-conversations/", "cta": "Find out more"}]
assert COFFEE_PAGE in ("soon", "first", "full"), "COFFEE_PAGE must be 'soon', 'first' or 'full'"
assert COFFEE_PAGE != "first" or COUGHTON_BOOK_URL, "Add COUGHTON_BOOK_URL before turning the first-gathering page on"
UPCOMING = {"soon": _COFFEE_CARD_SOON,
            "first": _COFFEE_CARD_FIRST or _COFFEE_CARD_SOON,
            "full": _COFFEE_CARD_FULL if COFFEE_CONVERSATIONS["dates"] else []}[COFFEE_PAGE]
UPCOMING = UPCOMING + EVENTS



# ---------------------------------------------------------------------------------------------
# GATHERINGS ON THE HOMEPAGE, AND THE TWO NEW EVENT PAGES (founder, November 2026)
# The homepage shows three gatherings, each with its own page and its own call to action. Only what the
# founder has confirmed is shown: Receiving, Holding & Growing has NO date, venue or price, only "Coming
# January 2027" and a waitlist. The waitlist posts to the SHE mailing list with its own source, so waitlist
# sign-ups stay separate from every other source. The Christmas page's button goes to the Christmas site.
_RHG_SOURCE = "Receiving, Holding & Growing waitlist"
GATHER_XMAS = {
    "title": "The SHE\nChristmas Gathering", "tags": "Connection · Celebration · Community",
    "lede": "Join us for a little Christmas magic.",
    "intro": "An evening of connection, conversation and festive celebrations with the SHE community.",
    "cta": "Tell Me More", "cta_url": "https://www.sheishome.co.uk/christmas/",
    "hero": "ev-xmas",
    "alt": "Inside the Moat House teepee at Christmas: a burgundy velvet bow on a pole, tartan chair covers, candles and greenery on wooden tables",
    "facts": [("calendar", "18 December 2026", "7:30pm to 10:30pm"),
              ("pin", "The Moat House Teepee", "Near Alcester"),
              ("people", "An intimate gathering for like-minded women", ""),
              ("cup", "One drink and a festive buffet included", "")],
}
GATHER_RHG = {
    "title": "Receiving,\nHolding & Growing", "tags": "Money · Self-worth · Sustainable abundance",
    "lede": "A different relationship with money begins here.",
    "intro": "Explore what it means to receive with openness, hold what you create with confidence and grow your capacity for sustainable abundance.",
    "soon": "Coming January 2027",
    "cta": "Join the waitlist",
    "hero": "ev-rhg",
    "alt": "An olive branch in a speckled stone pot on a linen-covered table in soft window light",
    "stages_title": "The three stages",
    "stages": [("lotus", "01", "Receiving", "Open to opportunities, support and value."),
               ("hands", "02", "Holding", "Build trust and confidence in what you create."),
               ("sprout", "03", "Growing", "Develop your capacity for sustainable abundance.")],
    "passport_kicker": "Part of the experience",
    "passport_title": "The 90-day\nPassport to Growth",
    "passport": "The 90-day Passport to Growth is a practical tool to help you continue developing what you explore during the workshop.",
    "wait_kicker": "Coming January 2027",
    "wait_title": "Join the waitlist",
    "wait": "Be among the first to hear when bookings open. Join the waitlist for updates, event details and early access.",
    "source": _RHG_SOURCE, "form_id": "2404c6a3-5ab3-4896-841e-df526765b5f4",
    "done_title": "You are on the waitlist",
    "done_note": "We will be in touch with updates, event details and early access when bookings open.",
    "foot": "A SHE experience · Coming January 2027",
}
_coffee_card = UPCOMING[0] if UPCOMING and UPCOMING[0].get("name") == "Coffee Conversations" else None
_coffee_open = bool(_coffee_card and _coffee_card.get("date") not in ("", "Coming soon", "New dates released"))
HOME_EVENTS = [
    {"name": "Coffee Conversations", "img": "way-coffee", "href": "/gather/coffee-conversations/",
     "date": (_coffee_card or {}).get("date", "") if _coffee_open else "", "place": (_coffee_card or {}).get("place", "") if _coffee_open else "",
     "sub": "A different kind of coffee morning. Good coffee, better questions, conversations worth having.",
     "status": "New dates released", "kind": "open",
     "cta": "View upcoming dates"},
    {"name": "The SHE Christmas Gathering", "img": "ev-xmas", "href": "/gather/christmas-gathering/", "pos": "22% 50%",
     "date": "Friday 18 December", "place": "The Moat House Teepee, near Alcester",
     "sub": "An evening of connection, conversation and festive celebrations with the SHE community.",
     "status": "Tickets on sale", "kind": "open", "cta": "View event"},
    {"name": "Receiving, Holding & Growing", "img": "ev-rhg", "href": "/gather/receiving-holding-growing/",
     "date": "Coming January 2027", "place": "",
     "sub": "Explore what it means to receive with openness, hold what you create with confidence and grow your capacity for sustainable abundance.",
     "status": "Waitlist open", "kind": "waitlist", "cta": "Join the waitlist"},
]

# SHE Coffee Conversations: the card on the table carries a QR code to /coffee/. Nothing links
# to that page from the site. The six Surface questions are the founder's, from the design; the
# Explore and Go There questions are a first draft for her to approve or replace.
COFFEE_DEPTHS = [
    ("surface", "Surface", "Easy. Light. A way in."),
    ("explore", "Explore", "A little more thought.\nA little more curious."),
    ("go-there", "Go There", "More reflective.\nOnly if you want to."),
]
COFFEE_QUESTIONS = {
    "surface": [
        "What has made you smile recently?",
        "What's something you're looking forward to this season?",
        "If you could plan a perfect day for yourself tomorrow, what would it include?",
        "What's a small thing that always makes your day better?",
        "What's something you've done recently that you're proud of?",
        "Where would you go if you could take a short escape this weekend?",
        "What is the best thing that has happened this week?",
        "What do you do that always makes you feel better?",
        "Who have you been thinking about lately?",
        "What did you love as a child that you would still love now?",
        "Where do you feel most at home?",
        "What is the last thing that made you laugh properly?",
        "What is something you are glad you said yes to?",
        "What would a quiet, perfect evening look like for you?",
        "What is something small you are looking forward to this month?",
        "What's the most ridiculous thing you've ever bought?",
        "If your life had a warning label, what would it say?",
        "What's a completely irrational thing that annoys you?",
        "What's your most embarrassing fashion phase?",
        "If you could ban one everyday inconvenience forever, what would it be?",
        "What's something you do when nobody is watching?",
    ],
    "explore": [
        "What has changed about you in the last year?",
        "When do you feel most like yourself?",
        "What are you saying yes to more often, and what are you saying no to?",
        "What is something you have outgrown?",
        "What would you like more of in your life right now?",
        "Who has shaped the way you think, and how?",
        "What do you want more of this year, and what will you have to let go of?",
        "What do you know now that you wish you had known five years ago?",
        "Which part of your life would you like to feel lighter?",
        "When did you last do something for the first time?",
        "What do people come to you for?",
        "What have you been putting off, and what is it really about?",
        "What does a good day look like for you now?",
        "What are you still learning about yourself?",
        "What would you like to be known for?",
        "Tell us about a time you completely embarrassed yourself.",
        "What's the funniest thing that's ever happened to you on a night out?",
        "What's the biggest lie you've told to get out of doing something?",
        "Have you ever had a moment where you wished the ground would swallow you whole?",
        "What's the most chaotic thing you've ever done on impulse?",
        "Tell us about a time you got yourself into a situation you couldn't explain.",
    ],
    "go-there": [
        "What are you still carrying that you would like to put down?",
        "What would you do if you knew nobody would judge you for it?",
        "When did you last surprise yourself?",
        "What do you find hardest to say out loud?",
        "What would your life look like in five years if nothing changed?",
        "What do you need that you have never asked for?",
        "What have you forgiven yourself for?",
        "What would you say to the woman you were ten years ago?",
        "Where in your life are you waiting for permission?",
        "What would change if you stopped trying to be liked?",
        "What is the kindest thing anyone has said to you, and did you believe it?",
        "What are you afraid people would think if they really knew you?",
        "What is something you have never said out loud?",
        "What kind of support do you wish you had more of?",
        "What would your life look like if you fully trusted yourself?",
    ],
}


# SHE Christmas: a standalone microsite (founder's decision, November 2026). It has its own header, footer and
# addresses, is not in the main menu, the footer, the sitemap or any main-site page, and links nowhere into the
# wider SHE site. Every booking button goes to /christmas/register/, which holds a reserved space for the founder's
# Beacons embedded form. Registrations are captured by Beacons only: this site builds no form of its own.
# To switch the form on, paste the embed code Beacons gives her between the triple quotes of XMAS_BEACONS_EMBED.
XMAS_BEACONS_EMBED = """"""
XMAS_CHARITY_URL = ""
XMAS_RAFFLE_URL = "https://checkout.square.site/merchant/MLVB65ENAJTSX/checkout/G3UOMJIJT2ZTF6FGHEVOC5TQ?src=sheet"   # raffle tickets, £5 each, supplied by the founder 28 November 2026
XMAS_DATE = datetime.date(2026, 12, 18)
XMAS_REG = "https://shop.beacons.ai/sacredhumanexperience/dc908453-2059-443e-9d3d-e0ec21506f6d"   # ticket purchase link, founder, 28 November 2026. Every "Book your ticket today" button goes here; the guest-list page is no longer linked
XMAS = {
    "date_long": "18 December 2026", "weekday": "Friday", "time": "7:30 pm to 10:30 pm",
    "venue": "The Moat House Inn", "area": "Nr Alcester",
    "reg_url": XMAS_REG, "embed": XMAS_BEACONS_EMBED, "charity_url": XMAS_CHARITY_URL,
    "cta": "Book your ticket today", "cta_short": "Book your ticket today", "cta2": "Register Your Interest",
    "nav": [("The Evening", "/christmas/", "home"), ("Included", "/christmas/#included", "incl"),
            ("The Businesses", "/christmas/partners/", "partners"), ("Giving Back", "/christmas/charity/", "charity")],
    "tagline": "An evening of connection, celebration and a little Christmas magic.",
    "intro_script": "A little something\ndifferent this Christmas...",
    "intro": ["Christmas can be a wonderfully busy time, but it's easy to forget to make a little time for ourselves.",
              "SHE Christmas is an invitation to do just that.",
              "We're bringing women together for a festive evening filled with warmth, connection, good company and a little Christmas magic."],
    "intro_cta": "Discover the Christmas Experience",
    "setting_kicker": "The setting", "setting_title": "The Teepee",
    "setting": "Join us at The Moat House Inn, Nr Alcester, where their beautiful teepee creates a cosy and intimate space for an evening of connection and celebration.",
    "expect_title": "What to expect",
    "expect": [("glasses", "A festive\nwelcome"), ("people", "Conversation\nand connection"), ("gift", "Games and\nsurprises"),
               ("heart", "A charity\nraffle"), ("candle", "A cosy\nsetting")],
    "expect_cta": "What's Included in Your Ticket?",
    "includes_title": "Your ticket includes",
    "includes": [("sparkle", "The SHE Sparkle", "A welcome drink on arrival, our very own SHE Sparkle."),
                 ("plate", "A Festive Feast", "A generous buffet with a selection of delicious bites."),
                 ("treat", "A Christmas Sweet Treat", "A little festive treat to round off the food."),
                 ("mug", "Cosy Moments", "A warming hot chocolate to finish the evening."),
                 ("people", "Fun & Connection", "SHE games, surprises and plenty of time for meaningful conversation."),
                 ("gift", "A Little Gift from SHE", "A special gift from SHE, along with thoughtful keepsakes to remember the evening.")],
    "bar_title": "The Bar",
    "bar": "Fancy another drink? Additional drinks will be available to purchase separately from the venue.",
    "diet": "Have a dietary requirement or allergy? Please let us know when booking so we can discuss this with our catering team in advance.",
    "people_title": "The people behind the magic",
    "people_lede": "Meet the wonderful women and independent businesses that are helping to make SHE Christmas extra special.",
    "people_cta": "Meet the Businesses Behind the Magic",
    "giving_title": "A little giving\ngoes a long way",
    "giving": ["Our Christmas raffle will support a nominated local charity.",
               "Local businesses and individuals can contribute prizes, and raffle tickets are bought in advance through our website. If you would like to give a little more, an additional contribution is entirely optional."],
    "giving_cta": "How the raffle works",
    "faq_title": "Frequently Asked Questions",
    "faq_sub": "Everything you need to know before joining us for a special evening of connection, celebration and Christmas magic.",
    "faq_email": "hello@sheishome.co.uk",
    "faq": [
        ('calendar', 'Bookings & Tickets', [
            ('How do I book my place?', ['You can book your place through our online booking page. Simply select your ticket, complete your payment and follow the booking instructions. We can’t wait to welcome you!']),
            ('Is my ticket confirmed once payment has been made?', ['Yes! Once your booking and payment have been successfully completed, your place is secured. You’ll receive a booking confirmation by email, so please keep this for your records.']),
            ('Can I bring a friend?', ['Absolutely! We’d love you to bring a friend. Just remember that everyone attending needs their own ticket, and bookings are subject to availability.']),
            ('Can I purchase additional tickets after booking?', ['Of course, subject to availability. Simply return to the booking page and purchase any additional tickets available.']),
            ('Can I transfer my ticket to someone else?', ['Yes! If you’re unable to attend, you’re welcome to transfer your ticket to someone else. Simply notify SHE in advance with the new attendee’s full name and email address so we can update our guest list.']),
            ('Are tickets refundable?', ['Tickets are non-refundable if you change your mind or are no longer able to attend. However, you are welcome to transfer your ticket to another person by notifying us in advance. If SHE has to cancel the event, all ticket holders will receive a full refund.']),
        ]),
        ('clock', 'Cancellations & Changes', [
            ('What happens if I can no longer attend?', ['We understand that plans can change. Although tickets are non-refundable, you are welcome to transfer your place to someone else. Just contact us with their full name and email address so we can update the booking.']),
            ('What is the cancellation deadline?', ['As tickets are non-refundable, there is no cancellation deadline. If you can no longer attend, please let us know as soon as possible so we can update our guest list.']),
            ('Are there any cancellation or administration fees?', ['No. We don’t charge any additional administration or cancellation fees.']),
            ('What happens if SHE has to cancel the event?', ['If SHE needs to cancel the Christmas Gathering, all guests who have purchased tickets will receive a full refund.']),
            ('What happens if the event date or venue changes?', ['If there are any significant changes to the event date or venue, we’ll contact all registered guests directly with the updated information and explain the options available.']),
            ('What happens if someone drops out? Will their ticket become available again?', ['If someone can no longer attend, they can transfer their ticket to another person by notifying us of the new guest’s full name and email address. Any remaining availability will be reflected on our booking page.']),
        ]),
        ('plate', 'Food & Dietary Requirements', [
            ('Are food and refreshments included in my ticket?', ['Yes! Your ticket includes a welcome drink (our SHE Sparkle), a festive buffet, a Christmas sweet treat and a warming hot chocolate.']),
            ('Can I let you know about dietary requirements or allergies?', ['Absolutely! If you have any dietary requirements or allergies, please reply directly to your booking confirmation email from hello@sheishome.co.uk. This allows us to speak with our catering team in advance and make the necessary arrangements.']),
            ('Can vegetarian, vegan or other dietary options be accommodated?', ['Please let us know your requirements by replying directly to your booking confirmation email from hello@sheishome.co.uk. We’ll discuss these with our catering team and do our best to accommodate them.']),
            ('Who should I contact if I have a food allergy?', ['Please reply directly to your booking confirmation email from hello@sheishome.co.uk, including details of your allergy. If you have a serious allergy or specific concerns about ingredients or cross-contamination, please contact us as soon as possible so we can discuss this with our catering team.']),
        ]),
        ('pin', 'Location & Arrival', [
            ('Where is the event taking place?', ['We’ll be meeting at The Moat House Inn, near Alcester, in their beautiful Christmas Teepee.', 'We’ll send registered guests a further email closer to the event with more detailed arrival information.']),
            ('Is there parking available?', ['Yes! There’s plenty of parking available on site, so you won’t need to worry about finding somewhere to leave your car.']),
            ('Is parking free?', ['Yes, parking is available free of charge at the venue.']),
            ('What time should I arrive?', ['The gathering runs from 7:30pm until 10:30pm. We’d recommend arriving in good time so you can settle in, grab your welcome drink and enjoy the evening from the start.']),
            ('Will there be signs to help me find the Teepee?', ['We’ll share relevant arrival instructions with guests before the event to help you find us easily. Keep an eye on your inbox for our final reminder!']),
            ('Is the venue accessible?', ['Our event is intended to be accessible and welcoming to everyone. If you have any particular accessibility requirements or would like to discuss anything before attending, please get in touch. We’ll be happy to help.']),
        ]),
        ('glasses', 'Drinks & Refreshments', [
            ('What drinks are included in my ticket?', ['Your ticket includes our welcome drink, the SHE Sparkle, as well as a warming hot chocolate.']),
            ('Can I purchase additional drinks?', ['Absolutely! Additional drinks will be available to purchase separately from the venue’s bar throughout the evening.']),
            ('Can I bring my own drinks?', ['Please contact us before bringing any drinks to the event. Additional drinks will be available to purchase directly from the venue.']),
        ]),
        ('gift', 'The Charity Raffle', [
            ('How does the charity raffle work?', ['We’ll be hosting a special Christmas raffle featuring lovely prizes generously donated by local businesses and individuals. Raffle tickets must be bought in advance through our website, and every ticket supports BENS Groups, our nominated local charity.']),
            ('Where does the money raised go?', ['Our Christmas raffle supports BENS Groups, a local community organisation for children and families. You can read more about them on our Giving Back page.']),
            ('Can I purchase raffle tickets on the evening?', ['Raffle tickets must be purchased in advance using the link on our website or in the welcome email. Unfortunately, they won’t be available to purchase on the evening itself.']),
            ('Can I buy raffle tickets without attending the event?', ['The raffle is exclusively for guests attending the SHE Christmas Gathering, so you must be present to participate. However, if you’d still like to support our nominated charity but can’t attend, charitable donations are always welcome.']),
        ]),
        ('people', 'The Experience', [
            ('What should I wear?', ['Whatever makes you feel comfortable! There’s absolutely no dress code. You can dress up, keep it casual or add a little festive sparkle if you fancy it. The most important thing is that you feel like yourself.']),
            ('Do I need to come with someone?', ['Not at all! You’re very welcome to come on your own. In fact, many of our experiences are designed to bring people together and create new connections.']),
            ('What if I don’t know anybody?', ['That’s absolutely fine. You won’t be the only person stepping into a room of new faces. SHE is all about creating a welcoming space where women can meet, connect and feel comfortable being themselves.']),
            ('Will there be opportunities to meet new people?', ['Absolutely! Connection is at the heart of the SHE experience. There’ll be opportunities to chat, enjoy some games and surprises, share stories and hopefully leave with a few new connections.']),
            ('Is there anything I need to bring?', ['Just yourself, an open mind and an open heart! We’ve taken care of the little details, including your festive treats and a little gift from SHE. Come ready to relax, connect and enjoy the evening.']),
        ]),
    ],
    "faq_end_title": "Still have a question?", "faq_end": ["We\u2019d love to hear from you!", "If there\u2019s anything we\u2019ve not covered, or you\u2019d simply like to know a little more before booking, please don\u2019t hesitate to get in touch.", "You can email us at hello@sheishome.co.uk and we\u2019ll be more than happy to help.", "We can\u2019t wait to welcome you!"],
    "faq_sign": ["Love Always,", "Emily", "Founder of SHE"],
    "invite_title": "Your invitation",
    "invite": ["Perhaps you'll arrive knowing everyone.", "Perhaps you'll arrive not knowing a single person.", "Either way, there's a place for you."],
    "invite_close": "Come as you are. Leave with a little more.",
    # The partners page
    "partners_kicker": "SHE Christmas", "partners_title": "The people", "partners_script": "Behind the Magic",
    "partners_sub": "Meet the incredible women and independent businesses making SHE Christmas extra special.",
    "community_script": "Local, women-led\nbusinesses",
    "community": ["We're so proud to be supported by a collection of wonderful, local, women-led businesses.",
                  "Each of these amazing women is sharing their time, talent and creativity to help make this Christmas gathering a truly special experience."],
    "partners": [
        {"name": "Abi", "photo": "xmas-abi", "business": "Abi Jam Yoga",
         "story": "Abi is passionate about sharing accessible yoga with people from all walks of life and has 400+ hours of yoga training including spending time in an Indian Ashram.",
         "offer": "Abi teaches a mix of Hatha, Yin and Restorative with a somatic and functional lens.",
         "why": "Abi is Neurodivergent and understands the benefit of connecting the mind and the body and resting as a necessity rather than something to be earned."},
        {"name": "Megan Hancox", "photo": "xmas-allura", "business": "Allura Crystal",
         "story": ["Allura Crystal was created as a space for moments of self care and wellbeing, as a reminder for herself and for others.",
                   "Her inspiration comes from the beautiful Cotswolds, where she grew up and goes back to when she wants to slow down and centre herself again. It also comes from her children, nature, slow living and her background in crystal therapy and holistic treatments."],
         "raffle": "A bespoke crystal bracelet, so that someone can choose what they really need"},
        {"name": "Emily White", "photo": "xmas-emily", "business": "Integrated Healing", "handle": "@harmonisedbyemily",
         "story": ["Emily is a trained Integrated Healing practitioner, having completed her practitioner training while living in Dubai.",
                   "Her own experience with Integrated Healing sparked a passion for understanding the connection between the mind, body and subconscious. After experiencing some powerful personal breakthroughs, she felt inspired to learn the modality herself and share it with others."],
         "offer": ["Emily offers one to one Integrated Healing Balance sessions, combining kinesiology (muscle testing), energy work, subconscious reprogramming, emotional release and belief work.",
                   "Using muscle testing as a guide, sessions aim to uncover underlying emotional, mental and energetic blocks, helping clients explore patterns and beliefs that may be holding them back.",
                   "Every session is individual, working with what comes up on the day."],
         "why": ["Emily believes that sometimes the things holding us back aren't always obvious. Our subconscious beliefs, past experiences and emotional patterns can influence how we feel, think and show up in everyday life.",
                 "Having experienced the benefits of Integrated Healing herself, she is passionate about helping others reconnect with themselves, release what no longer serves them and feel lighter, clearer and more aligned.",
                 "Her philosophy is simple: sometimes we need to look a little deeper to understand what our mind and body are trying to tell us."]},
        {"name": "Rhiannon", "photo": "xmas-rhiannon", "business": "Body and Soul Therapies",
         "story": ["Rhiannon is passionate about helping people take time out of their busy lives to reconnect with themselves through the power of touch and therapeutic massage.",
                   "Through Body and Soul Therapies, she creates a welcoming space where people can slow down, switch off and prioritise their own wellbeing."],
         "offer": ["Rhiannon is a massage therapist offering treatments designed to encourage relaxation, ease physical tension and support overall wellbeing.",
                   "Her approach focuses on creating a personalised experience, recognising that everybody's body and needs are different."],
         "why": ["Rhiannon believes that looking after ourselves shouldn't be a luxury or an afterthought.",
                 "She understands the importance of taking time to nurture both body and mind, allowing ourselves the space to rest, recharge and feel good again.",
                 "Through Body and Soul Therapies, she hopes to help people make self care a regular part of their lives rather than something they only turn to when they're running on empty."]},
        {"name": "Janelle", "photo": "xmas-janelle", "business": "Style Architects",
         "story": ["Janelle is part of the team behind Style Architects, a creative and collaborative space in Leamington Spa bringing together hair, beauty and wellbeing. With a passion for creating something beyond the traditional salon experience, Janelle has helped bring together talented independent professionals in a welcoming, community-focused environment.",
                   "A confident, committed woman with a wonderfully positive energy, Janelle has a strong belief in the power of a vision and what can happen when you truly believe in it. Her determination, enthusiasm and ability to turn ideas into reality are a huge part of what makes Style Architects so special."],
         "offer": "A welcoming space for beauty, hair, wellbeing experiences and events, bringing together a collective of talented independent professionals.",
         "why": "A belief in collaboration, community and creating experiences that help people feel confident, connected and cared for. Janelle embodies the idea that when you approach something with belief, passion and commitment, incredible things can happen."},
        {"name": "Shahida", "photo": "xmas-shahida", "business": "Octubre 21st Boutique",
         "story": ["Smilie is the driving force behind Octubre 21st Boutique, a beautiful independent fashion destination bringing a little touch of French and Italian style to the local High Street. A passionate and driven businesswoman, Smilie has created a boutique that celebrates individuality, personal style and the joy of finding something truly special.",
                   "Known for her warm personality and approachable nature, she\u2019s become a familiar and friendly face in the local community, welcoming women through her doors and making shopping feel like a personal experience."],
         "offer": "A carefully curated collection of beautiful French and Italian fashion, unique clothing, statement scarves and accessories. Octubre 21st offers women the opportunity to discover something a little different, find pieces they love and express their own individual style.",
         "why": "A passion for fashion, individuality and bringing something special to the local community. Smilie believes getting dressed should be an enjoyable expression of who you are, and that every woman deserves to feel confident, beautiful and comfortable in her own style."},
    ],
    "partners_strip": "Supporting local women-led businesses",
    # The charity page
    "charity_kicker": "SHE Christmas", "charity_title": "Giving Back", "charity_script": "A Little Giving\nGoes a Long Way",
    "cause_title": "Supporting a cause close to our hearts",
    "cause": ["SHE Christmas is more than a beautiful evening together, it's also an opportunity to give back.",
              "This year, our Christmas raffle supports BENS Groups, a local community organisation that makes a real difference to children and families."],
    "charity_cols": [("gift", "The Christmas raffle", "The raffle is how SHE Christmas gives back. It will raise funds for our nominated charity."),
                     ("people", "Prizes from our community", "Local businesses and individuals are warmly invited to contribute raffle prizes."),
                     ("heart", "How you can take part", "Raffle tickets are £5 each and must be bought in advance through our website. They will not be sold at the gathering itself.")],
    "spot_k": "Our chosen charity", "spot_title": "Supporting BENS Groups",
    "spot": ["At SHE, we believe that everyone deserves to feel seen, supported, accepted and valued. That\u2019s why we\u2019re incredibly proud to be supporting BENS Groups through our Christmas fundraising raffle.",
             "We believe children are our future. And now, more than ever, it\u2019s important that we protect, nurture and champion the next generation, particularly those who see the world a little differently.",
             "The children who are creative, curious, imaginative and think outside the box. The children who might not always fit into traditional ways of learning or communicating. The ones who may have been made to feel they\u2019re not clever enough or somehow different, when in reality they\u2019re incredibly bright, capable and extraordinary individuals with so much to offer the world.",
             "Every child deserves someone who sees their potential, believes in them and gives them the space to discover who they are.",
             "This is something BENS Groups does beautifully.",
             "BENS Groups is a wonderful local community organisation dedicated to supporting children and young people, creating safe, nurturing and non judgemental spaces where they can feel understood, accepted and free to be themselves.",
             "Through their after school sessions, children are given the opportunity to explore their emotions, build confidence and self esteem, develop friendships and learn valuable tools to help them navigate anxiety, communication and everyday challenges.",
             "Using creative activities, games, arts and crafts and gentle coaching, BENS Groups helps children develop a better understanding of themselves and the world around them.",
             "But perhaps most importantly, it gives them something every child deserves: a sense of belonging.",
             "Their support doesn\u2019t stop with the children. BENS Groups also works closely with parents and families, offering a listening ear, practical guidance and support with things such as EHCPs and school advocacy.",
             "Because supporting a child often means supporting the whole family. Having someone in your corner who listens, understands and helps you navigate the challenges can make an enormous difference."],
    "why_title": "Why we\u2019re fundraising",
    "why": ["Like many small community organisations, BENS Groups is facing the increasing pressure of rising running costs.",
            "Despite this, their commitment remains unwavering: to keep their after school sessions running at a minimal cost, ensuring that children can access the support they need regardless of their family\u2019s financial circumstances.",
            "We want to help BENS Groups continue the incredible work they do within our local community."],
    "why_hl": "100% of the money raised through our Christmas raffle will go towards supporting BENS Groups and their essential running costs.",
    "why_end": "Every raffle ticket purchased will help make a difference to local children and families.",
    "raffle_big": "Buy your raffle tickets now", "raffle_price": "Each raffle ticket costs \u00a35.",
    "conf_title": "Your raffle ticket confirmation",
    "conf": ["Once you have purchased your raffle ticket through the BENS Groups booking link, you will receive an email confirmation of your purchase.",
             "Please keep this email safe as your proof of purchase. Your email confirmation is your record of your raffle ticket purchase and can be retained for reference ahead of the draw.",
             "Please remember that all raffle tickets must be purchased in advance. Tickets will not be available to purchase at the Christmas gathering."],
    "adv_title": "Please note",
    "adv": ["All raffle tickets must be purchased in advance through our website. Unfortunately, we will not be selling raffle tickets at the Christmas gathering itself.",
            "We encourage everyone wishing to participate to purchase their tickets before attending the event."],
    "close_title": "Be part of something meaningful.",
    "close": ["By supporting our Christmas raffle, you\u2019re helping us support a community organisation that is making a real difference to children and families.",
              "Because every child deserves to feel they belong. Every child deserves to have their potential recognised. And no child should miss out on the support they need.",
              "Thank you for helping SHE give something back."],
    "close_sign": ["With love", "SHE"],
    "charity_clear": "To be clear: the fundraising comes from the raffle and from any optional contributions guests choose to make. It is not taken from ticket sales.",
    "raffle_cta": "Buy a Raffle Ticket", "raffle_url": XMAS_RAFFLE_URL, "raffle_pending": "Raffle tickets opening soon",
    "charity_quote": "It's about coming together, not just to celebrate, but to support and uplift our community.",
    "charity_cta_title": "Find out more about the charity",
    "charity_cta": "Visit the charity page",
    "charity_soon": "We will share the charity's name and story here very soon.",
    # The registration page
    "reg_kicker": "SHE Christmas", "reg_title": "Join the", "reg_script": "Guest List",
    "reg_sub": "Register your interest and we'll keep you in the loop.",
    "reg_what_title": "What you're registering for",
    "reg_what": ["Registering your interest adds you to the SHE Christmas guest list. It lets us keep you updated with the details of the evening and what to do next.",
                 "Registering your interest does not, on its own, confirm a ticket or guarantee a place. We will always tell you clearly when your place is confirmed."],
    "reg_form_title": "Your details",
    "reg_soon": "The guest list form is on its way. Please check back very soon.",
    "reg_next_title": "What happens next",
    "reg_next": [("clock", "We receive your details", "Once you submit the form, your details come straight to us."),
                 ("people", "We keep you in the loop", "We will email you with the next steps for the evening."),
                 ("heart", "Your place is confirmed clearly", "We will tell you when your place is confirmed, so you are never left guessing.")],
    "reg_thanks_title": "Thank you",
    "reg_thanks": "Your details have been received. We will be in touch by email with what happens next.",
    "reg_thanks_note": "Registering your interest does not on its own confirm a ticket or guarantee a place.",
    "reg_note": "Please let us know about any dietary requirement or allergy when you register, so we can talk it through with the venue's catering team in advance.",
    "reg_give": "A note on giving: our Christmas raffle will support a nominated local charity. Raffle tickets must be bought in advance through our website, and will not be sold at the gathering itself.",
}


# SHE Coffee Conversations landing page (/coffee-conversations/): a standalone booking funnel for Instagram, Facebook,
# WhatsApp and Beacons. It has no main-site navigation. Locations and sessions are DATA, not layout:
#   * To add a town, add its name to CC_LOCATIONS (order is the order in the dropdown). A town that has a session
#     but is not listed here is added to the end of the dropdown automatically.
#   * To add a session, add a line to _COFFEE_DATES (above) with its date, town, venue and its Beacons booking link.
#     Optional keys: "places": 6 (shows "6 places left"), "full": True (marks it fully booked), and
#     "start" / "end": "10:00" / "11:30" (otherwise the standard 10:00 to 11:30 is used).
#   * A session whose date has passed disappears on its own, even before the site is rebuilt.
# Booking and payment happen on each session's Beacons page: Beacons takes the name, email and card payment and
# sends its own confirmation. This page stores no booking details, so nothing personal is held here. A session with
# no link shows "Booking opens soon" and cannot be chosen. The sign-up form at the foot posts to the SHE list with
# the source "Coffee Conversations".
CC_LOCATIONS = ["Leamington Spa", "Warwick", "Evesham"]
CC_SIGNUP_SOURCE = "Coffee Conversations"


def _cc_time(h: str) -> str:
    hh, mm = (int(x) for x in h.split(":"))
    return f"{hh % 12 or 12}:{mm:02d}{'am' if hh < 12 else 'pm'}"


def _cc_session(i, d):
    start, end = d.get("start", "10:00"), d.get("end", "11:30")
    return {"id": f"s{i}", "town": d["town"], "iso": d["on"].isoformat(),
            "day": d["on"].strftime("%A ") + str(d["on"].day) + d["on"].strftime(" %B"),
            "time": f"{_cc_time(start)} to {_cc_time(end)}", "venue": d["venue"], "url": d.get("url", ""),
            "places": d.get("places"), "full": bool(d.get("full"))}


_cc_sessions = [_cc_session(i, d) for i, d in enumerate(sorted(_COFFEE_DATES, key=lambda x: x["on"])) if d["on"] >= datetime.date.today()]
_cc_locations = CC_LOCATIONS + [t for t in dict.fromkeys(x["town"] for x in _cc_sessions) if t not in CC_LOCATIONS]
CC = {"locations": _cc_locations, "sessions": _cc_sessions, "source": CC_SIGNUP_SOURCE,
      "steps": [("pin", "01", "Choose your location", "Pick from our current Coffee Conversations locations."),
                ("calendar", "02", "Find a date that works", "Select a date and time that fits your schedule."),
                ("ticket", "03", "Book your place", "Secure your spot with a simple booking and payment."),
                ("people", "04", "Turn up, relax and connect", "Join us for a meaningful and uplifting morning with like-minded women.")]}


def page(path, template, title, description="", image="", orb=False, unlisted=False, standalone=False, **data):
    """One page. unlisted means it is reachable only by its own address: it is kept out of the
    sitemap and asks search engines not to index it. Nothing on the site links to it."""
    return {"path": path, "template": template, "title": title, "description": description,
            "image": image, "orb": orb, "unlisted": unlisted, "standalone": standalone, "data": data}


# The Scottish Hills retreat and the London Coffee Morning are not running at the moment
# (founder's decision, 21 September 2026). Their pages were removed from the site rather than
# left live with old dates; the Gather page says both are coming soon. Their words are in git
# history at commit 9286c89 if they are wanted again.

XMAS_TERMS = {'kicker': 'SHE Christmas Gathering', 'title': 'Booking Terms & Conditions', 'org': 'Sacred Human Experience (SHE)', 'email': 'hello@sheishome.co.uk', 'secs': [('1. Bookings and Payment', ['All bookings must be made through the official SHE booking page. A place is confirmed once full payment has been received and a booking confirmation has been issued.', 'Tickets are valid for one person only unless otherwise stated.']), ('2. Cancellations, Refunds and Ticket Transfers', ['Due to the nature of event planning and advance commitments to venues and suppliers, all customer bookings are considered final and tickets are non-refundable if you are unable to attend, except where a refund is required by law.', 'However, if you can no longer attend, you are welcome to transfer your ticket to a friend or another person. Please notify SHE in advance with the name of the replacement attendee so we can update our guest list.', 'If SHE has to cancel the event, ticket holders will be contacted and offered a refund of their ticket price.', 'Nothing in these terms affects your statutory consumer rights.']), ('3. Event Changes', ['SHE reserves the right to make reasonable changes to the event arrangements where necessary, including timings, catering, activities or other operational details.', 'If a significant change or cancellation occurs, attendees will be notified using the contact details provided at booking.']), ('4. Dietary Requirements and Allergies', ['Please notify us of any dietary requirements, intolerances or allergies when booking.', 'We will communicate these requirements to the venue and catering team wherever possible. However, we cannot guarantee an entirely allergen-free environment or prevent cross-contamination.', 'Guests with serious allergies should contact us before booking to discuss their requirements.']), ('5. Drinks and Refreshments', ['Your Christmas Gathering ticket includes the drinks and refreshments specified in the event listing.', 'Any additional drinks not included in your ticket can be purchased separately from the venue.', 'Please note that any additional purchases are the responsibility of the attendee.']), ('6. Charity Raffle', ['Our Christmas raffle will support a nominated local charity.', '100% of the money raised through raffle ticket sales will go towards the nominated charity.', 'We are incredibly grateful to the local businesses and individuals who have generously donated prizes.', 'Please note that raffle tickets must be purchased in advance through the designated booking link. Raffle tickets will not be available to purchase at the event.', 'We encourage guests who wish to participate to purchase their raffle tickets before attending the gathering.']), ('7. Photography and Filming', ['Photography and filming may take place during the event for SHE’s marketing and promotional purposes.', 'If you would prefer not to appear in photographs or videos, please let a member of the SHE team know when you arrive. We will respect your wishes and take reasonable steps to ensure you are not included in promotional photography or filming.']), ('8. Guest Behaviour and Safety', ['We want everyone to feel welcome, comfortable and safe.', 'All attendees are expected to treat fellow guests, venue staff and organisers with kindness and respect.', 'SHE reserves the right to ask anyone behaving inappropriately or creating an unsafe environment to leave the event, with no refund where legally permitted.']), ('9. Personal Belongings and Responsibility', ['Attendees are responsible for their own personal belongings throughout the event.', 'SHE is not responsible for loss, theft or damage to personal property, except where liability cannot legally be excluded.']), ('10. Arrival and Attendance', ['Please arrive in good time for the advertised start time.', 'If you arrive late, we will do our best to accommodate you without disrupting the experience for other guests.']), ('11. Acceptance of Terms', ['By purchasing a ticket and completing the required acceptance question at checkout, you confirm that you have read and agree to these Terms & Conditions.', 'We look forward to welcoming you to SHE.'])], 'sign': 'Sacred Human Experience (SHE)', 'site': 'www.sheishome.co.uk'}

# Website activity for visitors who arrive from the QR code (needs their consent). The numbers live in PostHog;
# TRACKER_EMBED_URL is PostHog's public "shared dashboard" link, which draws the charts on /insights/ itself.
TRACKER = {"dashboard": "https://us.posthog.com/project/707793/dashboard/2426635",
           "embed": ""}          # paste PostHog's shared-dashboard link here (Dashboard > Share) to show the charts on /insights/

from .collective import EDITIONS as COLLECTIVE_EDITIONS, LATEST as COLLECTIVE_LATEST, LANDING as COLLECTIVE_LANDING, QUOTE as COLLECTIVE_QUOTE, QUOTE_SIDE as COLLECTIVE_QUOTE_SIDE

def pages() -> list[dict]:
    out = [
        page("/", "home.html", "SHE is home. For every chapter of becoming", "A space to feel, explore, and come back to yourself. Find your chapter, gather in real life, explore conversations and journals.", "home-hero", orb=True, chapters=CHAPTERS, home_events=HOME_EVENTS),
        page("/about/", "about.html", "About SHE", "What started with a journal became an experience. Where SHE came from, and why it is about both becoming and belonging.", "about-hero", collective=COLLECTIVE_LATEST),
        page("/gather/christmas-gathering/", "gather_christmas.html", "The SHE Christmas Gathering", "An evening of connection, conversation and festive celebrations with the SHE community. 18 December 2026, The Moat House Teepee, near Alcester.", "ev-xmas", g=GATHER_XMAS),
        page("/gather/receiving-holding-growing/", "gather_rhg.html", "Receiving, Holding & Growing", "A different relationship with money begins here. Money, self-worth and sustainable abundance. Coming January 2027: join the waitlist.", "ev-rhg", g=GATHER_RHG),
        page("/gather/she-me/", "gather_sheme.html", "SHE + ME: Dream catcher Workshop", "Two experiences. One shared moment. A creative workshop for two generations: a little time for her, a little time for them, and a dream catcher to make together. 16 January 2027.", "sheme-card", g=SHE_ME_PAGE),
        page("/gather/create-your-next-chapter/", "event.html", "Create Your Next Chapter, a SHE workshop", "A half-morning workshop to help you pause, reflect and intentionally shape what's next.", "cync-group",
             ev={"kicker": "Workshop", "title": "Create Your\nNext Chapter", "tags": "Vision boarding · Manifestation · Mindset", "tags2": "Coffee. Cake. Clarity. You.",
                 "intro": "A half-morning workshop to help you pause, reflect and intentionally shape what's next, with practical tools, meaningful conversation and a supportive community of women.",
                 "hero": "cync-group", "about_img": "cync-about", "expect_img": "cync-expect", "bottom": "cync-bottom", "cta": "Register Your Interest", "cta_url": "#register", "form_id": "8f8241dd-5c24-4906-a3e0-6403431184f4",
                 "when": "More details to be released soon", "time": "", "where": "To Be Confirmed", "where_sub": "", "group": "A small, intimate group", "extra": "Coffee, tea and cake included", "price": "",
                 "about_title": "About this event", "about": ["Life moves in seasons, and sometimes we find ourselves at a turning point, not knowing exactly what's next, but feeling ready for something different.", "This workshop is an invitation to step out of the everyday, create space for yourself and explore your next chapter with intention. Through vision boarding, reflection, mindset work and meaningful conversation, you'll leave feeling clearer, more grounded and inspired about what's ahead.", "Whether you're navigating a big change or simply want to realign, this is a morning to invest in you."],
                 "expect": [("Vision boarding", "Get clear on what you want and bring your next chapter to life."), ("Mindset", "Explore what's possible and shift the beliefs that may be holding you back."), ("Meaningful conversation", "Share, listen and be inspired by like-minded women."), ("Practical tools", "Leave with clarity, intention and simple next steps.")],
                 "who": ["Women at any stage of life", "Those feeling ready for change", "Anyone who wants more clarity and direction", "Women who value honest conversation and real connection"],
                 "closing": "A morning for\na brighter you."}),
        page("/gather/retreats/", "retreats.html", "SHE Retreats", "Different places. Different experiences. Something to explore. SHE retreats are created for women who want to step away from everyday life.", "retreats-hero",
             interest_url=RETREATS_TALLY_URL or INTERIM_INTEREST_URL,
             intro=["SHE retreats are created for women who want to step away from everyday life and experience something a little different. Beautiful places. Interesting women. Space to breathe, think and reconnect. Experiences that invite you to explore what matters to you.", "And no two retreats are the same."],
             what=["Every SHE retreat is different, but they all share the same intention, to create space for something to shift. Whether it's a weekend close to home or a longer journey further afield, each retreat offers a considered combination of beauty, experience, and connection."],
             pillars=[("home", "A beautiful place", "Chosen intentionally for the experience."), ("leaf", "Something to explore", "A theme, a practice or a new perspective."), ("sun", "A SHE experience", "Thoughtfully curated and unique to each retreat."), ("people", "Real connection", "Genuine conversations and a supportive community of women."), ("heart", "Your SHE journal", "A lasting record of your experience to take home.")],
             journal="Every woman receives a SHE journal as part of the retreat experience. Choose your colour before you arrive, and make it yours, a place for thoughts, reflections, creativity and memories.",
             current=None, was_current={"name": "The Scottish Hills", "theme": "Sound · Stillness · Connection", "dates": "17 to 21 April 2026", "place": "Scottish Highlands, UK", "group": "A small group experience", "img": "scottish-about", "href": "/gather/retreats/the-scottish-hills/"}),
        page("/join/", "join.html", "Join SHE", "Come in. Stay a while. Join the SHE Letter and the community.", "join-hero", orb=True, collective=COLLECTIVE_LATEST),
        page("/chapters/", "chapters.html", "The Chapters", "Wherever you are, you belong here. Six chapters. Find the one that feels most like you.", "chapters-hero", chapters=CHAPTERS),
    ]
    if COFFEE_PAGE == "first" and WARWICK_BEACONS_FORM:
        out.append(page("/gather/coffee-conversations/warwick/", "coffee_warwick.html", "SHE Coffee Conversations in Warwick",
                        "SHE Coffee Conversations is coming to Warwick. Register your interest and we'll keep you in the loop.",
                        "warwick-castle", w=COFFEE_WARWICK))
    for c in CHAPTERS:
        out.append(page(f"/chapters/{c['slug']}/", "chapter.html", f"{c['name']}, a chapter of SHE", c["sub"], f"{c['slug']}-hero", c=c, chapters=CHAPTERS))
    out += [
        page("/explore/", "explore.html", "Explore", "Real conversations. Bigger questions. Stories, conversations and questions to make you pause, think and see something differently.", "explore-hero", conversations=CONVERSATIONS, questions=QUESTIONS),
        page("/explore/conversations/i-left-my-career-at-42/", "story.html", "I left my career at 42, and found myself again", "For years I thought I was living the dream. A good job, a steady income, a life that looked successful on paper. But underneath, I was exhausted, resentful and completely disconnected from myself.", "story-main",
             story=CONVERSATIONS[1], meta="A woman in her forties", chapter=CHAPTERS[0], questions=QUESTIONS, conversations=CONVERSATIONS,
             standfirst="For years I thought I was living the dream. A good job, a steady income, a life that looked successful on paper. But underneath, I was exhausted, resentful and completely disconnected from myself.",
             body=[
                 {"p": ["I used to be the kind of person who said yes to everything. The promotion. The longer hours. The extra responsibility. I thought that's what you were supposed to do, right? Work hard, keep progressing, be grateful.", "And for a long time, I was.", "But somewhere along the way, I stopped checking in with myself. I was so busy building a life that looked good from the outside, that I didn't notice I was slowly disappearing on the inside."]},
                 {"h": "It all came to a head one Sunday night.", "p": ["I remember sitting on the sofa, scrolling through my emails, feeling this wave of dread for the week ahead. And I just thought, I can't do this anymore. It wasn't one dramatic event, it was the realisation that I had been feeling unhappy for so long, I had almost forgotten what happy felt like."], "img": "story-mid"},
                 {"p": ["That night, I wrote a list. Not a practical to-do list, but an honest one. What do I actually want? What makes me feel alive? What would I do if I wasn't so scared?", "It was the first time in years I had allowed myself to really ask those questions.", "The answers didn't come all at once, but that night was the beginning of everything changing."]},
             ],
             sit_with=QUESTIONS[1], familiar="You might want to explore Becoming, stories, tools and guidance for women navigating change, at any stage of life."),
        page("/explore/conversations/is-this-it/", "story.html", "Is This It?",
             "Emily, founder of SHE, on leaving England, moving to Dubai, and discovering what can happen when you change your environment.",
             "isthisit-main",
             story=CONVERSATIONS[0], meta="Emily, founder of SHE", chapter=CHAPTERS[0], questions=QUESTIONS, conversations=CONVERSATIONS,
             standfirst="Emily, founder of SHE, on leaving England, moving to Dubai, and discovering what can happen when you change your environment.",
             body=[
                 {"k": "01 / The beginning", "h": "I had a good life. So why did it feel like it wasn't enough?",
                  "p": ["I was young. I was probably a little naive. And if I'm honest, there wasn't anything particularly wrong with my life. I was living in England, I had a good job, a good salary, my Mini Cooper, and I was doing makeup, which I actually enjoyed. And I could see where my life was going. That was the strange thing. It was almost like I could see the next ten or twenty years laid out in front of me. And I remember thinking: Is this it?"],
                  "quote": "It wasn't that I was unhappy. I just felt like there had to be more.",
                  "img": "isthisit-1"},
                 {"k": "02 / The opportunity", "h": "Then the phone rang.",
                  "p": ["I remember it really clearly. I was walking down a country lane, standing by a gate and looking out across a field. I was thinking about that feeling again. Then my friend called. She had an opportunity for me. It was a sales job in Dubai. Now, this was before Dubai was the place everyone seems to know about now. I honestly didn't really know anything about the UAE. So I did what seemed like the sensible thing. I researched it. And then thought: Why not go for a couple of weeks and see? What's the worst that could happen?"],
                  "img": "isthisit-2"},
             ],
             band="Sometimes the change isn't what you think it is.",
             more_to_come="More of Emily's story is coming.",
             sit_with=QUESTIONS[1],
             familiar="You might want to explore Becoming, stories, tools and guidance for women navigating change, at any stage of life."),
        page("/explore/questions/five-years/", "question.html", "Where do you think you'll be in five years if you keep going the way you are now?", "This was the question that stopped her in her tracks. Here's what she said.", "question-hero",
             q=QUESTIONS[0], meta="Anonymous", chapter=CHAPTERS[0], questions=QUESTIONS, conversations=CONVERSATIONS,
             standfirst="This was the question that stopped her in her tracks. Here's what she said.",
             body_1=["had never really thought about it. I was just getting on with things: work, family, the constant to-do list. But when I actually sat with the question, it made me feel uncomfortable. Because the honest answer was: I'd probably be exhausted. Still saying yes to things I don't really want to do. Still putting myself last.", "I realised I've been living in this cycle of being busy, thinking that means I'm doing okay. But busy isn't the same as fulfilled. I don't want to look back in five years and realise I had the chance to make a change, and I didn't take it.", "That question gave me the clarity I needed to start making different choices. It didn't give me all the answers, but it reminded me that I do have a say in what my life looks like."],
             quote="Busy isn't the same as fulfilled.",
             body_2=["I'm still figuring things out, but I'm asking myself that question more often now. It's a simple one, but it's powerful. Because it makes me take responsibility, and it reminds me that change doesn't have to be dramatic to be meaningful."]),
        page("/gather/", "gather.html", "Gather", "Come together. In real life. From intimate coffee mornings to immersive retreats, SHE Gather brings women together in cities and spaces around the world.", "gather-hero", experiences=EXPERIENCES, events=UPCOMING, coffee=COFFEE_CONVERSATIONS, she_me=SHE_ME,
             lede="Meaningful spaces. Real conversations.\nWomen, together.", intro="From intimate coffee mornings to immersive retreats, SHE Gather brings women together in cities and spaces around the world.",
             ways_note="Our gatherings are an invitation to pause, meet like-minded women and experience something meaningful, in beautiful places, and at every stage of your journey.",
             events_intro="What is coming up, and what to keep an eye out for.",
             closing_quote="Shared spaces. Brighter chapters."),
        # One public address, three versions: see the switch (COFFEE_PAGE) above.
        {"full": lambda: page("/gather/coffee-conversations/", "coffee_conversations.html", "SHE Coffee Conversations",
                              "A different kind of coffee morning. Carefully chosen questions, real conversations and a small table, in Alcester, Stratford-upon-Avon and Warwick.",
                              "coffee-hero", coffee=COFFEE_CONVERSATIONS, booking=CC_BOOKING),
         "first": lambda: page("/gather/coffee-conversations/", "coffee_conversations_first.html", "SHE Coffee Conversations",
                               "A different kind of coffee morning. Good coffee, better questions, conversations worth having. Our first gathering is at Coughton Court, Warwickshire, on Friday 6 November 2026.",
                               "coffee-hero", coffee=COFFEE_FIRST, booking=CC_BOOKING),
         "soon": lambda: page("/gather/coffee-conversations/", "coffee_conversations_soon.html", "SHE Coffee Conversations",
                              "A different kind of coffee morning. Good coffee, better questions, conversations worth having. The first dates are coming soon.",
                              "coffee-hero", soon=COFFEE_SOON)}[COFFEE_PAGE](),
        page("/gather/experiences/", "experiences.html", "SHE Experiences",
             "Unique gatherings. Real connections. Workshops, walks, suppers and conversations for women who want to feel more like themselves again.",
             "way-workshops", experiences=EXPERIENCES, events=UPCOMING,
             intro="Thoughtfully created experiences for women to learn, share, explore and feel more like themselves again. From creative workshops to nature walks, intimate suppers to powerful conversations.",
             note="Every experience is different, but each one is small, warm and unhurried, with room to think and people worth talking to.",
             expect=[("A small group", "Never a crowd. Enough people to spark something, few enough to be heard."),
                     ("Come as you are", "No preparation, no pressure, no performance."),
                     ("Something to take home", "A tool, a question or a conversation that stays with you."),
                     ("Women who get it", "Different lives, the same honesty.")],
             events_intro="What is coming up, and what to keep an eye out for.",
             closing="Shared spaces.\nBrighter chapters."),
        # Reachable only through the QR code on the table. Not in the navigation, not on any
        # page, not in the sitemap, and it asks search engines not to index it.
        page("/coffee/", "coffee.html", "SHE Coffee Conversations",
             "Choose a question, write it in your SHE notebook, and put your phone away.",
             unlisted=True,
             hero=("Start a", "better", "conversation."),
             lead="Choose a question. Put your phone away. See where the conversation goes.",
             what="A simple way to get past the usual small talk. Choose a question, write it in your SHE notebook, and see where the conversation takes you.",
             steps=[("01", "Pick your depth", "Light, curious or deep. You decide."),
                    ("02", "Pick a question", "Choose the one that makes you lean in."),
                    ("03", "Write it down", "Pop it in your SHE notebook."),
                    ("04", "Phone away", "Be present with the person in front of you.")],
             why=["No awkward icebreakers.", "No pressure to share more than you want.", "Just lovely questions and real conversation."],
             # The path at the top: one circle per step, the words and minutes shown at each point.
             trail=["Pick depth", "Pick question", "Write it down", "Phone away"],
             note="Your answer is yours. We count which questions get chosen, so we know what women are drawn to. Nothing you write is kept unless you choose to leave it.",
             depths=COFFEE_DEPTHS,
             questions_json=json.dumps(COFFEE_QUESTIONS),
             depths_json=json.dumps({k: {"name": n, "sub": s_} for k, n, s_ in COFFEE_DEPTHS})),
        # Emily's own page. Unlisted like /coffee/: nothing links to it, it is not in the sitemap and
        # it asks search engines to stay away. It shows counts and anonymous words only, never an email.
        page("/insights/", "insights.html", "Coffee Conversations, event insights",
             "What the table chose, and how it felt.", unlisted=True, tracker=TRACKER),
        # SHE Christmas, 18 December 2026: the evening, its partners and its charity.
        page("/coffee-conversations/", "coffee_landing.html", "SHE Coffee Conversations, book your place", "A different kind of coffee morning. Good coffee, better questions, conversations worth having. Choose your town and date and book your place.", "cc-hero", standalone=True, cc=CC),
        page("/collective/", "collective.html", "The SHE Collective", "Our own monthly digital publication: community, conversations, events, stories and ideas from SHE.", "ev-xmas", editions=COLLECTIVE_EDITIONS, latest=COLLECTIVE_LATEST, land=COLLECTIVE_LANDING),
        page("/collective/december-2026/", "collective_edition.html", "The SHE Collective, "+COLLECTIVE_EDITIONS[0]["month"], COLLECTIVE_EDITIONS[0]["desc"], COLLECTIVE_EDITIONS[0]["cover"], ed=COLLECTIVE_EDITIONS[0], editions=COLLECTIVE_EDITIONS, quote=COLLECTIVE_QUOTE, quote_side=COLLECTIVE_QUOTE_SIDE),
        page("/collective/november-2026/", "collective_edition.html", "The SHE Collective, "+COLLECTIVE_EDITIONS[1]["month"], COLLECTIVE_EDITIONS[1]["desc"], COLLECTIVE_EDITIONS[1]["cover"], ed=COLLECTIVE_EDITIONS[1], editions=COLLECTIVE_EDITIONS, quote=COLLECTIVE_QUOTE, quote_side=COLLECTIVE_QUOTE_SIDE),
        page("/christmas/", "christmas.html", "SHE Christmas", "An evening of connection, celebration and a little Christmas magic. 18 December 2026, The Moat House Inn, nr Alcester.", "xmas-mug", standalone=True, xm=XMAS),
        page("/christmas/partners/", "christmas_partners.html", "SHE Christmas partners, the people behind the magic", "Meet the women and independent businesses making SHE Christmas extra special.", "xmas-mug", standalone=True, xm=XMAS),
        page("/christmas-terms/", "christmas_terms.html", "Booking Terms & Conditions, SHE Christmas Gathering", "The booking terms and conditions for the SHE Christmas Gathering.", "xmas-mug", standalone=True, xm=XMAS, t=XMAS_TERMS),
        page("/christmas/charity/", "christmas_charity.html", "SHE Christmas and the charity", "The Christmas raffle will support a nominated local charity. How it works.", "xmas-mug", standalone=True, xm=XMAS),
        page("/christmas/register/", "christmas_register.html", "Join the SHE Christmas Guest List", "Register your interest in SHE Christmas, 18 December 2026, The Moat House Inn, nr Alcester.", "xmas-mug", standalone=True, xm=XMAS),
        # The founder's way in to the CRM. Unlisted like /coffee/: no link from the site, not in the sitemap.
        page("/crm/", "crm.html", "SHE Community CRM", "The founder's private journal of the women who connect with SHE.", unlisted=True),
        page("/tools/", "tools.html", "Tools", "More than a journal. A place to pause, ask better questions, notice what's changing, imagine what's possible and come back to yourself.", "tools-hero", call=TOOLS_CALL),
        page("/tools/the-becoming/", "becoming_journal.html", "The Becoming, a journal for a more intentional life", "A 24-week guided journal to help you look at your life, your patterns, your energy, your goals and what you want to change.", "becoming-product-hero"),
        page("/tools/shes-glowing/", "glowing_journal.html", "She's Glowing, a journal for pregnancy, motherhood and your own evolution", "You're not losing yourself. You're meeting yourself. A space to feel, reflect and stay connected to yourself through a chapter that changes everything.", "glowing-hero"),
        # Both physical journals are sold out. Nobody is sent to a shop that cannot sell them:
        # these pages say so, and take a name for when the next edition is ready.
        page("/tools/the-becoming/sold-out/", "soldout.html", "The Becoming is currently sold out",
             "The physical edition of The Becoming is sold out. Leave your details and we will let you know when it returns.",
             "becoming-product-hero",
             product="The Becoming", product_href="/tools/the-becoming/", source="The Becoming waiting list",
             beacons_form="c0432312-2bab-4f04-8292-d731cede8185",   # the Beacons form for this waiting list (founder, 7 October 2026)
             sub="A journal for the chapter you are becoming.",
             hero="becoming-product-hero",
             thumbs=[{"img": "tools-becoming", "alt": "The Becoming, closed"},
                     {"img": "becoming-page", "alt": "An open page of The Becoming"},
                     {"img": "becoming-inside-1", "alt": "The check in page"},
                     {"img": "becoming-physical", "alt": "The journal held in two hands"}],
             paras=["The current physical edition of The Becoming has sold out. We are working on the next edition and you can be the first to know when it is ready."],
             pillars=[("book", "Thoughtfully\ndesigned"), ("leaf", "Beautiful\nhigh quality materials"),
                      ("heart", "A companion\nthrough change"), ("sun", "Part of\nSHE Originals")],
             closer_img="becoming-page", closer_alt="An open page of The Becoming",
             closer_h="Made to return to.",
             closer="The Becoming is a journal for reflection, clarity and intentional change, made to support you through the seasons of your life with thoughtful prompts, space to write and a quiet, timeless design."),
        page("/tools/shes-glowing/sold-out/", "soldout.html", "She's Glowing is currently sold out",
             "The physical edition of She's Glowing is sold out. Leave your details and we will let you know when it returns.",
             "glowing-hero",
             product="She's Glowing", product_href="/tools/shes-glowing/", source="She's Glowing waiting list",
             register_line="Leave your details and we will let you know when this journal returns.",
             beacons_form="c59eae20-e413-4724-9637-85f601a92c3c",   # the Beacons form for this waiting list (founder, 10 October 2026)
             sub="A journal for the beginning of motherhood.",
             hero="glowing-hero",
             thumbs=[{"img": "glowing-physical", "alt": "She's Glowing, closed"},
                     {"img": "glowing-page", "alt": "A hand writing in She's Glowing"},
                     {"img": "glowing-inside", "alt": "Two open pages of She's Glowing"},
                     {"img": "glowing-cup", "alt": "A woman holding a speckled mug"}],
             paras=["The physical edition of this journal is currently sold out.",
                    "If you would like to be first to know when the next edition is available. Leave your details below."],
             pillars=[("heart", "Created for\nmotherhood"), ("leaf", "Beautiful\nhigh quality materials"),
                      ("people", "Supports your\npregnancy journey"), ("sun", "Part of\nSHE Originals")],
             closer_img="glowing-inside", closer_alt="Two open pages of She's Glowing",
             closer_h="Gentle prompts.\nMeaningful pages.",
             closer="She's Glowing is a journal for pregnancy, birth and early motherhood, with gentle prompts, space to reflect and room for whatever today looks like."),
    ]
    return out
