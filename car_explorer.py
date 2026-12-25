"""Map what a car's computers will share, for learning how they're organised. Read-only throughout.

A car computer has no folders. It has an address, and inside it numbered data items that can be asked for one at a
time. This finds which addresses answer, then which data items each one gives, using only read requests (services
19, 21 and 22) in the normal session. It never switches session, unlocks anything or writes, so nothing can change.
"""
import json
import time

import car_address
import car_modules
from i18n import t

PRESENCE_REQUESTS = ("22F190", "1902AF", "2101")
DEEP_RANGES = ((0xBC00, 0xBD00), (0x0100, 0x0200), (0xB000, 0xB100))
DEEP_SILENT_LIMIT = 40
STANDARD_ITEMS = range(0xF180, 0xF1A0)
NAMES_NOTE = "Names other than the standard F1xx items come from community profiles of other cars by the same maker, so they may not match what this car keeps there."


def known_items(make, year=None):
    """Data items the community car profiles on this laptop read for this maker. Returns {request address: {request: names}}."""
    found = {}
    if not make:
        return found
    for name in car_modules.catalog():
        if not name.lower().startswith(make.lower().replace(" ", "-")):
            continue
        for path in car_modules.local_profile_files(name).values():
            try:
                profile = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            for command in profile.get("commands", []):
                usable = car_modules.usable_command(command, year)
                if not usable:
                    continue
                hdr, _, service, argument = usable
                names = found.setdefault(hdr.upper(), {}).setdefault(service + argument.upper(), [])
                for signal in command.get("signals", []):
                    if signal.get("name") and signal["name"] not in names:
                        names.append(signal["name"])
    return found


def describe(reply, request):
    """Turn a reply into (state, text, raw hex). States: answered, refused, empty."""
    if reply[:1] == b"\x7f":
        return "refused", car_modules.refusal_reason(reply) or "Reason not known", reply.hex(" ").upper()
    echo = len(request) // 2
    data = reply[echo:]
    if not data:
        return "empty", "", ""
    number = int(request[2:], 16) if request[:2] == "22" else None
    raw = data.hex(" ").upper()
    if number is not None and number in STANDARD_ITEMS:
        date = car_modules.readable_date(data) if number in car_modules.IDENTITY_DATES else None
        return "answered", date or car_modules.readable_detail(data) or raw, raw
    return "answered", whole_text(data) or raw, raw


def whole_text(data):
    """The value as text if every byte before any padding is a printable letter, else None."""
    text = bytes(data).rstrip(b"\x00\xff ")
    if len(text) >= car_modules.READABLE_RUN and all(0x20 <= byte < 0x7F for byte in text):
        return text.decode("ascii")
    return None


async def ask(elm, header, request):
    """Ask one module for one data item. Returns (state, text, raw) or None if it stayed silent."""
    request_id = car_address.request_address(header)
    reply = await elm.module_request(request_id, header, request, keep_address=True)
    if reply is None:
        return None
    if not getattr(reply, "complete", True):
        reply = await elm.module_request(request_id, header, request, fc=True, keep_address=True) or reply
    return describe(reply, request)


async def find_modules(elm, on_progress=None):
    """Ask every possible address whether a computer is there. Returns [{header, request, how}] for the ones that answered."""
    found, addresses = [], car_address.every_request_address(elm.long_addresses)
    try:
        for index, address in enumerate(addresses):
            if on_progress:
                on_progress(index + 1, len(addresses))
            header = car_address.reply_address(address)
            for request in PRESENCE_REQUESTS:
                result = await ask(elm, header, request)
                if result is not None:
                    found.append({"header": header, "request": address, "how": request, "first": result[0]})
                    break
    finally:
        await elm.restore_addressing()
    return found


async def map_module(elm, header, known, deep=False, on_progress=None):
    """Ask one module for every data item worth trying. Returns a list of items with what each gave."""
    plan = [(request, names) for request, names in known.get(car_address.request_address(header), {}).items()]
    plan += [(f"22{item:04X}", [car_modules.IDENTITY_ITEMS.get(item, "")]) for item in STANDARD_ITEMS if f"22{item:04X}" not in dict(plan)]
    items = []
    reached, total = 0, len(plan) + (sum(end - start for start, end in DEEP_RANGES) if deep else 0)

    def reach(done):
        nonlocal reached
        reached = done
        if on_progress:
            on_progress(done, total)

    try:
        for index, (request, names) in enumerate(plan):
            reach(index + 1)
            result = await ask(elm, header, request)
            items.append(item_row(request, names, result))
        if deep and any(item["state"] == "answered" for item in items):
            before = len(plan)
            for start, end in DEEP_RANGES:
                silent = 0
                for number in range(start, end):
                    reach(before + number - start + 1)
                    request = f"22{number:04X}"
                    if any(item["request"] == request for item in items):
                        continue
                    result = await ask(elm, header, request)
                    if result is None:
                        silent += 1
                        if silent >= DEEP_SILENT_LIMIT:
                            break
                        continue
                    silent = 0
                    if result[0] != "refused" or result[1] not in ("Value not available", "Request type not supported"):
                        items.append(item_row(request, [], result))
                before += end - start
        if reached < total:
            reach(total)
    finally:
        await elm.restore_addressing()
    return items


def item_row(request, names, result):
    state, text, raw = result if result else ("silent", "", "")
    return {"request": request, "names": [name for name in names if name], "state": state, "text": text, "raw": raw}


async def explore(elm, make=None, year=None, deep=False, say=print, on_progress=None):
    """Find the car's computers and map what each will share. Returns {time, modules}."""
    say(t("Step 1 of 2: asking each of {count} possible addresses whether a computer is there ...", count=len(car_address.every_request_address(elm.long_addresses))))
    modules = await find_modules(elm, on_progress)
    say(t("Computers found: {count} ({list})", count=len(modules), list=", ".join(module["header"] for module in modules) or "-"))
    known = known_items(make, year)
    for module in modules:
        say(t("Step 2 of 2: reading what computer {header} will share ...", header=module["header"]))
        module["name"] = car_modules.LIKELY_MODULES.get(module["request"], "Unknown module")
        module["items"] = await map_module(elm, module["header"], known, deep, on_progress)
        answered = sum(item["state"] == "answered" for item in module["items"])
        say(t("  {answered} answered, {refused} refused, {silent} silent", answered=answered,
              refused=sum(item["state"] == "refused" for item in module["items"]),
              silent=sum(item["state"] == "silent" for item in module["items"])))
    return {"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "deep": deep, "modules": modules}


async def read_again(elm, last, on_progress=None):
    """Read again every item that answered before, and mark which changed. Returns a new map."""
    modules = []
    asked, total = 0, sum(item["state"] == "answered" for module in last.get("modules", []) for item in module.get("items", []))
    for module in last.get("modules", []):
        before = {item["request"]: item for item in module.get("items", []) if item["state"] == "answered"}
        items = []
        try:
            for request, item in before.items():
                asked += 1
                if on_progress:
                    on_progress(asked, total)
                result = await ask(elm, module["header"], request)
                if result is None or result[0] == "refused":
                    items.append({**item, "changed": False, "before": item["raw"], "missed": True})
                    continue
                row = item_row(request, item["names"], result)
                row["changed"] = row["raw"] != item["raw"]
                row["before"] = item["raw"]
                items.append(row)
        finally:
            await elm.restore_addressing()
        modules.append({**module, "items": items})
    return {"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "deep": last.get("deep", False), "modules": modules, "compared": last.get("time")}


def report(found, lang=None):
    """The map as text, for keeping or sharing."""
    lines = [t("ECU explorer map", lang), found.get("time", "").replace("T", " "), ""]
    for module in found.get("modules", []):
        lines.append(f"{module['header']} ({t('asked at', lang)} {module['request']}) {t(module.get('name', ''), lang)}")
        for item in module.get("items", []):
            if item["state"] == "silent":
                continue
            label = f"{item['request']}  " + (", ".join(item["names"][:3]) if item["names"] else "")
            value = item["text"] if item["state"] != "refused" else t(item["text"], lang)
            changed = f"  [{t('changed', lang)}: {item['before']} -> {item['raw']}]" if item.get("changed") else \
                f"  [{t('no answer this time, so this is from the last read', lang)}]" if item.get("missed") else ""
            raw = f"  ({item['raw']})" if item["raw"] and item["raw"] != value else ""
            lines.append(f"  {label.strip()}: {t(item['state'], lang)}: {value}{changed}{raw}")
        lines.append("")
    lines.append(t(NAMES_NOTE, lang))
    return "\n".join(lines)
