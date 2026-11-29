# -*- coding: utf-8 -*-
"""Story data for the Saturday 28 November 2026 front page.

Every item was checked against at least one major wire or official source
on 28 Nov 2026 (Reuters, AP, AFP, Al Jazeera, Xinhua, AAP, USGS, CEC).
Confidence: CONFIRMED = 2+ outlets, OFFICIAL = on the record,
REPORTED = single outlet, CLAIM = one side's account only.
All times are UTC. The two wrong-date stories from the 1127 edition
(Huawei verdict 24 Nov, COP31 no-deal 22 Nov) are listed in DATE_CHECK,
not as news.
"""

DATE_LINE = "Saturday 28 November 2026"
MASTHEAD_RIGHT = "32 STORIES \u00b7 8 REGIONS \u00b7 ALL FROM SAT 28 NOV 2026"
SUBHEAD = "1,246 DRONES CLAIMED \u00b7 TAIPEI STAYS BLUE \u00b7 LABOR OUT AFTER 12 YEARS"

KPI = [
    ("1,246", "drones Russia says downed"),
    ("53.7%", "Chiang re-elected, Taipei"),
    ("12 YRS", "of Labor rule in Victoria"),
    ("10 / 110", "killed, hurt in Kunar"),
    ("M5.0", "LA's biggest since 2014"),
    ("~30", "killed in Mrauk-U strikes"),
]

# (name, count) -- must add up to 32, the story total.
REGIONS = [
    ("N. AMERICA", 8),
    ("MIDDLE EAST", 7),
    ("EUROPE", 4),
    ("OCEANIA", 5),
    ("E. ASIA", 4),
    ("LATIN AMERICA", 2),
    ("S. ASIA", 1),
    ("AFRICA", 1),
]

TIMELINE = [
    ("05:30", "Kunar school blast"),
    ("07:00", "Victoria polls close"),
    ("08:00", "Taiwan polls close"),
    ("08:30", "Wilson projected winner"),
    ("08:45", "Matildas kick off"),
    ("13:30", "Mrauk-U market strike"),
    ("17:30", "LA M5.0 quake"),
    ("19:41", "M4.5 aftershock"),
]

BIG = [
    {
        "num": 1,
        "kicker": "UKRAINE \u00b7 WAR",
        "title": "1,246 DOWNED, RUSSIA SAYS",
        "body": "Moscow claims 1,246 Ukrainian drones downed; Kyiv says 141 of 162 Russian drones "
                "downed. Strikes kill 10 across Ukraine; Kyiv substation hit.",
        "source": "Reuters \u00b7 AP",
        "tag": "CLAIM",
        "banner": "1,246 IN ONE NIGHT",
        "scene": "drones",
        "lon": 30.5,
        "lat": 50.5,
    },
    {
        "num": 2,
        "kicker": "TAIWAN \u00b7 VOTE",
        "title": "KMT HOLDS TAIPEI, DPP SURGES",
        "body": "Chiang Wan-an re-elected with 53.7%; DPP takes 10 of 22, retaking "
                "Taichung. Voters back scrapping nuclear-free policy, 7.43m to 4.56m.",
        "source": "Reuters \u00b7 Al Jazeera \u00b7 CEC",
        "tag": "CONFIRMED",
        "banner": "53.7% \u00b7 781,312 VOTES",
        "scene": "ballot",
        "lon": 121.0,
        "lat": 23.5,
    },
    {
        "num": 3,
        "kicker": "VICTORIA \u00b7 VOTE",
        "title": "WILSON ENDS 12 YEARS OF LABOR",
        "body": "Jess Wilson, 36, leads the Coalition to a landslide, becoming the "
                "first woman elected premier. Labor's Ben Carroll loses his own seat.",
        "source": "AAP \u00b7 Xinhua \u00b7 ABC",
        "tag": "CONFIRMED",
        "banner": "FIRST WOMAN ELECTED PREMIER",
        "scene": "parliament",
        "lon": 145.0,
        "lat": -37.5,
    },
]

SMALL = [
    {
        "num": 4, "kicker": "KUNAR \u00b7 BLAST",
        "title": "10 KILLED, 110 HURT AT SCHOOL",
        "body": "School blast blamed on a mining explosives depot.",
        "source": "AP \u00b7 CNN", "tag": "CONFIRMED",
        "banner": "10 / 110",
        "lon": 71.0, "lat": 34.9,
    },
    {
        "num": 5, "kicker": "LOS ANGELES \u00b7 QUAKE",
        "title": "M5.0, BIGGEST SINCE 2014",
        "body": "Off Manhattan Beach; 15.8M people felt it, no injuries.",
        "source": "USGS \u00b7 AP", "tag": "CONFIRMED",
        "banner": "M5.0 \u00b7 09:30 PT",
        "lon": -118.4, "lat": 33.9,
    },
    {
        "num": 6, "kicker": "MRAUK-U \u00b7 STRIKES",
        "title": "~30 KILLED IN DAY OF STRIKES",
        "body": "Wedding and market hit; 21 dead at the wedding, 5 children.",
        "source": "AFP", "tag": "REPORTED",
        "banner": "~30 KILLED",
        "lon": 96.0, "lat": 20.0,
    },
    {
        "num": 7, "kicker": "GREECE \u00b7 STORM",
        "title": "STORM ARGOS SOAKS GREECE",
        "body": "273mm of rain on Corfu; red warnings, floods and landslides.",
        "source": "EMY \u00b7 Wires", "tag": "CONFIRMED",
        "banner": "273 MM CORFU",
        "lon": 22.0, "lat": 39.0,
    },
    {
        "num": 8, "kicker": "FLORIDA \u00b7 FLOOD",
        "title": "RIVER TOPS IAN RECORD",
        "body": "St Johns at Sanford hits 8.98ft, passing the Ian record.",
        "source": "NWS", "tag": "OFFICIAL",
        "banner": "8.98 FT",
        "lon": -81.3, "lat": 28.8,
    },
    {
        "num": 9, "kicker": "QATAR GP \u00b7 F1",
        "title": "RUSSELL TAKES POLE",
        "body": "Mercedes lock out front row; Russell fastest in qualifying.",
        "source": "F1 \u00b7 FIA", "tag": "CONFIRMED",
        "banner": "1:21.695",
        "lon": 51.5, "lat": 25.3,
    },
    {
        "num": 10, "kicker": "CANBERRA \u00b7 FOOTBALL",
        "title": "MATILDAS BEAT COLOMBIA 3-1",
        "body": "Catley marks her 150th cap as Australia win the friendly.",
        "source": "AAP", "tag": "REPORTED",
        "banner": "CATLEY 150TH",
        "lon": 149.1, "lat": -35.3,
    },
    {
        "num": 11, "kicker": "CHRISTCHURCH \u00b7 CRICKET",
        "title": "NZ ON TOP IN 2ND TEST",
        "body": "NZ 356; India 116/6. Blundell 89, Akash Deep takes 5/99.",
        "source": "ICC", "tag": "OFFICIAL",
        "banner": "INDIA 116/6",
        "lon": 172.6, "lat": -43.5,
    },
    {
        "num": 12, "kicker": "GAZA \u00b7 WAR",
        "title": "1 KILLED AS TRUCE FRAYS",
        "body": "Strike near Palestine Stadium; 1,705 dead since the ceasefire.",
        "source": "Anadolu", "tag": "REPORTED",
        "banner": "1,705 DEAD",
        "lon": 34.5, "lat": 31.5,
    },
    {
        "num": 13, "kicker": "GULF OF OMAN \u00b7 OIL",
        "title": "US STOPS SANCTION-BUSTER",
        "body": "Pacific Archer stopped; 158 ships redirected, 6 intercepted.",
        "source": "CENTCOM", "tag": "OFFICIAL",
        "banner": "158 SHIPS",
        "lon": 57.0, "lat": 25.0,
    },
]

# One line each: text, then source.
BRIEFS = [
    ("US pressed Venezuela, Iraq to quit OPEC", "Reuters"),
    ("UN chief condemns Thursday's Kuwait drone attack", "UN"),
    ("Iran used Starlink in attacks on US forces", "Reuters"),
    ("CENTCOM denies Iran's carrier-strike claims", "CENTCOM"),
    ("OPEC+ meets Sunday to set 2027 quotas", "Reuters"),
    ("Kamchatka M6.7 quake, no damage reported", "USGS"),
    ("Norse Atlantic Norway unit files for bankruptcy", "ANI"),
    ("Argentina loses Falklands drilling halt bid, 18-3", "Wires"),
    ("USC routs No. 9 UCLA 45-10", "Sportradar"),
    ("Charlotte sweep Chicago 2-1, 95th-minute winner", "TSN"),
    ("Houston 3-2 San Jose, Foster 94th-minute winner", "theScore"),
    ("Philadelphia Union 1-0 New England in Game 2", "theScore"),
    ("Tryon 56 off 17 lifts Renegades to WBBL final", "cricket.com.au"),
    ("Taal plume reaches 700 m, Alert Level 1 holds", "PHIVOLCS"),
    ("Bulgaria Code Red snow, gales in 6 districts", "Wires"),
    ("McCrae landslide damages house after rain", "Wires"),
    ("Albertinia wildfire burns uncontained", "Wires"),
    ("Bitcoin holds below $60,000 at ~$59,300", "Finnhub"),
    ("Air Force's Cloud One breach via unpatched server", "Reports"),
]

# Events that are NOT 28 Nov: keep them out of the paper, name them here.
DATE_CHECK = [
    ("SUN 22", "COP31 ends with no deal"),
    ("MON 23", "Nvidia reinstates Huang as CEO (+31%)"),
    ("TUE 24", "Huawei fraud-case verdict"),
    ("WED 25", "S&P puts Nvidia on CreditWatch negative"),
    ("THU 26", "Kuwait drone attack kills 2 Italians"),
    ("THU 26", "EU summit fails: no budget or Ukraine loan deal"),
    ("THU 26", "Myanmar school strike, Magway: 30+ killed"),
    ("THU 26", "Peru M6.7 earthquake"),
    ("FRI 27", "Black Friday rally: Nasdaq +2.31%"),
    ("FRI 27", "USWNT 8-0 El Salvador, qualify"),
    ("FRI 27", "Davis Cup: Italy beat Czechia 2-1"),
    ("SUN 29", "Qatar GP race \u2014 not yet run"),
]

FOOTER_SOURCES = ("Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 Al Jazeera \u00b7 Xinhua \u00b7 AAP \u00b7 "
                   "USGS \u00b7 CEC \u00b7 F1 \u00b7 ICC \u00b7 and others \u2014 All times UTC unless noted")
PRESS_LINE = "Compiled after Sat 28 Nov ended in UTC \u00b7 Pictures drawn in code"

TOTAL = 3 + len(SMALL) + len(BRIEFS)
assert TOTAL == 32, TOTAL
assert sum(c for _, c in REGIONS) == TOTAL
assert len(DATE_CHECK) == 12
