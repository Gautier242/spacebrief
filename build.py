#!/usr/bin/env python3
"""Generate index.html from the episode data below.

To add a video: add one dict at the top of EPISODES (newest first), put its
picture in assets/img as <name>-1400.webp and <name>-800.webp, run
`python3 build.py`, then `python3 check_links.py`.
"""
from html import escape
from pathlib import Path
from urllib.parse import urlparse

FOLLOW = [
    ("Instagram", "https://www.instagram.com/spacebrief/"),
    ("TikTok", "https://www.tiktok.com/@spacebrief"),
    ("YouTube", "https://www.youtube.com/@spacebrief"),
    ("Facebook", "https://www.facebook.com/profile.php?id=61585935239602"),
]

EPISODES = [
    {
        "id": "perseverance-messages",
        "date": "January 2027",
        "topic": "Mars",
        "title": "The rover Perseverance landed on Mars. But did you know it also carried secret messages?",
        "lede": "An engineer who loves crosswords hid a message in the parachute of NASA's Perseverance rover. It was not the "
                "only message the Jet Propulsion Laboratory has sent to Mars.",
        "img": "perseverance-messages", "w": 1080, "h": 1350,
        "alt": "The orange and white parachute of the Perseverance rover, open above Mars, with the letters of its message marked.",
        "img_credit": "Perseverance's parachute, 18 February 2021: NASA/JPL-Caltech.",
        "sources": [
            ("NASA: the message in the parachute, ring by ring", "https://images.nasa.gov/details/PIA24431"),
            ("NASA: classroom activity on the parachute's code (PDF)",
             "https://www.nasa.gov/wp-content/uploads/2021/03/mars-perseverance-parachute-coding-activity.pdf"),
            ("JPL press kit: the parachute opens at about 940 mph",
             "https://www.jpl.nasa.gov/news/press_kits/mars_2020/landing/mission/"),
            ("JPL: the rover's film of its own landing",
             "https://www.jpl.nasa.gov/news/nasas-mars-perseverance-rover-provides-front-row-seat-to-landing-first-audio-recording-of-red-planet/"),
            ("AP via PBS: the engineer's interview (crosswords, about six people knew)",
             "https://www.pbs.org/newshour/science/mars-rovers-giant-parachute-carried-secret-message"),
            ("CBS News: cracked in about six hours",
             "https://www.cbsnews.com/news/nasa-mars-perseverance-rover-parachute-hidden-message-binary-code"),
            ("JPL: the motto and Theodore Roosevelt's words",
             "https://www.jpl.nasa.gov/images/pia24431-mars-decoder-ring/"),
            ("JPL: its history, from the 1930s", "https://www.jpl.nasa.gov/who-we-are/history/"),
            ("NASA: Explorer 1, built in less than three months (PDF)",
             "https://assets.science.nasa.gov/content/dam/science/missions/explorer-1/resource/E1_bookmark.pdf"),
            ("NASA: the parachute on the ground, April 2022", "https://images.nasa.gov/details/PIA25214"),
            ("JPL: Curiosity's tracks in Morse code", "https://www.jpl.nasa.gov/news/rover-leaves-tracks-in-morse-code"),
            ("JPL: five hidden gems aboard Perseverance",
             "https://www.jpl.nasa.gov/news/5-hidden-gems-are-riding-aboard-nasas-perseverance-rover"),
        ],
        "images": [
            ('The landing filmed by the spacecraft, 18 February 2021 (NASA/JPL-Caltech)',
             'https://www.youtube.com/watch?v=4czjS9h4Fpg'),
            ('The parachute and its code, our lit rings drawn over it (NASA/JPL-Caltech)',
             'https://images.nasa.gov/details/PIA24431'),
            ('The parachute on the ground, seen by the rover, April 2022 (NASA/JPL-Caltech/ASU/MSSS)',
             'https://images.nasa.gov/details/PIA25214'),
            ('The parachute on the ground, seen by the Ingenuity helicopter, April 2022 (NASA/JPL-Caltech)',
             'https://images.nasa.gov/details/PIA25219'),
            ('Theodore Roosevelt, 1904 (Pach Brothers, Library of Congress)',
             'https://commons.wikimedia.org/wiki/File:Theodore_Roosevelt_by_the_Pach_Bros.jpg'),
            ("JPL's first rocket test, 1936 (NASA/JPL-Caltech)",
             'https://www.jpl.nasa.gov/news/the-spark-of-a-new-era'),
            ('Explorer 1, control room (NASA)',
             'https://images.nasa.gov/details/5800245'),
            ('Explorer 1, launch (NASA)',
             'https://images.nasa.gov/details/0100074'),
            ("Curiosity's self-portrait (NASA/JPL-Caltech/MSSS)",
             'https://images.nasa.gov/details/PIA20844'),
            ("Curiosity's wheels, 2012 (NASA/JPL-Caltech/MSSS)",
             'https://images.nasa.gov/details/PIA16134'),
            ("Curiosity's tracks (NASA/JPL-Caltech)",
             'https://images.nasa.gov/details/PIA16112'),
            ("Curiosity's tracks in Morse code (NASA/JPL-Caltech)",
             'https://images.nasa.gov/details/PIA16111'),
            ('The plate with the names and the Sun (NASA/JPL-Caltech)',
             'https://images.nasa.gov/details/PIA23769'),
            ('The sundial (NASA/JPL-Caltech/ASU/MSSS/University of Copenhagen)',
             'https://images.nasa.gov/details/PIA24178'),
            ("The rover's 3D model, in the opening (NASA)",
             'https://science.nasa.gov/3d-resources/mars-2020-perseverance-rover/'),
            ('Sunrise from the space station, in the opening (NASA)',
             'https://images.nasa.gov/details/iss072e030246'),
        ],
        "note": "The landing film is real. The lit rings and letters are our own drawing over NASA's photo. The photo of the motto on a wall was given to us; its photographer is not known. The opening is our "
                "own composite: NASA's 3D model of the rover, lit by us, over a real sunrise seen from the space station. The "
                "radio beeps are recreated. Voice: AI version of the author's own voice. Music: Cornfield Chase, Hans Zimmer (Instagram); First Step, Hans Zimmer (Instagram); The Champion, Lux-Inspira (TikTok); Hand To God, David Simon-Baker and Roger Rocha, from the YouTube Audio Library (YouTube, Facebook).",
    },
    {
        "id": "new-year-fireworks",
        "date": "December 2026",
        "topic": "Space station",
        "title": "Hundreds of explosions, seen from space. Can you guess why?",
        "lede": "On the last evening of 2025, NASA astronaut Chris Williams was practicing night photos from a window of the "
                "space station when the city below began to twinkle: the New Year's fireworks over Baku, Azerbaijan. On "
                "board, it was still December 31st.",
        "img": "new-year-fireworks", "w": 1080, "h": 1350,
        "alt": "Baku and its bay at night, seen from the International Space Station.",
        "img_credit": "Baku from the space station, September 2023: NASA.",
        "sources": [
            ("Chris Williams' own account and film (X, January 2026)",
             "https://x.com/Astro_ChrisW/status/2008965721544372494"),
            ("NASA: the station's clocks run on Greenwich time",
             "https://www.nasa.gov/blogs/spacestation/2020/12/31/crew-exploring-life-science-before-relaxing-on-new-years-day/"),
            ("Azerbaijan Time: four hours ahead of UTC", "https://en.wikipedia.org/wiki/Azerbaijan_Time"),
            ("NASA: the station circles the Earth about every 90 minutes",
             "https://www.nasa.gov/missions/station/spot-the-station-frequently-asked-questions/"),
            ("NASA: the station travels at about five miles per second",
             "https://www.nasa.gov/international-space-station/space-station-facts-and-figures/"),
        ],
        "images": [
            ("The fireworks over Baku, real clip, slowed to half speed (NASA/Chris Williams)",
             "https://x.com/Astro_ChrisW/status/2008965721544372494"),
            ("Earth at night, 30 December 2025 (photos: NASA/Chris Williams; time lapse: Riccardo Rossi, ISAA, "
             "CC BY-NC-SA 4.0)", "https://www.youtube.com/watch?v=Mh2lXY5lhE4"),
            ("Chris Williams on board, July 2026 (NASA)", "https://images.nasa.gov/details/iss074e0812226"),
            ("Baku at night, September 2023 (NASA)", "https://images.nasa.gov/details/iss069e091732"),
            ("The space station in 2011, in the opening (NASA)", "https://images.nasa.gov/details/s133e011262"),
            ("Sunrise from the space station, in the opening (NASA)", "https://images.nasa.gov/details/iss072e030246"),
            ("Earth maps of our drawn globe (Solar System Scope, CC BY 4.0)", "https://www.solarsystemscope.com/textures/"),
        ],
        "note": "\"Hundreds\" of explosions is our own estimate from the clip. The opening is our own composite. The globe with the date line is our simplified drawing, and the return "
                "to December 31st is our own orbit calculation: about 35 minutes after Baku. The radio beeps are recreated. "
                "Voice: AI version of the author's own voice. Music: Silent Hymns, Patrick Jordan Patrikios (YouTube Audio Library).",
    },
    {
        "id": "milky-way-core",
        "date": "December 2026",
        "topic": "Milky Way",
        "title": "300 million stars, and something you can't see",
        "lede": "NASA's Roman telescope caught over 300 million stars at the heart of our galaxy in less than a day. In the "
                "middle hides a black hole as heavy as four million suns, given away by S301, the fastest star known in "
                "our galaxy: about 25,000 km per second at its closest pass.",
        "img": "milkyway-core", "w": 1080, "h": 1350,
        "alt": "A dense golden field of stars and dark dust near the center of the Milky Way.",
        "img_credit": "Heart of the Milky Way: NASA, STScI, Caltech/IPAC.",
        "sources": [
            ("NASA: Roman reveals the Milky Way's heart (300 million stars, less than a day, the black hole)",
             "https://science.nasa.gov/missions/roman-space-telescope/nasas-roman-reveals-milky-way-heart-home-of-monster-black-hole/"),
            ("ESO: S301, the fastest star known in our galaxy (speed, 8.7-year lap, lost companion)",
             "https://www.eso.org/public/news/eso2612/"),
        ],
        "images": [
            ("Film of Roman's picture (NASA, STScI, Caltech/IPAC; image processing: Alyssa Pagan, Joseph DePasquale, "
             "Robert Hurt, Dario Fadda, Maxime Rizzo; video: Scott Wiessinger)", "https://youtu.be/ese7PJWNRSg"),
            ("Orbit of S301, animation (ESO/GRAVITY collaboration/L. Calçada, CC BY 4.0)",
             "https://www.eso.org/public/videos/eso2612b/"),
            ("Black hole and the two stars, animation (ESO/L. Calçada, M. Kornmesser, CC BY 4.0)",
             "https://www.eso.org/public/videos/eso2612e/"),
            ("Sunrise from the space station, in the opening (NASA)", "https://images.nasa.gov/details/iss072e030246"),
        ],
        "note": "The opening is our own composite: Roman's picture placed on a globe, not a real planet. S301's orbit is an "
                "animation built from real observations. The black hole and the two stars are animations, cropped and "
                "slowed by us. Counting one star per second for about 9.5 years is our own calculation. The radio beeps "
                "are recreated. Voice: AI version of the author's own voice. Music: First Step, Hans Zimmer (Instagram); "
                "Outro, M83 (TikTok); Silent Hymns, Patrick Jordan Patrikios (YouTube and Facebook).",
    },
    {
        "id": "bennu-ingredients",
        "date": "December 2026",
        "topic": "Bennu",
        "title": "What was inside the asteroid dust (Bennu, part 2)",
        "lede": "NASA brought home dust from asteroid Bennu. There was no life in it, but a mix of life's ingredients: "
                "every piece needed to build RNA, 14 of the 20 amino acids life uses to make proteins, glucose, an "
                "ancient gum, and 11 minerals left by salty water that dried up on the older, bigger world Bennu came from.",
        "img": "bennu-vial", "w": 1080, "h": 1350,
        "alt": "A glass vial holding dark grains from asteroid Bennu.",
        "img_credit": "Vial of Bennu sample: NASA/Goddard.",
        "sources": [
            ("NASA: a mix of life's ingredients (amino acids, 11 minerals, no life found)",
             "https://www.nasa.gov/news-release/nasas-asteroid-bennu-sample-reveals-mix-of-lifes-ingredients/"),
            ("NIH: what RNA does in your cells",
             "https://www.genome.gov/about-genomics/educational-resources/fact-sheets/ribonucleic-acid-fact-sheet"),
            ("NASA: sugars, gum and stardust (ribose, glucose, no DNA sugar)",
             "https://www.nasa.gov/missions/osiris-rex/sugars-gum-stardust-found-in-nasas-asteroid-bennu-samples/"),
            ("NASA Earth Observatory: a network of dried lakes",
             "https://science.nasa.gov/earth/earth-observatory/a-network-of-dried-lakes-153877/"),
        ],
        "images": [
            ("Organic molecules film, animations (NASA/Goddard)", "https://svs.gsfc.nasa.gov/14774/"),
            ("Lab and microscope film, colorized salt (NASA/Goddard, Smithsonian Institution, University of Arizona)",
             "https://svs.gsfc.nasa.gov/14772/"),
            ("Glucose graphic (NASA/Goddard)", "https://svs.gsfc.nasa.gov/14932/"),
            ("The grains (NASA/Johnson)",
             "https://images.nasa.gov/details/jsc2024m000060_OSIRIS-REx_Asteroid_Sample_Pour-MP4"),
            ("Vial of Bennu (NASA/Goddard)", "https://images.nasa.gov/details/Bennu_Sample2"),
            ("Particle on a needle (NASA/University of California, Berkeley)",
             "https://www.nasa.gov/missions/osiris-rex/sugars-gum-stardust-found-in-nasas-asteroid-bennu-samples/"),
            ("What RNA is made of, for our diagram (NIH)",
             "https://www.genome.gov/genetics-glossary/RNA-Ribonucleic-Acid"),
            ("Sunrise from the space station, in the opening (NASA)", "https://images.nasa.gov/details/iss072e030246"),
            ("Bennu turning, in the opening (NASA/Goddard/University of Arizona)",
             "https://science.nasa.gov/svs/osiris-rex-asteroid-bennu-sample-site-finalists/"),
        ],
        "note": "The opening sunrise is our own composite: Bennu was never seen like this in front of Earth. Planets, "
                "molecules and collisions are animations, and the RNA diagram is ours. The particle on a needle is from "
                "Bennu, but NASA does not say it is the gum. The radio beeps are recreated. Voice: AI version of the "
                "author's own voice. Music: Cornfield Chase, Hans Zimmer (Instagram); Extraordinary Moment, Chilløut & D'Michel Leb (TikTok); Silent Hymns, Patrick Jordan "
                "Patrikios (YouTube and Facebook).",
    },
    {
        "id": "engineout",
        "date": "December 2026",
        "topic": "Starship",
        "title": "Caught with an engine that never lit",
        "lede": "On 21 December 2026 SpaceX caught Starship's giant booster back at its tower. On the way down, one of "
                "its three centre engines did not light: 12 of the 13 lit, then 5, then 2 for the last seconds, instead "
                "of 13, 5 and 3. An off-centre push turns a rocket, and this one was coming down right beside a tower.",
        "img": "engineout", "w": 1080, "h": 1350,
        "alt": "The base of the Super Heavy booster, its landing flame lighting up the smoke around it.",
        "img_credit": "Starship Flight 16 booster landing burn, 21 December 2026. Everyday Astronaut.",
        "sources": [
            ("SpaceX: Starship Flight 16", "https://www.spacex.com/launches/starship-flight-16"),
            ("Ars Technica: after Flight 16 (the engine that did not light)",
             "https://arstechnica.com/space/2026/12/is-spacexs-starship-finally-operational-yes-with-a-few-caveats/"),
            ("SpaceX webcast: booster catch (engines lit)", "https://www.youtube.com/watch?v=SEpm1x74IaE"),
            ("SpaceX: Starship Flight 14 (the normal 13, 5 and 3)", "https://www.spacex.com/launches/starship-flight-14"),
            ("NASA Glenn: the four forces on a rocket",
             "https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/four-rocket-forces/"),
            ("Universe Today: a catch passed up for safety",
             "https://www.universetoday.com/articles/spacex-launches-starship-but-passes-up-booster-catch-for-safetys-sake"),
            ("SpaceX: Starship Flight 10 (centre engine switched off on purpose, over the sea)",
             "https://www.spacex.com/launches/starship-flight-10"),
            ("US National Academy of Engineering: Lars Blackmore on precision landing",
             "https://www.naefrontiers.org/55374/Paper"),
        ],
        "images": [
            ("Everyday Astronaut: Flight 16 live stream", "https://www.youtube.com/watch?v=fMIxeBzASrA"),
            ("SpaceX webcast: liftoff and booster catch", "https://www.youtube.com/watch?v=SEpm1x74IaE"),
            ("SpaceX: the catch in 4K", "https://x.com/SpaceX/status/2135491927021932996"),
            ("SpaceX: Flight 10 film (over-the-sea shots)", "https://youtu.be/rcd_SQZDlnk"),
        ],
        "note": "Over-the-sea shots are Flight 10 (August 2025). Engine diagrams are ours; the point where the push acts "
                "is our own estimate. The National Academy of Engineering paper is by SpaceX's landing engineer, about an "
                "earlier rocket: SpaceX has not said whether this engine pattern was computed live or prepared. Voice: AI "
                "version of the author's own voice. Music: Mountains, Hans Zimmer (Instagram); Cornfield Chase, Hans Zimmer "
                "(TikTok); Aztec Empire, Jimena Contreras (YouTube and Facebook).",
    },
    {'id': 'bennu', 'date': 'December 2026', 'topic': 'Bennu', 'title': 'We touched asteroid Bennu (part 1)', 'lede': 'Bennu is an asteroid that might one day hit Earth: NASA put the chance in 2182 at about 1 in 2,700. In 2020 a NASA spacecraft went to collect a piece of it, a first for the agency. Its arm sank far deeper than expected. The sample landed in the Utah desert in 2023, and it took until January 2024 to get the box fully open.', 'img': 'bennu-global', 'w': 1280, 'h': 720, 'alt': 'The asteroid Bennu, a grey, rocky, diamond-shaped body against black space.', 'img_credit': 'Bennu: NASA/Goddard/University of Arizona.', 'sources': [('NASA JPL: the chance of an impact in 2182', 'https://www.jpl.nasa.gov/news/nasa-spacecraft-provides-insight-into-asteroid-bennus-future-orbit/'), ('NASA: the spacecraft touches Bennu (a first for the agency)', 'https://www.nasa.gov/news-release/nasas-osiris-rex-spacecraft-successfully-touches-asteroid/'), ('NASA: a surface like a ball pit', 'https://www.nasa.gov/missions/surprise-again-asteroid-bennu-reveals-its-surface-is-like-a-plastic-ball-pit/'), ('NASA mission blog: the landing and the 121.6 grams', 'https://science.nasa.gov/blogs/osiris-rex/'), ('NASA: the two stuck fasteners', 'https://science.nasa.gov/blogs/osiris-rex/2024/01/11/nasas-osiris-rex-team-clears-hurdle-to-access-remaining-bennu-sample/')], 'images': [('Touchdown, real camera (NASA/Goddard/University of Arizona)', 'https://images.nasa.gov/details/GSFC_20201021_M13745_TAG'), ('Control room, 20 October 2020 (NASA)', 'https://images.nasa.gov/details/GSFC_20201020_M13741_OSIRIS_TaG'), ('Sample lab (NASA/Johnson)', 'https://images.nasa.gov/details/OSIRIS-REx%20Asteroid%20Sample%20Curation'), ('Orbits of Bennu, visualization (NASA)', 'https://svs.gsfc.nasa.gov/14179/'), ('Touch-and-go, animation (NASA)', 'https://svs.gsfc.nasa.gov/4862/'), ('Bennu, visualization (NASA)', 'https://svs.gsfc.nasa.gov/4921/'), ('Farewell to Bennu, animation (NASA)', 'https://science.nasa.gov/svs/osiris-rex-farewell-to-bennu-animation/'), ('Sample site candidates (NASA)', 'https://science.nasa.gov/svs/osiris-rex-asteroid-bennu-sample-site-finalists/'), ('Mission film (YouTube)', 'https://www.youtube.com/watch?v=D95QeTK9bEc'), ('The crater, flyover (NASA)', 'https://images.nasa.gov/details/GSFC_20210415_M13837_Flyover'), ('The capsule in Utah (NASA)', 'https://images.nasa.gov/details/NHQ202309240006'), ('The grains (NASA/Johnson)', 'https://images.nasa.gov/details/jsc2024m000060_OSIRIS-REx_Asteroid_Sample_Pour-MP4'), ('Ball pit, stock footage (Pexels)', 'https://www.pexels.com/video/a-young-man-playing-in-a-ball-pit-12405916/')], 'note': "The opening sunrise is our own composite: Bennu was never seen like this in front of Earth, and it turns 3 times faster than in NASA's film. Orbits and outside views of the spacecraft are NASA animations. The ball pit is stock footage, for comparison. The radio beeps are recreated. Voice: AI version of the author's own voice. Music: No Time for Caution, Hans Zimmer (Instagram); Arrival to Earth, Steve Jablonsky (TikTok); Aztec Empire, Jimena Contreras (YouTube); Cinematic Journey, Global Genius (Facebook)."},
    {
        "id": "titan-huygens",
        "date": "December 2026",
        "topic": "Titan",
        "title": "Titan, the farthest landing ever made",
        "lede": "Titan, a moon of Saturn, is the only place besides Earth known to have liquids on its surface: rain, "
                "rivers and lakes, of methane and ethane. At the end of December 2004, Cassini let go of the European "
                "probe Huygens. After 20 days asleep, a timer woke it up; it fell for 2 hours and 27 minutes, touched "
                "down on something like loose, wet sand at -180 °C, and kept sending data for more than an hour.",
        "img": "titan-saturn", "w": 1080, "h": 1350,
        "alt": "Titan, an orange hazy globe with dark patches, in front of Saturn and its rings.",
        "img_credit": "Titan in front of Saturn: our own 3D, from Cassini's infrared map (NASA/JPL-Caltech/Space Science "
                      "Institute). Saturn: Solar System Scope, CC BY 4.0.",
        "sources": [
            ("NASA: Titan (rain, rivers, lakes and seas)", "https://science.nasa.gov/saturn/moons/titan/"),
            ("ESA: Huygens probe separation", "https://sci.esa.int/web/cassini-huygens/-/34956-huygens-probe-separation"),
            ("ESA: Huygens begins its final journey (20 days asleep, the timer, a signal of 1 h 08)",
             "https://www.esa.int/Newsroom/Press_Releases/Huygens_begins_its_final_journey_into_the_unknown"),
            ("ESA: The Huygens probe lands on Titan (nobody knew the terrain)",
             "https://sci.esa.int/web/education/-/45751-the-huygens-probe-lands-on-titan"),
            ("NASA: Huygens probe (the descent, the most distant landing)",
             "https://science.nasa.gov/mission/cassini/spacecraft/huygens-probe/"),
            ("ESA: Highlights of the Huygens mission (loose wet sand, ice pebbles)",
             "https://www.esa.int/articles/about-us/directorates/science/highlights-of-esa-s-huygens-mission"),
            ("DLR: Huygens on Titan (minus 180 degrees Celsius)",
             "https://www.dlr.de/en/images/2011/1/on-14-january-2005-the-huygens-atmospheric-capsule-landed-on-saturn-s-moon-titan_295"),
            ("NASA: 10 years since the Titan landing (more than an hour of data)",
             "https://www.nasa.gov/missions/cassini/nasa-and-esa-celebrate-10-years-since-titan-landing/"),
        ],
        "images": [
            ("The ground of Titan, colour added (ESA/NASA/JPL/University of Arizona)",
             "https://photojournal.jpl.nasa.gov/catalog/PIA07232"),
            ("River channels seen during the descent (ESA/NASA/JPL/University of Arizona)",
             "https://photojournal.jpl.nasa.gov/catalog/PIA08113"),
            ("Huygens leaving Cassini (NASA/JPL/Space Science Institute)",
             "https://photojournal.jpl.nasa.gov/catalog/PIA06998"),
            ("Titan in infrared, false colour (NASA/JPL-Caltech)", "https://images.nasa.gov/details/PIA21923"),
            ("Titan surface map used for our 3D (NASA/JPL-Caltech/Space Science Institute)",
             "https://images.nasa.gov/details/PIA22770"),
            ("Cassini and Huygens 3D model (NASA/Brian E. Kumanchik)",
             "https://science.nasa.gov/3d-resources/cassini-huygens-a/"),
            ("Saturn and ring textures (Solar System Scope, CC BY 4.0)", "https://www.solarsystemscope.com/textures/"),
            ("Titan touchdown, animation (NASA/JPL-Caltech)", "https://science.nasa.gov/resource/titan-touchdown/"),
            ("View from Huygens, film rebuilt from its pictures and data (NASA/JPL/ESA/University of Arizona)",
             "https://www.youtube.com/watch?v=9L471ct7YDo"),
        ],
        "note": "Titan rising, Titan with Saturn and the release of the probe are our own 3D pictures: the orange haze is "
                "added over an infrared map, and the distances at the release are shortened. The Earth horizon of the opening comes from "
                "a NASA photo taken on the International Space Station. The NASA/JPL animation is slowed down. Voice: AI "
                "version of the author's own voice. Music: Silent Hymns, Patrick Jordan Patrikios.",
    },
    {
        "id": "webb-5-years",
        "date": "December 2026",
        "topic": "James Webb Space Telescope",
        "title": "Webb, five years after its Christmas launch",
        "lede": "On Christmas morning 2021, an Ariane 5 lifted off from Kourou, French Guiana, carrying the James Webb "
                "Space Telescope. In July 2022 it sent its first full-colour images, including the Cosmic Cliffs and the "
                "Southern Ring Nebula. Then came the Pillars of Creation in October 2022 and the Sombrero galaxy in "
                "November 2024. Five years after launch, it is still looking.",
        "img": "webb-pillars", "w": 1080, "h": 1350,
        "alt": "Tall golden-brown columns of gas and dust against a deep blue sky crowded with stars.",
        "img_credit": "The Pillars of Creation seen by Webb's near-infrared camera, October 2022. NASA, ESA, CSA, STScI.",
        "sources": [
            ("NASA: Webb telescope launches to see first galaxies, distant worlds",
             "https://science.nasa.gov/missions/webb/nasas-webb-telescope-launches-to-see-first-galaxies-distant-worlds/"),
            ("NASA: Webb's first images", "https://science.nasa.gov/mission/webb/webbs-first-images/"),
            ("ESA/Webb: Webb reveals Cosmic Cliffs, glittering landscape of star birth",
             "https://esawebb.org/news/weic2205/"),
            ("NASA: Webb takes star-filled portrait of Pillars of Creation",
             "https://science.nasa.gov/missions/webb/nasas-webb-takes-star-filled-portrait-of-pillars-of-creation/"),
            ("ESA/Webb: Sombrero Galaxy dazzles in new Webb image", "https://esawebb.org/news/weic2427/"),
        ],
        "images": [
            ("Launch of Webb on Ariane 5, 25 December 2021 (Arianespace / NASA, via SciNews)",
             "https://www.youtube.com/watch?v=ViXoWdbF-Ys"),
            ("Cosmic Cliffs (NASA, ESA, CSA, STScI; camera move by VideoFromSpace)",
             "https://www.youtube.com/watch?v=5BHVo6cY8mg"),
            ("Southern Ring Nebula (NASA, ESA, CSA, STScI; camera move by VideoFromSpace)",
             "https://www.youtube.com/watch?v=yF__bm4QsUQ"),
            ("Pillars of Creation, pan (ESA/Webb)", "https://www.youtube.com/watch?v=5T5JhTLunTQ"),
            ("Sombrero galaxy, pan (ESA/Webb, CC BY 4.0)", "https://www.youtube.com/watch?v=QafTyZz9lw0"),
        ],
        "note": "Credits: Arianespace, NASA, ESA, CSA, STScI, ESA/Webb, SciNews, VideoFromSpace. The pans and zooms are "
                "camera moves across still Webb images. Music: Time, Hans Zimmer; on Facebook: hicixama, Freesound (CC0), https://freesound.org/s/518933/.",
    },
    {
        "id": "closest-full-moon-2026",
        "date": "December 2026",
        "topic": "The Moon",
        "title": "The closest full Moon since 2018",
        "lede": "The full Moon of 23 December 2026 is the closest since 2018, about 356,740 km from Earth. It is exactly "
                "full at 01:28 UTC on 24 December: still the evening of the 23rd in the Americas, 2:28 in the morning in "
                "Paris. The video then goes closer, with the pictures the four Artemis II astronauts brought back from "
                "their flight around the Moon in April 2026.",
        "img": "supermoon-soyuz", "w": 1080, "h": 1350,
        "alt": "An orange full Moon crossed by thin clouds, beside a Soyuz rocket on its launch pad at dusk.",
        "img_credit": "Full Moon beside a Soyuz rocket, Kazakhstan, 14 November 2016. NASA/Bill Ingalls.",
        "sources": [
            ("The Watchers: December's supermoon will be the closest full Moon since 2018",
             "https://watchers.news/epicenter/decembers-supermoon-will-be-the-closest-full-moon-since-2018-but-the-difference-from-a-regular-full-moon-is-subtle/"),
            ("NASA: Artemis II crew beams official Moon flyby photos to Earth",
             "https://www.nasa.gov/news-release/nasas-artemis-ii-crew-beams-official-moon-flyby-photos-to-earth"),
            ("CBS News: Artemis II photos of the Earth, the Moon and the eclipse",
             "https://www.cbsnews.com/news/artemis-ii-earthset-moon-eclipse-photos/"),
        ],
        "images": [
            ("Full Moon behind the Artemis II rocket, 1 February 2026 (NASA)",
             "https://images.nasa.gov/details/Artemis%20II%20at%20the%20pad%20Full%20Snow%20Moon%2002012026%20horizontal%20stablized"),
            ("The same night, closer (NASA)",
             "https://images.nasa.gov/details/Artemis%20II%20at%20the%20pad%20Full%20Snow%20Moon%2002012026%20vertical%20stablized"),
            ("Full Moon over Washington, 3 December 2017 (NASA/Bill Ingalls)", "https://images.nasa.gov/details/NHQ201712030002"),
            ("Super Blue Moon on the horizon, 19 August 2024 (NASA)",
             "https://images.nasa.gov/details/MAF_20240819_SuperBlueMoon01"),
            ("Full Moon behind a Soyuz rocket, Kazakhstan, 14 November 2016 (NASA/Bill Ingalls)",
             "https://images.nasa.gov/details/nhq201611140001"),
            ("Moon, Earth and eclipse, Artemis II crew (NASA, edit by VideoFromSpace)",
             "https://www.youtube.com/watch?v=q0h24qbVyNA"),
            ("Sunrise from the International Space Station (NASA)", "https://images.nasa.gov/details/iss072e030246"),
        ],
        "note": "Credits: NASA, NASA/Bill Ingalls, Artemis II crew, VideoFromSpace. None of the pictures shows the Moon of "
                "23 December 2026. The opening is a montage: a crew photo of the Moon, turned around, over a real sunrise "
                "photographed from the International Space Station. The dark sky around the eclipse was extended to fit the "
                "vertical format, and the two rocket films are sped up. Music: No Time for Caution, Hans Zimmer (Instagram, "
                "Facebook, TikTok); Silent Hymns, Patrick Jordan Patrikios (YouTube).",
    },
    {
        "id": "starship-flight-16",
        "date": "December 2026",
        "topic": "Starship",
        "title": "Starship Flight 16: up to orbit, back to the tower",
        "lede": "On 21 December 2026, Starship Flight 16 left Starbase, Texas. About six and a half minutes later "
                "its giant booster was back at the tower, caught in mid-air by its mechanical arms. The ship flew on "
                "to orbit and released 24 Starlink satellites, before heading for its own catch attempt.",
        "img": "flight16-catch", "w": 1080, "h": 1350,
        "alt": "The Super Heavy booster coming down beside the launch tower at Starbase, engines firing.",
        "img_credit": "Booster catch, Starship Flight 16, 21 December 2026. SpaceX webcast.",
        "sources": [
            ("Spaceflight Now: live coverage of Starship Flight 16",
             "https://spaceflightnow.com/2026/12/20/live-coverage-spacex-attempts-full-rocket-recovery-with-starship-flight-16/"),
            ("Starlust: Starship Flight 16 live updates",
             "https://starlust.org/live/starship-flight-16-live-updates-from-starbase-texas-as-spacex-makes-2nd-attempt-to-catch-both-stages-mxw99b0k/"),
        ],
        "images": [
            ("Everyday Astronaut: Flight 16 live stream", "https://www.youtube.com/watch?v=fMIxeBzASrA"),
            ("SpaceX webcast: liftoff", "https://www.youtube.com/watch?v=nW4kg4eOnpk"),
            ("SpaceX webcast: booster catch", "https://www.youtube.com/watch?v=SEpm1x74IaE"),
            ("SpaceX webcast: on-board views", "https://www.youtube.com/watch?v=FWfDMTTlVpw"),
        ],
        "note": "Credits: SpaceX, Everyday Astronaut. All pictures are from Flight 16, from cameras on the ship, on the "
                "booster and on the ground; some shots are slowed down or sped up. Music: Outro, M83.",
    },
    {
        "id": "voyager-golden-record",
        "date": "December 2026",
        "topic": "Voyager",
        "title": "5 secrets hidden on the Voyager Golden Record",
        "lede": "In 1977 a golden record left Earth on each Voyager probe. Its cover has no words, only drawings: "
                "a user manual. The needle travels with it, the speed is written in binary in a unit built on hydrogen, "
                "some of the sound is pictures, and a spot of uranium tells how long it has been flying.",
        "img": "voyager-record", "w": 1200, "h": 1200,
        "alt": "The gold-plated cover of the Voyager Golden Record, engraved with diagrams.",
        "img_credit": "Cover of the Voyager Golden Record. NASA/JPL-Caltech.",
        "sources": [
            ("NASA: The Golden Record cover", "https://science.nasa.gov/mission/voyager/golden-record-cover/"),
            ("NASA: Golden Record contents", "https://science.nasa.gov/mission/voyager/golden-record-contents/"),
            ("NASA Webb: Spectroscopy 101 (hydrogen, the most abundant element)",
             "https://science.nasa.gov/mission/webb/science-overview/science-explainers/spectroscopy-101-how-absorption-and-emission-spectra-work/"),
            ("Britannica: Phonograph", "https://www.britannica.com/technology/phonograph"),
            ("Boing Boing: How to decode the images on the Voyager Golden Record (Ron Barry)",
             "https://boingboing.net/2017/09/05/how-to-decode-the-images-on-th.html"),
            ("NASA JPL Horizons: Voyager 1 distance from Earth", "https://ssd.jpl.nasa.gov/horizons/app.html"),
        ],
        "images": [
            ("The making of the Voyager Golden Record (NASA gallery)",
             "https://science.nasa.gov/gallery/the-making-of-the-voyager-golden-record/"),
            ("Voyager animation (NASA SVS 15120)", "https://svs.gsfc.nasa.gov/15120/"),
            ("Where the record sits on Voyager (NASA)",
             "https://science.nasa.gov/wp-content/uploads/2024/03/voyager-record-location.jpeg"),
        ],
        "note": "Credits: NASA/JPL-Caltech, NASA SVS. The spacecraft shots are NASA animations; the turning disk is our own "
                "3D render textured with NASA's photo of the cover.",
    },
    {
        "id": "roman-lmc-galaxy",
        "date": "December 2026",
        "topic": "Roman Space Telescope",
        "title": "Two galaxies hiding in Roman's Large Magellanic Cloud",
        "lede": "One of the first pictures from NASA's Nancy Grace Roman Space Telescope shows the Large Magellanic "
                "Cloud, a small galaxy next to ours. Zoom far enough and two smudges are not stars: they are other "
                "galaxies, ESO 56-104 and LEDA 3696977, seen right through the Cloud. On the way: the nebulae N119 "
                "and N127A and the star cluster NGC 1916.",
        "img": "lmc-galaxy", "w": 1400, "h": 938,
        "alt": "Two fuzzy background galaxies, a spiral and a round one, among thousands of stars of the Large Magellanic Cloud.",
        "img_credit": "Background galaxies ESO 56-104 and LEDA 3696977 in the Large Magellanic Cloud. NASA, STScI, Caltech/IPAC (Roman).",
        "sources": [
            ("NASA: Roman captures oddball stars blinking in the Large Magellanic Cloud (names ESO 56-104 and LEDA 3696977)",
             "https://science.nasa.gov/missions/roman-space-telescope/nasas-roman-captures-oddball-stars-blinking-in-large-magellanic-cloud/"),
            ("NASA: Roman's first images", "https://science.nasa.gov/mission/roman-space-telescope/first-images/"),
            ("NASA: Who is Nancy Grace Roman?", "https://science.nasa.gov/mission/roman-space-telescope/who-is-nancy-grace-roman/"),
        ],
        "images": [
            ("Large Magellanic Cloud, full-resolution picture and zoomable viewer (NASA)",
             "https://science.nasa.gov/mission/roman-space-telescope/first-images/"),
        ],
        "note": "Credits: NASA, STScI, Caltech/IPAC. The motion is a camera zoom and turn across one still picture; "
                "the last seconds are enlarged 1.8x past the file's own pixels. Music: Silent Hymns, Patrick Jordan "
                "Patrikios (YouTube Audio Library).",
    },
    {
        "id": "nancy-roman",
        "date": "December 2026",
        "topic": "People of NASA",
        "title": "Who is NASA's Roman telescope named after?",
        "lede": "Nancy Grace Roman, NASA's first chief of astronomy, fought for a telescope above the "
                "atmosphere. They called her the mother of Hubble. In 2026 a new telescope carries her name.",
        "img": "nancy-1966", "w": 1200, "h": 1499,
        "alt": "Nancy Grace Roman in 1966, smiling, holding a model of an orbiting telescope.",
        "img_credit": "Nancy Grace Roman with a telescope model, 1966. NASA.",
        "sources": [
            ("NASA interview with Nancy Grace Roman", "https://youtu.be/m5fC3FIUngk"),
            ("VOA interview with Nancy Grace Roman", "https://youtu.be/57QBrFS969o"),
            ("NASA biography: Nancy Grace Roman", "https://science.nasa.gov/people/nancy-roman/"),
            ("NASA: Dr. Nancy Grace Roman, astronomer", "https://www.nasa.gov/image-article/dr-nancy-grace-roman-astronomer/"),
            ("NASA History: Hubble", "https://www.nasa.gov/history/hubble/"),
            ("NASA, 2020: telescope named for “mother of Hubble” Nancy Grace Roman",
             "https://www.nasa.gov/news-release/nasa-telescope-named-for-mother-of-hubble-nancy-grace-roman/"),
            ("NASA: Roman Space Telescope launch", "https://science.nasa.gov/mission/roman-space-telescope/roman-launch/"),
            ("NASA, 2026: first images from the Nancy Grace Roman Space Telescope",
             "https://www.nasa.gov/news-release/nasa-releases-first-images-from-nancy-grace-roman-space-telescope/"),
        ],
        "images": [
            ("Photos of Nancy Grace Roman (NASA gallery)", "https://science.nasa.gov/gallery/nancy-grace-roman/"),
            ("Roman's Orion zoom (NASA)", "https://youtu.be/aYxpuFz5bWs"),
            ("Roman's Carina zoom (NASA)", "https://youtu.be/AZxEJipSV1A"),
            ("Roman's Milky Way zoom (NASA)", "https://youtu.be/ese7PJWNRSg"),
        ],
        "note": "Credits: NASA, NASA Goddard, STScI, Caltech/IPAC, NASA/John Kraus. Cinema: Mixkit. Capitol: VideoVault. "
                "The Capitol and cinema shots are modern, not from 1975; photos of her come from different years; "
                "some Hubble shots are from a 1990s NASA film.",
    },
    {
        "id": "roman-carina",
        "date": "December 2026",
        "topic": "Roman Space Telescope",
        "title": "Zoom into Roman's Carina Nebula",
        "lede": "One of the Roman Space Telescope's first pictures, explored with a slow camera move "
                "through the real image.",
        "img": "carina", "w": 1400, "h": 938,
        "alt": "Glowing clouds of gas and dust with thousands of stars, from the Roman Space Telescope's first images.",
        "img_credit": "Roman Space Telescope first images. NASA, STScI.",
        "sources": [
            ("NASA: Roman's first images", "https://science.nasa.gov/mission/roman-space-telescope/first-images/"),
            ("STScI: Roman first images", "https://www.stsci.edu/roman/news-and-events/roman-first-images"),
            ("STScI: Carina Nebula Complex", "https://www.stsci.edu/contents/media/images/01M8PNH1R695ME1QFH6XFKF164"),
            ("NASA: zoom into the full Carina image yourself", "https://science.nasa.gov/asset/roman/carina-nebula-complex/"),
        ],
        "images": [],
        "note": "Picture: NASA, STScI (Roman Space Telescope). Camera moves are our edit.",
    },
    {
        "id": "roman-first-pictures",
        "date": "December 2026",
        "topic": "Roman Space Telescope",
        "title": "Roman's first pictures",
        "lede": "The new telescope's first look at the sky, side by side with Hubble's sharpest view of the "
                "Orion Nebula.",
        "img": "orion", "w": 1400, "h": 1446,
        "alt": "The Orion Nebula in infrared: a bright blue core wrapped in orange and violet clouds.",
        "img_credit": "Orion Nebula, Roman Space Telescope first images. NASA, STScI.",
        "sources": [
            ("NASA, 2026: first images from the Nancy Grace Roman Space Telescope",
             "https://www.nasa.gov/news-release/nasa-releases-first-images-from-nancy-grace-roman-space-telescope/"),
            ("NASA Science: Roman's first images", "https://science.nasa.gov/mission/roman-space-telescope/first-images/"),
            ("ESA/Hubble, 2006: Hubble's sharpest view of the Orion Nebula", "https://esahubble.org/images/heic0601a/"),
        ],
        "images": [],
        "note": "Images and videos: NASA, STScI, Caltech/IPAC. Hubble image: NASA, ESA, M. Robberto (STScI/ESA) and "
                "the Hubble Orion Treasury Project Team (CC BY 4.0), cropped.",
    },
    {
        "id": "thanksgiving",
        "date": "November 2026",
        "topic": "Life in orbit",
        "title": "Thanksgiving in space",
        "lede": "From Skylab in 1973 to the space station today: how crews have shared a holiday meal in orbit.",
        "img": "skylab", "w": 1280, "h": 1264,
        "alt": "The Skylab space station above a blanket of white clouds, the curve of Earth below.",
        "img_credit": "Skylab in orbit, 1974, photographed by the departing Skylab 4 crew. NASA.",
        "sources": [
            ("NASA History: Thanksgiving celebrations in space", "https://www.nasa.gov/history/thanksgiving-celebrations-in-space/"),
            ("NASA History: 20 years of Thanksgiving on the space station",
             "https://www.nasa.gov/history/space-station-20th-thanksgiving-celebrations-in-space/"),
            ("NASA: 2026 Thanksgiving message from the ISS", "https://youtu.be/TQUqnOtUC_M"),
        ],
        "images": [
            ("2026 Thanksgiving message (NASA)",
             "https://images.nasa.gov/details/jsc2026m000959_2026_Thanksgiving_Message_from_the_International_Space_Station_261123"),
            ("Expedition 72 message (NASA)",
             "https://images.nasa.gov/details/jsc2024m000186_Expedition_72_Deliver_Thanksgiving_Message_241125"),
            ("Skylab photo SL4-143-4707 (NASA)", "https://images.nasa.gov/details/sl4-143-4707"),
            ("Earth views: NASA Gateway to Astronaut Photography", "https://eol.jsc.nasa.gov/"),
        ],
        "note": "",
    },
]


def host(url):
    h = urlparse(url).netloc.lower()
    return h[4:] if h.startswith("www.") else h


def link_list(items, numbered):
    tag = "ol" if numbered else "ul"
    rows = []
    for i, (label, url) in enumerate(items, 1):
        num = f'<span class="ref__n" aria-hidden="true">{i:02d}</span>' if numbered else \
              '<span class="ref__n" aria-hidden="true">○</span>'
        rows.append(
            f'<li class="ref"><a class="ref__a" href="{escape(url)}" rel="noopener noreferrer">'
            f'{num}<span class="ref__t">{escape(label)}</span>'
            f'<span class="ref__h">{escape(host(url))}</span>'
            f'<span class="ref__go" aria-hidden="true">↗</span></a></li>')
    return f'<{tag} class="refs" role="list">' + "".join(rows) + f"</{tag}>"


def img_tag(e, sizes, eager=False, cls=""):
    small = 800 if e["img"] in ("carina", "orion") else 700
    src_big = f'assets/img/{e["img"]}-{e["w"]}.webp'
    src_small = f'assets/img/{e["img"]}-{small}.webp'
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="{src_big}" srcset="{src_small} {small}w, {src_big} {e["w"]}w" sizes="{sizes}" '
            f'width="{e["w"]}" height="{e["h"]}" alt="{escape(e["alt"])}" decoding="async" {load}>')


def index_rows():
    out = []
    for n, e in enumerate(EPISODES, 1):
        count = len(e["sources"])
        out.append(
            f'<li class="file"><a class="file__a" href="#{e["id"]}" data-preview="assets/img/{e["img"]}-'
            f'{800 if e["img"] in ("carina", "orion") else 700}.webp">'
            f'<span class="file__n mono">{n:02d}</span>'
            f'<span class="file__t">{escape(e["title"])}</span>'
            f'<span class="file__m mono">{escape(e["topic"])}</span>'
            f'<span class="file__d mono">{escape(e["date"])}</span>'
            f'<span class="file__c mono">{count} source{"s" if count != 1 else ""}</span></a></li>')
    return "".join(out)


def dossiers():
    out = []
    for n, e in enumerate(EPISODES, 1):
        images = ""
        if e["images"]:
            images = f'<h4 class="dos__k mono">Pictures and film</h4>{link_list(e["images"], False)}'
        note = f'<p class="dos__note">{escape(e["note"])}</p>' if e["note"] else ""
        out.append(f'''
<article class="dos" id="{e["id"]}" aria-labelledby="{e["id"]}-t">
  <figure class="dos__fig" data-reveal>
    <div class="dos__frame">{img_tag(e, "(min-width: 960px) 42vw, 100vw", cls="dos__img")}</div>
    <figcaption class="dos__cap mono">{escape(e["img_credit"])}</figcaption>
  </figure>
  <div class="dos__body">
    <p class="dos__meta mono"><span>File {n:02d}</span><span>{escape(e["topic"])}</span><span>{escape(e["date"])}</span></p>
    <h3 class="dos__t" id="{e["id"]}-t" data-split>{escape(e["title"])}</h3>
    <p class="dos__lede">{escape(e["lede"])}</p>
    <h4 class="dos__k mono">Sources, as numbered in the post</h4>
    {link_list(e["sources"], True)}
    {images}
    {note}
    <a class="dos__top mono" href="#files">Back to all files <span aria-hidden="true">↑</span></a>
  </div>
</article>''')
    return "".join(out)


def follow_links():
    return "".join(
        f'<li><a class="fol__a" href="{escape(u)}" rel="noopener noreferrer"><span class="fol__t">{escape(n)}</span>'
        f'<span class="fol__h mono">{escape(host(u))}</span><span class="fol__go" aria-hidden="true">↗</span></a></li>'
        for n, u in FOLLOW)


def total_sources():
    return len({u for e in EPISODES for _, u in e["sources"] + e["images"]})


def main():
    tpl = Path(__file__).with_name("template.html").read_text()
    hero = EPISODES[0]
    html = (tpl.replace("{{INDEX}}", index_rows())
               .replace("{{DOSSIERS}}", dossiers())
               .replace("{{FOLLOW}}", follow_links())
               .replace("{{N_FILES}}", str(len(EPISODES)))
               .replace("{{N_LINKS}}", str(total_sources()))
               .replace("{{LATEST}}", f'#{hero["id"]}'))
    assert "{{" not in html, "unfilled placeholder"
    Path(__file__).with_name("index.html").write_text(html)
    print(f"index.html written: {len(EPISODES)} files, {total_sources()} links, {len(html)} bytes")


if __name__ == "__main__":
    main()
