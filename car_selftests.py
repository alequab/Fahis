"""What each emissions self-test usually needs before it can finish, and what stands in its way right now.

Only conditions that two or more makers or inspection authorities agree on are given, and where they differ it says so.
The sources are in docs/CODE_NOTES.md.
"""
from car_analysis import CHANCES_TO_JUDGE, WARM_COOLANT, number

FUEL_FOR_LEAK_TEST = (15, 85)
OUTSIDE_FOR_LEAK_TEST = (4, 35)


def t(text):
    """Marks text for translation. The page translates it, so this module stays free of language."""
    return text


ALWAYS_CHECKED = t("Checked all the time while the engine runs, so ordinary driving finishes it.")
COLD_START_ONLY = t("This system works only just after a cold start, so its test needs a cold engine. Makers don't share one recipe for it.")
SPARK_NEEDS = {
    "Evaporative system": t("Keep the tank between half and three quarters full, then leave the car parked for 8 hours or more. Start it when it's 4 to 35 °C outside. The leak test can also run after you park, so don't restart or refuel right away."),
    "Catalyst": t("With the engine warm, drive at a steady 80 to 95 km/h for 10 minutes or more."),
    "Oxygen sensor": t("Drive at a steady 65 km/h or more, then slow down three times with your foot off the pedal and without braking."),
    "Oxygen sensor heater": t("Makers differ on this one. Start with a cold engine, let it idle for 10 minutes, then drive gently for a few minutes."),
    "EGR or VVT": t("Drive at a steady 70 to 90 km/h for 3 to 5 minutes, then stop and let the engine idle for 3 minutes."),
    "Secondary air": COLD_START_ONLY,
    "Heated catalyst": COLD_START_ONLY,
}
DIESEL_NEEDS = {
    "Particulate filter": t("The filter has to clean itself at least once, which happens on longer highway drives. It can take weeks."),
    "NMHC catalyst": t("Runs while the particulate filter cleans itself, so it can take weeks of normal driving."),
    "NOx aftertreatment": t("Needs 20 to 40 minutes of highway driving, sometimes just after the particulate filter has cleaned itself."),
    "Boost pressure": t("Needs highway driving with several strong accelerations, where that's safe and legal. Some makers ask for a steady speed instead."),
    "Exhaust gas sensor": t("Needs highway driving, with a few slowdowns of 10 seconds or more with your foot off the pedal."),
    "EGR or VVT": t("Makers differ on this one. A mix of town and highway driving with a warm engine gives it the best chance."),
}
WARM_ENGINE_TESTS = {"Catalyst", "Oxygen sensor", "EGR or VVT", "NMHC catalyst", "NOx aftertreatment", "Boost pressure", "Exhaust gas sensor", "Particulate filter"}
COUNTED_AS = {"Catalyst": ("Catalyst, bank {bank}",), "Oxygen sensor": ("Front oxygen sensor, bank {bank}", "Rear oxygen sensor, bank {bank}")}


def is_diesel(tests):
    """Whether these self-tests are a diesel's. Only the ones it shares with no spark engine tell."""
    return any(name in DIESEL_NEEDS and name not in SPARK_NEEDS for name, _ in tests)


def guide(name, diesel, values, counters=None):
    """Say what one unfinished self-test needs, and add notes from the car's readings, as [(text, values)]."""
    needs = (DIESEL_NEEDS if diesel else SPARK_NEEDS).get(name, ALWAYS_CHECKED)
    return {"needs": needs, "notes": blockers(name, diesel, values) + life_note(name, counters)}


def blockers(name, diesel, values):
    """What in the latest readings would keep this test from running now."""
    fuel, outside, coolant = (number(values.get(pid)) for pid in (0x2F, 0x46, 0x05))
    found = []
    if name == "Evaporative system" and not diesel:
        if fuel is not None and not FUEL_FOR_LEAK_TEST[0] <= fuel <= FUEL_FOR_LEAK_TEST[1]:
            found.append((t("The tank is {value}% full now. Most cars need it between 15 and 85% for this test."), {"value": round(fuel)}))
        if outside is not None and not OUTSIDE_FOR_LEAK_TEST[0] <= outside <= OUTSIDE_FOR_LEAK_TEST[1]:
            found.append((t("It's {value} °C outside now, beyond what this test allows."), {"value": round(outside)}))
    if name in WARM_ENGINE_TESTS and coolant is not None and coolant < WARM_COOLANT:
        found.append((t("The engine still has to warm up."), {}))
    return found


def life_note(name, counters):
    """Whether this test has ever finished on this car, if its engine computer counts that."""
    tests = [test for found in (counters or {}).values() for test in found["tests"] if test["name"] in COUNTED_AS.get(name, (name,))]
    never = [test for test in tests if not test["finished"] and test["chances"] >= CHANCES_TO_JUDGE]
    if never and len(never) == len(tests):
        return [(t("It has never finished over this car's life, out of {chances} chances, so something may be stopping it."), {"chances": sum(test["chances"] for test in never)})]
    if never:
        return [(t("Never finished over this car's life, out of {chances} chances: {names}. Something may be stopping it."),
                 {"chances": max(test["chances"] for test in never), "names": [(test["name"], test["bank"]) for test in never]})]
    finished = sum(test["finished"] for test in tests)
    return [(t("It has finished {finished} times over this car's life, so it does work on this car."), {"finished": finished})] if finished else []
