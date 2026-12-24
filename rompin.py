# Rompin House content, matched to rompinhouse.my (Dec 2026).
# build_base.py calls apply() once its own data is loaded, so this file is the one place to edit
# Rompin House wording, capacity and experiences. The older Rompin text in build_base.py and
# build.py is only kept because the build patches look for it.
# Do not publish an altitude or a price here: neither is confirmed for public use.
SLEEPS, MAX = 8, 11
OCC = f'Sleeps {SLEEPS} (up to {MAX} with floor mattresses)'
CHEF = 'A speciality house chef must be arranged in advance.'

DATA = dict(
  k='/img/rompin-house/hero',
  title="Rompin House, Fraser's Hill | Hosted 1930s Colonial Bungalow",
  meta=f"Rompin House is a hosted 1930s colonial bungalow at Fraser's Hill, Pahang. Five ensuite rooms, an English garden and a herb garden kitchen. Sleeps {SLEEPS}, or up to {MAX} with floor mattresses.",
  alt="Rompin House at dusk, a 1930s colonial bungalow with white walls and leaded windows at Fraser's Hill",
  tagline='Mist in the highlands.',
  short="A 1930s colonial bungalow with five ensuite rooms and an English garden, booked as one house for one family or group. The Garden Kitchen cooks from the herb garden, and guests can pick herbs to blend their own tea.",
  intro=["Rompin House is a 1930s colonial bungalow at Fraser's Hill, with white walls, leaded windows and a tiled roof among tall trees. It has five ensuite rooms and an English garden, and is booked as one house for one family or group.",
         f"The house sleeps {SLEEPS}, or up to {MAX} with floor mattresses. Each stay includes a personal host, private housekeeping, and herb picking and tea blending. The Garden Kitchen, a speciality house chef and a private chauffeur are arranged on request."],
  type='Colonial bungalow, 1930s', signature='The Garden Kitchen',
  services='Personal host · Housekeeping · Chauffeur on request, at an extra charge',
  occ=OCC, occmax=MAX, access='About 2 hours by road from Kuala Lumpur',
  who=[("For small teams", "Corporate retreats and workshops have the whole bungalow for the stay, with a personal host and housekeeping, so the group can keep to its own agenda."),
       ("For couples", "The house to yourselves: herbs to pick for your own tea, a garden to walk, and a reading corner for slow afternoons."),
       ("For families", f"Everyone under one roof, with five ensuite rooms. Sleeps {SLEEPS} as standard, or up to {MAX} with floor mattresses.")],
  getting="Most guests drive from Kuala Lumpur by way of Kuala Kubu Bharu and the Gap, then up the hill. Allow about two hours, and longer in traffic or rain; the last stretch is a winding hill road. A private chauffeur can be arranged at an extra charge.",
  exp_title='A day at Rompin House.',
  exp_lede="Herbs to pick, tea to blend and time in the garden. Tell your host what you would like when you enquire, and it will be confirmed with you before your stay.",
  exp=[("rompin-house/tea", "A Cup of Bloom", "Herb picking and tea blending", "Walk the herb beds, choose the leaves and flowers you like, and blend them into a tea of your own.", "Tea served in floral cups beside a plated breakfast, fruit and wildflowers at Rompin House"),
       ("rompin-house/garden", "The Blossom Patch", "Our English garden", "Borders, herb beds and tall trees around the bungalow. The herbs grown here go to the kitchen and the teapot.", "Rompin House and its garden in the morning mist"),
       ("rompin-house/kitchen", "The Garden Kitchen", "Herb garden to the table", "Highland cooking shaped by the morning harvest and cooked to order. " + CHEF, "Breakfast on the kitchen counter with eggs, sausages, toast, fruit and edible flowers"),
       ("rompin-house/reading", "Slow afternoons", "A book and a pot of tea", "A green armchair, a round table and a window onto the trees, for time that is not filled in.", "A green armchair beside a round table with an open book and a teacup")],
  amen=["Five ensuite rooms: three bedrooms and two service rooms", "The Blossom Patch, our English garden", "Herb beds for picking and tea blending", "The Garden Kitchen, cooking to order on request", "Speciality house chef, arranged in advance", "Living room and dining room", "Personal host and private housekeeping", f"Floor mattresses for up to {MAX} guests", "Private chauffeur on request, at an extra charge"],
  faq=[("How many guests can stay at Rompin House?", f"Rompin House sleeps {SLEEPS} as standard, and up to {MAX} with floor mattresses. It is booked as one house for one family or group."),
       ("How are the rooms arranged?", "The main house has three bedrooms: The Rosie Room with one king bed, and The Daisy Room and The Lavender Room with two single beds each. Each can take one extra floor mattress. Two simple service rooms outside the main house have one single bed each. They suit a driver or helper, and can also be used as extra guest rooms."),
       ("Are the bathrooms ensuite?", "Yes. All five rooms have an ensuite bathroom."),
       ("What is the Garden Kitchen?", "It is the house's signature: highland cooking from the herb garden to the table, shaped by the morning harvest and cooked to order. Mention it when you enquire. " + CHEF),
       ("What can we do during our stay?", "Pick herbs and blend your own tea with A Cup of Bloom, spend time in The Blossom Patch, our English garden, or keep a slow afternoon with a book. Tell your host what you would like when you enquire."),
       ("Can we hold a retreat or workshop?", "Yes. Small corporate retreats, workshops and family gatherings are welcome, and the whole house is booked for your group."),
       ("Is a chauffeur included?", "A private chauffeur can be arranged at an extra charge. Mention it when you enquire."),
       ("What should we pack for Fraser's Hill?", "The highlands are cooler than the lowlands and mist can drift in without warning. Bring a light jacket, long trousers, a light layer for rain and shoes for walking the garden.")])

# Rompin House lines inside the shared home page FAQ: (text to find, replacement)
HOME = [
  ("(on request at Rompin House)", "(on request, at an extra charge, at Rompin House)"),
  ("At Rompin House, days follow the garden: harvest your own tea, tea tastings, journaling and drawing, garden-to-table meals, edible flowers and herbal foot baths.",
   "At Rompin House, guests can pick herbs from the garden, blend their own tea and have meals cooked from the herb garden."),
  ("Rompin House sleeps 10, or up to 15 with extra beds.", f"Rompin House sleeps {SLEEPS}, or up to {MAX} with floor mattresses."),
  ("Rompin House is a colonial bungalow at Fraser's Hill, Pahang, at 1,300 metres.", "Rompin House is a colonial bungalow at Fraser's Hill, Pahang, about two hours by road."),
]

def apply(RES, HOME_FAQ):
    r = next(x for x in RES if x['slug'] == 'rompin-house')
    r.update(DATA)
    for old, new in HOME:
        hits = [i for i, (q, a) in enumerate(HOME_FAQ) if old in a]
        if len(hits) != 1:
            raise SystemExit('rompin.py: home FAQ text not found exactly once: ' + old[:60])
        q, a = HOME_FAQ[hits[0]]
        HOME_FAQ[hits[0]] = (q, a.replace(old, new))
