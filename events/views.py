"""Views and in-memory event catalog for the Cubyc Fest events app."""

from datetime import date

from django.shortcuts import render

EVENTS = [
    {
        "id": 1,
        "title": "CodeSprint 24-Hour Hackathon",
        "date": date(2026, 12, 18),
        "venue": "Innovation Lab, Block A",
        "description": (
            "Team up with fellow builders for twenty-four hours of rapid prototyping, "
            "mentorship, and product demos across AI, civic tech, and developer tools.\n\n"
            "Bring your laptop and charger. Midnight snacks, workspace Wi-Fi, and jury "
            "feedback from industry engineers are included for all participating squads."
        ),
        "fee": 200,
        "seats_left": 25,
    },
    {
        "id": 2,
        "title": "Battle of the Bands",
        "date": date(2026, 12, 19),
        "venue": "Main Amphitheatre",
        "description": (
            "College rock, indie, and fusion ensembles take the open-air stage under "
            "concert lighting for an evening of original compositions and high-energy covers.\n\n"
            "Full backline amplifiers, drum kit, and sound engineering support are provided "
            "by the Cubyc Fest production crew for every shortlisted band."
        ),
        "fee": 350,
        "seats_left": 0,
    },
    {
        "id": 3,
        "title": "RoboMaze Autonomous Challenge",
        "date": date(2026, 12, 19),
        "venue": "Robotics Arena, Courtyard",
        "description": (
            "Design, calibrate, and race an autonomous micro-bot through a dynamic "
            "labyrinth packed with sharp turns, dead ends, and sensor traps.\n\n"
            "Fastest completion time with zero manual intervention wins the robotics trophy "
            "along with hardware vouchers and lab showcase honors."
        ),
        "fee": 150,
        "seats_left": 1,
    },
    {
        "id": 4,
        "title": "PixelCraft UI/UX Design Jam",
        "date": date(2026, 12, 20),
        "venue": "Design Studio 204",
        "description": (
            "Transform a surprise real-world accessibility brief into an interactive "
            "interface prototype in just four focused hours of wireframing and critique.\n\n"
            "Open to solo designers and duos using any layout tool. Mentors will review "
            "typography, hierarchy, usability, and visual storytelling at the final showcase."
        ),
        "fee": 0,
        "seats_left": 6,
    },
    {
        "id": 5,
        "title": "Open Mic and Spoken Word Night",
        "date": date(2026, 12, 20),
        "venue": "Central Lawn Stage",
        "description": (
            "Share original poetry, acoustic melodies, stand-up sets, or short stories "
            "in a welcoming sunset gathering beneath string lights on the lawn.\n\n"
            "Each performer gets a five-minute spotlight slot, warm audience energy, and "
            "live acoustic support—no entry fee required to perform or listen."
        ),
        "fee": 0,
        "seats_left": 18,
    },
    {
        "id": 6,
        "title": "ShutterBug Street Photography Walk",
        "date": date(2026, 12, 21),
        "venue": "Campus Heritage Gate",
        "description": (
            "Explore light, motion, and candid campus storytelling during a guided "
            "golden-hour photography expedition followed by an editorial critique session.\n\n"
            "Participants may shoot on DSLRs, mirrorless bodies, or smartphones. Selected "
            "frames will be printed and exhibited inside the Cubyc Fest gallery pavilion."
        ),
        "fee": 100,
        "seats_left": 40,
    },
]


def event_list(request):
    """Display all Cubyc Fest events or filter them by optional ?q= title query."""
    query = request.GET.get("q", "").strip()
    if query:
        lowered = query.lower()
        events = [event for event in EVENTS if lowered in event["title"].lower()]
    else:
        events = EVENTS
    return render(request, "event_list.html", {"events": events, "query": query})


def event_detail(request, id):
    """Display full details for a single event, or a friendly 404 page if missing."""
    event = next((e for e in EVENTS if e["id"] == id), None)
    if event is None:
        return render(request, "event_not_found.html", {"event_id": id}, status=404)
    return render(request, "event_detail.html", {"event": event})


def custom_404(request, exception):
    """Render the friendly site-wide 404 page when DEBUG is False."""
    return render(request, "404.html", status=404)
