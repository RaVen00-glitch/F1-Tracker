from dataclasses import dataclass, field
from drafter import *
from bakery import assert_equal

set_website_title("F1 Tracker")
set_site_information(
    author = "Saumya Bhavsar",
    description = "Informational website to help people learn and get into F1",
    sources = "Claude and ChatGPT were used to aid me during the production of my website: https://docs.google.com/document/d/1LoXwiGZ__BN--VqhZWcFh3H3Ng1PKcaCpWREM9X54us/edit?usp=sharing",
    planning = ["Combined all the documents into a one big document: https://docs.google.com/document/d/1_5GNEVvNfyI6qp15A4fnTVAZitKaE4PsM-B88TpBANU/edit?usp=sharing"],
    links = ["https://raven00-glitch.github.io/F1-Tracker/"]
)
hide_debug_information()
set_website_framed(False)

set_website_style("none")
add_website_css("""
    @import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap');

    html, body {
        background: #000000 !important;
        color: #f5f5f5;
        font-family: 'Inter', 'Segoe UI', Arial, sans-serif;
        font-size: 17px;
        line-height: 1.9;
        letter-spacing: 0.15px;
    }
    body { min-height: 100vh; }
    main, #root, .container, body > div, #app, .app,
    .drafter, .page, .page-container, .content {
        background: #000000 !important;
    }
    nav, header, .navbar, .navigation {
        background-color: #000000 !important;
    }
    p, li { line-height: 1.9; }
    h1, h2, h3, h4 { font-family: 'Barlow Condensed', 'Arial Narrow', sans-serif; letter-spacing: 0.5px; }
    h1 {
        color: #ffffff;
        background: #20242a;
        border-left: 9px solid #e10600;
        border-radius: 10px;
        padding: 20px 24px;
        margin: 18px 0 24px;
        letter-spacing: 0.4px;
    }
    h2, h3, h4, h5, h6 {
        color: #ffffff;
        font-size: 1.55em;
        line-height: 1.35;
        margin: 12px 0 18px;
        padding-bottom: 10px;
        border-bottom: 2px solid #e10600;
    }
    button {
        background: #e10600;
        color: #ffffff;
        border: 0;
        border-radius: 7px;
        padding: 10px 16px;
        margin: 7px 7px 10px 0;
        font-weight: bold;
        cursor: pointer;
        transition: background 0.15s ease-in-out;
    }
    button:hover { background: #b80500; }
    input, select {
        background: #14171b;
        color: #f5f5f5;
        border: 2px solid #4a5059;
        border-radius: 7px;
        padding: 10px 12px;
        margin: 8px 0 16px;
        max-width: 100%;
    }
    hr {
        border: 0;
        border-top: 2px solid #3a4048;
        margin: 22px 0;
    }

    /* ---- Sections: dark grey instead of white ---- */
    .f1-card {
        background: #23272d;
        color: #f5f5f5;
        border: 1px solid #343a42;
        border-left: 5px solid #e10600;
        border-radius: 10px;
        padding: 24px 28px;
        margin: 20px 0 28px;
        font-size: 1.08rem;
        line-height: 1.95;
        box-shadow: 0 3px 10px rgba(0, 0, 0, 0.5);
    }
    .f1-hero {
        background: #2b3037;
        color: #ffffff;
        border: 1px solid #3d444d;
        border-radius: 12px;
        padding: 22px 26px;
        margin: 16px 0 24px;
        box-shadow: 0 5px 14px rgba(0, 0, 0, 0.5);
    }
    .f1-hero h2, .f1-hero h3 { color: #ffffff; border-bottom-color: #e10600; }
    .f1-note {
        background: #3a1a18;
        color: #f5f5f5;
        border: 1px solid #7a2a25;
        border-radius: 8px;
        padding: 12px 16px;
        margin: 12px 0;
    }
    .f1-nav {
        margin: 0 0 22px;
        padding: 12px 14px;
        background: #000000 !important;
        border: 0;
        border-radius: 0;
        box-shadow: none;
    }

    /* Standings rows: dark tint of each team's color */
    .driver-row {
        display: block; background: #2f343b; color: #f5f5f5;
        border: 1px solid #3d444d;
        border-left: 7px solid #596273; border-radius: 9px;
        padding: 18px 22px; margin: 15px 0; line-height: 1.9;
        box-shadow: 0 3px 9px rgba(0, 0, 0, 0.4);
        font-size: 18px; overflow: auto;
    }
    .driver-row strong, .driver-row b { font-weight: 700; color: #ffffff; }
    .team-mercedes { border-left-color: #00a19b; background: #10302e; }
    .team-red-bull { border-left-color: #3671c6; background: #14233d; }
    .team-ferrari { border-left-color: #e8002d; background: #3a1119; }
    .team-mclaren { border-left-color: #ff8000; background: #3d2410; }
    .team-racing-bulls { border-left-color: #6692ff; background: #191970; }
    .team-alpine { border-left-color: #0093cc; background: #0f2c3a; }
    .team-haas { border-left-color: #a7adb4; background: #2e3135; }
    .team-audi { border-left-color: #c4c9d0; background: #000000; }
    .team-williams { border-left-color: #005aff; background: #0f2147; }
    .team-aston-martin { border-left-color: #229971; background: #0f3026; }
    .team-cadillac { border-left-color: #b59a62; background: #342d1e; }
    .standing-rank { display: inline-block; min-width: 30px; color: #a9b1bd; font-weight: 700; }
    .standing-points { float: right; font-weight: 700; color: #ffffff; white-space: nowrap; }
    .team-label { display: inline-block; margin-left: 8px; color: #c3c9d2; font-size: 0.95em; }
    .driver-highlight {
        display: block; border-left: 8px solid #596273; border-radius: 9px;
        background: #383e46; color: #ffffff; padding: 18px 22px;
        margin: 14px 0; font-size: 1.18rem; line-height: 1.9; font-weight: 700;
    }
    .page-detail {
        display: block; color: #f5f5f5; font-size: 1.08rem;
        line-height: 2; margin: 12px 0; padding: 8px 0;
    }
    .season-race {
        display: block; background: #2f343b; color: #f5f5f5;
        border-radius: 8px; border-left: 6px solid #8b929c;
        padding: 15px 19px; margin: 12px 0;
        font-size: 1.08rem; line-height: 1.9;
    }
    .car-detail {
        display: block; background: #2f343b; color: #f5f5f5;
        border-radius: 8px; border-left: 6px solid #e10600;
        padding: 17px 21px; margin: 14px 0;
        font-size: 1.1rem; line-height: 1.95;
    }
    .team-mercedes { --team-color: #00a19b; }
    .team-red-bull { --team-color: #3671c6; }
    .team-ferrari { --team-color: #e8002d; }
    .team-mclaren { --team-color: #ff8000; }
    .team-racing-bulls { --team-color: #6692ff; }
    .team-alpine { --team-color: #0093cc; }
    .team-haas { --team-color: #a7adb4; }
    .team-audi { --team-color: #c4c9d0; }
    .team-williams { --team-color: #005aff; }
    .team-aston-martin { --team-color: #229971; }
    .team-cadillac { --team-color: #b59a62; }
    .driver-highlight[class*="team-"] { border-left-color: var(--team-color); }
    .driver-color-guide {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
        gap: 8px 12px;
        margin-top: 16px;
    }
    .driver-color-guide .driver-highlight {
        padding: 10px 13px;
        margin: 0;
        font-size: 0.98rem;
    }
    .season-race[class*="team-"] { border-left-color: var(--team-color); }

""")

# ======================================================================
# CONSTANTS - 2026 FORMULA 1 SEASON
# Standings snapshot: after Round 20 (Sao Paulo), November 8, 2026.
# The final three rounds are Las Vegas, Qatar, and Abu Dhabi.
# ======================================================================
POINTS_FOR_WIN = 25

DRIVER_TEAMS = {
    "Kimi Antonelli": "Mercedes",
    "Max Verstappen": "Red Bull Racing",
    "George Russell": "Mercedes",
    "Lewis Hamilton": "Ferrari",
    "Charles Leclerc": "Ferrari",
    "Lando Norris": "McLaren",
    "Oscar Piastri": "McLaren",
    "Isack Hadjar": "Red Bull Racing",
    "Liam Lawson": "Racing Bulls",
    "Pierre Gasly": "Alpine",
    "Arvid Lindblad": "Racing Bulls",
    "Franco Colapinto": "Alpine",
    "Oliver Bearman": "Haas F1 Team",
    "Gabriel Bortoleto": "Audi",
    "Nico Hulkenberg": "Audi",
    "Esteban Ocon": "Haas F1 Team",
    "Fernando Alonso": "Aston Martin",
    "Carlos Sainz": "Williams",
    "Alexander Albon": "Williams",
    "Yuki Tsunoda": "Racing Bulls",
    "Ryo Hirakawa": "Haas F1 Team",
    "Lance Stroll": "Aston Martin",
    "Valtteri Bottas": "Cadillac",
    "Sergio Perez": "Cadillac",
    "Rafael Camara": "Haas F1 Team",
}

DRIVER_ROLES = {
    "Ryo Hirakawa": "Reserve Driver",
    "Rafael Camara": "Reserve Driver",
}

# Official constructor standings are stored separately because driver points
# do not always add up directly to constructor points after driver changes.
CONSTRUCTOR_STANDINGS = {
    "Mercedes": 652,
    "Ferrari": 510,
    "Red Bull Racing": 415,
    "McLaren": 398,
    "Racing Bulls": 114,
    "Alpine": 69,
    "Haas F1 Team": 31,
    "Audi": 28,
    "Williams": 12,
    "Aston Martin": 7,
    "Cadillac": 0,
}

RACE_FORMATS = {
    "Grand Prix": "A standard weekend: practice, qualifying, then one race.",
    "Sprint weekend": "Includes a sprint race in addition to the Grand Prix.",
}

CAR_INFO = {
    "2026 F1 cars": "The 2026 season introduces a new generation of cars and power-unit regulations.",
    "McLaren MP4/4 (1988)": "Won 15 of the 16 races that season.",
    "Ferrari F2004 (2004)": "Won 15 of the 18 races that season.",
    "Mercedes W11 (2020)": "Won 13 of the 17 races that season.",
    "Red Bull RB19 (2023)": "Won 21 of the 22 races that season.",
}

BUILD_STAGES = {
    "1. Design": "Engineers design the car on computers, balancing speed and the rules.",
    "2. Testing ideas": "Wind tunnels and simulations check how air flows over the car.",
    "3. Manufacturing": "Mechanics and machinists build parts, many from carbon fiber.",
    "4. Assembly": "The team fits the engine, wings, and suspension into one car.",
    "5. Race weekend": "Mechanics adjust the car and perform pit stops during the race.",
}

QUIZ_QUESTIONS = [
    "What does DRS stand for? (three words)",
    "What is the first starting spot on the grid called? (two words)",
    "How many points does a race winner get?",
    "How many teams compete in the 2026 F1 season?",
    "What country is the Monza circuit located in?",
    "What does DNF mean?",
    "What flag signals the end of a race?",
    "How many points does second place receive in a Grand Prix?",
    "What is the name of Ferrari's home circuit?",
    "What does F1 stand for?",
    "What color flag indicates danger and requires drivers to slow down?",
    "What is the area called where teams change tires during a race?",
    "Which tire compound is generally the softest and fastest?",
    "What does DRS help reduce?",
    "How many points does third place receive in a Grand Prix?",
    "What is the name of the championship awarded to the top-scoring team?",
]
QUIZ_ANSWERS = [
    "drag reduction system",
    "pole position",
    "25",
    "11",
    "Italy",
    "Did Not Finish",
    "Chequered flag",
    "18",
    "Monza",
    "Formula One",
    "Yellow",
    "Pit lane",
    "Soft",
    "Aerodynamic drag",
    "15",
    "Constructors' Championship",
]


# ======================================================================
# DATACLASSES
# `@dataclass` is a decorator: it automatically creates methods such as
# __init__ so each Race and State object can be created with its fields.
# Type annotations describe the kind of value each field or parameter uses.
# ======================================================================
@dataclass
class Race:
    track: str
    country: str
    format: str
    completed: bool
    winner: str
    date: str = ""


@dataclass
class State:
    """The app's changing data. `list[Race]` means a list of Race objects.

    `field(default_factory=dict)` creates a fresh empty dictionary for each
    State when constructors are not supplied; it avoids sharing one mutable
    dictionary between different State instances.
    """
    season: list[Race]
    drivers: dict[str, int]   # driver name -> championship points
    selected_driver: str
    quiz_score: int
    question_number: int
    constructors: dict[str, int] = field(default_factory=dict)


# ======================================================================
# STARTING DATA - 2026 SEASON SNAPSHOT AFTER ROUND 20
# ======================================================================
def make_starting_state() -> State:
    """Returns the current 2026 season data snapshot."""
    season = [
        Race("Albert Park", "Australia", "Grand Prix", True, "George Russell", "Mar 6-8"),
        Race("Shanghai", "China", "Sprint weekend", True, "Kimi Antonelli", "Mar 13-15"),
        Race("Suzuka", "Japan", "Grand Prix", True, "Kimi Antonelli", "Mar 27-29"),
        Race("Miami", "United States", "Sprint weekend", True, "Kimi Antonelli", "May 1-3"),
        Race("Circuit Gilles-Villeneuve", "Canada", "Sprint weekend", True, "Kimi Antonelli", "May 22-24"),
        Race("Monaco", "Monaco", "Grand Prix", True, "Kimi Antonelli", "Jun 5-7"),
        Race("Barcelona-Catalunya", "Spain", "Grand Prix", True, "Lewis Hamilton", "Jun 12-14"),
        Race("Red Bull Ring", "Austria", "Grand Prix", True, "George Russell", "Jun 26-28"),
        Race("Silverstone", "United Kingdom", "Sprint weekend", True, "Charles Leclerc", "Jul 3-5"),
        Race("Spa-Francorchamps", "Belgium", "Grand Prix", True, "Kimi Antonelli", "Jul 17-19"),
        Race("Hungaroring", "Hungary", "Grand Prix", True, "Lando Norris", "Jul 24-26"),
        Race("Zandvoort", "Netherlands", "Sprint weekend", True, "Lando Norris", "Aug 21-23"),
        Race("Monza", "Italy", "Grand Prix", True, "Kimi Antonelli", "Sep 4-6"),
        Race("Madrid", "Spain", "Grand Prix", True, "Kimi Antonelli", "Sep 11-13"),
        Race("Baku City Circuit", "Azerbaijan", "Grand Prix", True, "George Russell", "Sep 24-26"),
        Race("Sakhir", "Bahrain", "Grand Prix", True, "Max Verstappen", "Oct 2-4"),
        Race("Marina Bay", "Singapore", "Sprint weekend", True, "Max Verstappen", "Oct 9-11"),
        Race("Circuit of The Americas", "United States", "Grand Prix", True, "Kimi Antonelli", "Oct 23-25"),
        Race("Autodromo Hermanos Rodriguez", "Mexico", "Grand Prix", True, "Max Verstappen", "Oct 30-Nov 1"),
        Race("Interlagos", "Brazil", "Grand Prix", True, "Lando Norris", "Nov 6-8"),
        Race("Las Vegas Strip Circuit", "United States", "Grand Prix", False, "", "Nov 19-21"),
        Race("Lusail", "Qatar", "Grand Prix", False, "", "Nov 27-29"),
        Race("Yas Marina", "United Arab Emirates", "Grand Prix", False, "", "Dec 4-6"),
    ]

    drivers = {
        "Kimi Antonelli": 390,
        "Max Verstappen": 279,
        "George Russell": 262,
        "Lewis Hamilton": 261,
        "Charles Leclerc": 249,
        "Lando Norris": 246,
        "Oscar Piastri": 152,
        "Isack Hadjar": 122,
        "Liam Lawson": 89,
        "Pierre Gasly": 42,
        "Arvid Lindblad": 38,
        "Franco Colapinto": 27,
        "Oliver Bearman": 23,
        "Gabriel Bortoleto": 14,
        "Nico Hulkenberg": 14,
        "Esteban Ocon": 7,
        "Fernando Alonso": 7,
        "Carlos Sainz": 7,
        "Alexander Albon": 5,
        "Yuki Tsunoda": 1,
        "Ryo Hirakawa": 1,
        "Lance Stroll": 0,
        "Valtteri Bottas": 0,
        "Sergio Perez": 0,
        "Rafael Camara": 0,
    }

    constructors = dict(CONSTRUCTOR_STANDINGS)
    return State(season, drivers, "", 0, 0, constructors)


def test_starting_state() -> None:
    """Checks initial data without creating a non-constant global variable."""
    starting = make_starting_state()
    assert_equal(len(starting.season), 23)
    assert_equal(starting.season[0].track, "Albert Park")
    assert_equal(starting.season[0].completed, True)
    assert_equal(len(starting.drivers), 25)
    assert_equal(starting.selected_driver, "")
    assert_equal(starting.quiz_score, 0)
    assert_equal(starting.question_number, 0)


test_starting_state()


# ======================================================================
# HELPER FUNCTIONS (logic lives here; routes only build pages)
# ======================================================================
def find_next_race(season: list[Race]) -> str:
    """Returns the track of the first unfinished race, or "Season complete"."""
    for race in season:
        if not race.completed:
            return race.track
    return "Season complete"


assert_equal(find_next_race(make_starting_state().season), "Las Vegas Strip Circuit")
assert_equal(find_next_race([Race("A", "B", "Grand Prix", True, "Driver A")]), "Season complete")
assert_equal(find_next_race([]), "Season complete")


def rank_by_points(scores: dict[str, int]) -> list[str]:
    """Returns the names in `scores` ordered from most points to fewest.
    Uses list(...) to copy the keys and .remove(...) to delete an item from
    a list. Both are basic list tools, shown here with a while loop."""
    remaining = list(scores.keys())
    ranked = []
    while len(remaining) > 0:
        best = remaining[0]
        for name in remaining:
            if scores[name] > scores[best]:
                best = name
        ranked.append(best)
        remaining.remove(best)
    return ranked


assert_equal(rank_by_points({"A": 5, "B": 20, "C": 10}), ["B", "C", "A"])
assert_equal(rank_by_points({}), [])


def team_totals(drivers: dict[str, int], teams: dict[str, str]) -> dict[str, int]:
    """Adds up each team's driver points."""
    totals = {}
    for name in drivers:
        team = teams[name]
        if team in totals:
            totals[team] = totals[team] + drivers[name]
        else:
            totals[team] = drivers[name]
    return totals


assert_equal(team_totals({"A": 10, "B": 5, "C": 7}, {"A": "X", "B": "X", "C": "Y"}),
             {"X": 15, "Y": 7})


def count_wins(season: list[Race], name: str) -> int:
    """Counts how many races a driver has won."""
    wins = 0
    for race in season:
        if race.winner == name:
            wins = wins + 1
    return wins


def all_countries(season: list[Race]) -> list[str]:
    """Returns each country in the season once."""
    countries = []
    for race in season:
        if race.country not in countries:
            countries.append(race.country)
    return countries


assert_equal(all_countries(make_starting_state().season),
             ["Australia", "China", "Japan", "United States", "Canada",
              "Monaco", "Spain", "Austria", "United Kingdom", "Belgium",
              "Hungary", "Netherlands", "Italy", "Azerbaijan", "Bahrain",
              "Singapore", "Mexico", "Brazil", "Qatar", "United Arab Emirates"])


def races_in_country(season: list[Race], country: str) -> list[Race]:
    """Returns the races held in one country."""
    found = []
    for race in season:
        if race.country == country:
            found.append(race)
    return found


assert_equal(len(races_in_country(make_starting_state().season, "Italy")), 1)
assert_equal(len(races_in_country(make_starting_state().season, "Spain")), 2)


def unfinished_tracks(season: list[Race]) -> list[str]:
    """Returns the track names of races that have no result yet."""
    tracks = []
    for race in season:
        if not race.completed:
            tracks.append(race.track)
    return tracks


assert_equal(len(unfinished_tracks(make_starting_state().season)), 3)


def record_result(state: State, track: str, winner: str) -> str:
    """Records a race winner. Changes state.season and state.drivers.
    Returns a message saying what happened."""
    for race in state.season:
        if race.track == track:
            if race.completed:
                return "That race already has a result."
            if winner not in state.drivers:
                return "That driver is not on the grid."
            race.completed = True
            race.winner = winner
            state.drivers[winner] = state.drivers[winner] + POINTS_FOR_WIN
            team = DRIVER_TEAMS[winner]
            state.constructors[team] = state.constructors[team] + POINTS_FOR_WIN
            return winner + " won at " + track + "."
    return "Race not found."


def test_record_result() -> None:
    """Checks result recording and validation using local test state."""
    test_state = make_starting_state()
    assert_equal(record_result(test_state, "Las Vegas Strip Circuit", "Kimi Antonelli"),
                 "Kimi Antonelli won at Las Vegas Strip Circuit.")
    assert_equal(test_state.season[20].completed, True)
    assert_equal(test_state.season[20].winner, "Kimi Antonelli")
    assert_equal(test_state.drivers["Kimi Antonelli"], 415)
    assert_equal(test_state.constructors["Mercedes"], 677)
    assert_equal(record_result(test_state, "Las Vegas Strip Circuit", "Max Verstappen"),
                 "That race already has a result.")
    assert_equal(record_result(test_state, "Lusail", "Nobody"), "That driver is not on the grid.")
    assert_equal(record_result(test_state, "Atlantis", "Kimi Antonelli"), "Race not found.")
    assert_equal(find_next_race(test_state.season), "Lusail")


test_record_result()


def check_answer(guess: str, correct: str) -> bool:
    """Compares a quiz answer, ignoring capital letters and extra spaces."""
    return guess.lower().strip() == correct.lower()


assert_equal(check_answer("DRS ", "drs"), True)
assert_equal(check_answer("drs", "pole position"), False)


# ======================================================================
# ROUTES (each one reads state, calls helpers, and returns a page)
# Div is used to group related information into separate visual cards.
# The CSS classes add color, borders, padding, and spacing without changing
# the underlying race, standings, result-entry, or quiz logic.
# ======================================================================
def f1_card(*content):
    """Puts related page content inside a consistently styled white card."""
    return Div(*content, classes="f1-card")


def nav_bar() -> list:
    """Navigation buttons shown at the top of every page."""
    return [Div(
        Button("Home", index),
        Button("Standings", standings),
        Button("Driver", driver_page),
        Button("Season", season_page),
        Button("Record result", record_form),
        Button("Cars", cars),
        Button("Quiz", quiz),
        classes="f1-nav"
    )]


@route
def index(state: State) -> Page:
    next_race = find_next_race(state.season)
    if next_race == "Season complete":
        next_line = "The season is complete."
    else:
        next_line = "Next race: " + next_race
    return Page(state, nav_bar() + [
        Div(
            Header("F1 Tracker"),
            "Your home for the 2026 Formula 1 season.\n",
            change_color(bold(next_line + "\n"), "#ffdf00"),
            "Standings snapshot: after the Sao Paulo Grand Prix, November 8, 2026. This is not a live feed.",
            Div("Tip: Scroll down to explore all the information on each page.", classes="f1-note"),
            classes="f1-hero"
        ),
        f1_card(
            Header("Explore the tracker", 2),
            "Use the navigation buttons above to explore driver and constructor standings, individual driver statistics, the season calendar, race results, F1 cars, and the quiz."
        ),
    ])


# Team names map to CSS classes for the standings display.
# Colors are brand-inspired visual accents, not official paint codes.
TEAM_CSS_CLASSES = {
    "Mercedes": "team-mercedes",
    "Red Bull Racing": "team-red-bull",
    "Ferrari": "team-ferrari",
    "McLaren": "team-mclaren",
    "Racing Bulls": "team-racing-bulls",
    "Alpine": "team-alpine",
    "Haas F1 Team": "team-haas",
    "Audi": "team-audi",
    "Williams": "team-williams",
    "Aston Martin": "team-aston-martin",
    "Cadillac": "team-cadillac",
}


def driver_color_class(driver_name: str) -> str:
    """Returns the CSS team-color class for a driver."""
    team = DRIVER_TEAMS.get(driver_name, "")
    return TEAM_CSS_CLASSES.get(team, "")


def driver_label(driver_name: str):
    """Displays a driver's name, team color, and reserve status if applicable."""
    role = DRIVER_ROLES.get(driver_name, "")
    return Div(
        bold(driver_name),
        Span(" (" + role + ")", classes="team-label") if role else "",
        classes="driver-highlight " + driver_color_class(driver_name)
    )


def driver_color_guide():
    """Shows the grid with each driver's team-color accent."""
    return Div(
        *[driver_label(name) for name in DRIVER_TEAMS],
        classes="driver-color-guide"
    )


@route
def standings(state: State) -> Page:
    driver_rows = [
        Header("Driver standings", 2),
        "Each driver is highlighted using their team's racing color.",
        Div("Scroll down to see the full driver and constructor standings, color guide, and driver selector.", classes="f1-note")
    ]
    place = 1
    for name in rank_by_points(state.drivers):
        team = DRIVER_TEAMS[name]
        team_class = TEAM_CSS_CLASSES[team]
        driver_rows.append(
            Div(
                Span(str(place) + ". ", classes="standing-rank"),
                bold(name),
                Span(team, classes="team-label"),
                Span(str(state.drivers[name]) + " pts", classes="standing-points"),
                classes="driver-row " + team_class
            )
        )
        place = place + 1

    constructor_rows = [Header("Constructor standings", 2)]
    totals = state.constructors
    place = 1
    for team in rank_by_points(totals):
        team_class = TEAM_CSS_CLASSES[team]
        constructor_rows.append(
            Div(
                Span(str(place) + ". ", classes="standing-rank"),
                bold(team),
                Span(str(totals[team]) + " pts", classes="standing-points"),
                classes="driver-row " + team_class
            )
        )
        place = place + 1

    names = rank_by_points(state.drivers)
    driver_picker = f1_card(
        Header("View a driver", 2),
        "Choose a driver to see their season statistics.",
        SelectBox("driver_name", names, names[0]),
        Header("Driver color guide", 3),
        driver_color_guide(),
        Button("View stats", view_driver)
    )
    return Page(state, nav_bar() + [
        f1_card(*driver_rows),
        f1_card(*constructor_rows),
        driver_picker
    ])

@route
def view_driver(state: State, driver_name: str) -> Page:
    state.selected_driver = driver_name
    return driver_page(state)


@route
def driver_page(state: State) -> Page:
    if state.selected_driver == "":
        return Page(state, nav_bar() + [f1_card(
            Header("Driver", 2),
            "No driver selected yet. Pick one on the Standings page."
        )])
    name = state.selected_driver
    return Page(state, nav_bar() + [f1_card(
        Header("Driver profile", 2),
        driver_label(name),
        Div("Team: " + DRIVER_TEAMS[name], classes="page-detail"),
        Div("Championship points: " + str(state.drivers[name]), classes="page-detail"),
        Div("Wins this season: " + str(count_wins(state.season, name)), classes="page-detail")
    )])

@route
def season_page(state: State) -> Page:
    finished = [Header("Finished races", 2)]
    upcoming = [Header("Upcoming races", 2)]
    for race in state.season:
        if race.completed:
            finished.append(Div(
                Div(race.date + " - " + race.track + " (" + race.country + ")"),
                Div("Winner: ", driver_label(race.winner)),
                classes="season-race"
            ))
        else:
            upcoming.append(Div(
                Div(race.date + " - " + race.track + " (" + race.country + ")"),
                Div("Weekend: " + race.format),
                classes="season-race"
            ))

    formats = [Header("Race formats", 2)]
    for format_name in RACE_FORMATS:
        formats.append(Div(
            bold(format_name),
            Div(RACE_FORMATS[format_name]),
            classes="car-detail"
        ))

    countries = all_countries(state.season)
    country_filter = f1_card(
        Header("Filter by country", 2),
        "Choose a country to see its races.",
        SelectBox("country", countries, countries[0]),
        Button("Show races", filter_country)
    )
    return Page(state, nav_bar() + [
        f1_card(*finished), f1_card(*upcoming), f1_card(*formats), country_filter
    ])

@route
def filter_country(state: State, country: str) -> Page:
    races = [Header("Races in " + country, 2)]
    for race in races_in_country(state.season, country):
        race_content = [
            Div("Date: " + race.date, classes="page-detail"),
            Div(race.track + " - " + race.format, classes="page-detail")
        ]
        if race.completed:
            race_content.append(Div("Winner: ", driver_label(race.winner)))
        races.append(Div(*race_content, classes="season-race"))
    races.append(Button("Back to season", season_page))
    return Page(state, nav_bar() + [f1_card(*races)])

@route
def record_form(state: State) -> Page:
    tracks = unfinished_tracks(state.season)
    if len(tracks) == 0:
        return Page(state, nav_bar() + [f1_card(
            Header("Record a result", 2),
            "Every race already has a result."
        )])
    names = rank_by_points(state.drivers)
    return Page(state, nav_bar() + [f1_card(
        Header("Record a result", 2),
        "Select the race and its winner below.\n",
        "Race:\n",
        SelectBox("track", tracks, tracks[0]),
        LineBreak(),
        "Winner:\n",
        SelectBox("winner", names, names[0]),
        LineBreak(),
        Button("Save result", save_result)
    )])


@route
def save_result(state: State, track: str, winner: str) -> Page:
    message = record_result(state, track, winner)
    return Page(state, nav_bar() + [f1_card(
        Header("Result", 2),
        Div(driver_label(winner), classes="page-detail"),
        Div(message, classes="page-detail"),
        LineBreak(),
        Button("Back to season", season_page)
    )])


@route
def cars(state: State) -> Page:
    car_items = [Header("Famous and current cars", 2)]
    for car in CAR_INFO:
        car_items.append(Div(bold(car), Div(CAR_INFO[car]), classes="car-detail"))
    build_items = [Header("How an F1 car is built", 2)]
    for stage in BUILD_STAGES:
        build_items.append(Div(bold(stage), Div(BUILD_STAGES[stage]), classes="car-detail"))
    return Page(state, nav_bar() + [f1_card(*car_items), f1_card(*build_items)])

@route
def quiz(state: State) -> Page:
    if state.question_number >= len(QUIZ_QUESTIONS):
        return Page(state, nav_bar() + [f1_card(
            Header("Quiz finished", 2),
            change_color(bold("Final score: " + str(state.quiz_score) + " out of " + str(len(QUIZ_QUESTIONS))), "#e10600"),
            LineBreak(),
            Button("Restart quiz", restart_quiz)
        )])
    return Page(state, nav_bar() + [f1_card(
        Header("F1 quiz", 2),
        "Score: " + str(state.quiz_score) + " / " + str(len(QUIZ_QUESTIONS)) + "\n",
        change_color(bold("Question " + str(state.question_number + 1) + " of " + str(len(QUIZ_QUESTIONS))), "#e10600"),
        LineBreak(),
        QUIZ_QUESTIONS[state.question_number],
        LineBreak(),
        TextBox("answer", ""),
        LineBreak(),
        Button("Submit answer", submit_answer)
    )])


@route
def submit_answer(state: State, answer: str) -> Page:
    correct = QUIZ_ANSWERS[state.question_number]

    # Questions with numeric answers accept digits only. Invalid input keeps
    # the user on the same question so they can correct their response.
    if correct.isdigit() and not answer.strip().isdigit():
        return Page(state, nav_bar() + [f1_card(
            Header("Please enter a number", 2),
            Div("This question requires a numeric answer. Please use digits only.", classes="f1-note"),
            TextBox("answer", answer),
            LineBreak(),
            Button("Submit answer", submit_answer)
        )])

    if check_answer(answer, correct):
        state.quiz_score = state.quiz_score + 1
        feedback = "Correct!"
    else:
        feedback = "Not quite. The answer was: " + correct
    state.question_number = state.question_number + 1
    return Page(state, nav_bar() + [f1_card(
        change_color(bold(feedback), "#b80500"),
        LineBreak(),
        Button("Next question", quiz)
    )])


@route
def restart_quiz(state: State) -> Page:
    state.quiz_score = 0
    state.question_number = 0
    return quiz(state)


start_server(make_starting_state())
