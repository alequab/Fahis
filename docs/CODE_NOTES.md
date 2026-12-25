# Code notes

Notes on why the code does what it does, and what was seen on real cars and a real adapter, grouped by file, then by function or constant.

## bridge.py

### `answer`

- `except Exception as error`: The page waits for every answer, so a failure must still send one.

### `serve`

- `default=str`: Something that can't be written as JSON must not hold back a whole answer. After a full disk ended a recording, the live log held an error object, and that page got no answers from then on.

## car_address.py

### Whole file

- The long addresses follow ISO 15765-4: 18DB33F1 asks every computer, 18DAxxF1 asks one, and 18DAF1xx is its answer. No car with long addresses has been tried.

### `every_request_address`

- A short reply address is the request address plus 8, so only low digits 0 to 7 can be requests.

### `header_command`

- `address[-6:]`: The adapter's `ATCP` setting supplies the leading 18, and 18 is its default. See the ELM327 data sheet.

## car_analysis.py

### Constants

- `GASOLINE_AIR_RATIO` and `GASOLINE_GRAMS_PER_LITRE`: Roughly stoichiometric air to fuel ratio, and grams per litre, for gasoline.
- `WARM_COOLANT = 70`: C, from which fuel trims and sensors are judged
- `LONGEST_GAP_SECONDS = 5`: a longer gap between updates isn't counted as driving time
- `TRIM_WARN, TRIM_BAD = 10, 25`: percent of fuel added or removed
- `ROUGH_IDLE_RPM = 80`: spread of idle speed
- `IDLE_BELOW_RPM = 1300`: faster than this with the car stopped is someone pressing the pedal
- `PEDAL_REST_MARGIN = 3`: percent above the lowest pedal reading that still counts as released
- `ENGINE_SETTLED_SECONDS = 5`: after stopping, before intake pressure is compared with the outside air
- `PLAUSIBLE_FUEL_USE = (2, 60)`: L/100km; outside this the estimate is wrong, so it isn't shown
- `HARD_ACCELERATION` and `HARD_BRAKING`: 10 and -12 km/h, gained or lost each second
- `PUSH_ENDS_BELOW`: 4 km/h, gained or lost each second. A hard push goes on until it falls below this, so one long push counts once.
- `TREND_KM = 3`: a shorter visit says little about fuel use
- `OXYGEN_MONITORS, CONSTANT_TESTS`: Tests 01 to 04 of an oxygen sensor monitor are fixed settings, not measurements (SAE J1979 2002, table 157), so they have no room to a limit.
- `NEAR_LIMIT = 0.1`: share of the range between the limits
- `VISITS_TO_TRUST = 3`: One real car has self-tests that sit close to a limit on every visit, and each visit reported them as news.
- `COUNTER_TOP = 65535`: The counters start again from zero after this (13 CCR 1968.2 (g)(5.2.1)(B)), so a small count after one near the top isn't a new computer.
- `CHANCES_TO_JUDGE = 50`: Fahis's own choice. No published number says how many chances a self-test should need.
- `COLD_AFTER_SECONDS = 900`: an engine still cold after this long may have a thermostat stuck open
- `COLD_COOLANT = 45`: C, at or below which a start counts as cold
- `COLD_START_WITHIN = 90`: seconds of running by which the connection must have begun
- `COLD_WINDOW = 180`: seconds after a cold start that sensors are watched

### `DriveStats.__init__`

- `self.speed_before = None`: (time, km/h)
- `self.pushing = 0`: 1 while a hard acceleration is under way, -1 for braking
- `self.engine_off_gap = Tally()`: intake pressure minus barometric pressure with the engine stopped
- `self.pedal_rest = None`: the lowest pedal reading seen, which is the pedal released
- `self.cold_start = None`: whether this connection began with a cold engine, once known
- `self.closed_after = self.warm_after = None`: seconds of running before closed loop, and before warm
- `self.stopped_since = None`: when the engine was first seen stopped

### `DriveStats.update`

- `running`: A switched-off car keeps its last engine speed on the page, and that must not count as engine time.

### `headroom`

- A result equal to its limit passes (SAE J1979 2002), so 0 is at the limit and still inside it.
- `scale`: With one limit there's no range to measure against, so the larger of the limit and the value stands in for it.

### `check_starts`

- `52 * years`: Less than one start a week. A low count can also mean little driving, an update or a disconnected battery, and no maker publishes a normal number, so the text names those too.
- Clearing codes doesn't reset these counters, by the same California rule the counters come from: 13 CCR 1968.2 (g)(5.2.1)(B) and, for engine starts, (d)(5.5.2), https://www.law.cornell.edu/regulations/california/13-CCR-1968.2

### `light_state` and `unread_computers`

- A car whose engine computer missed the requests was shown as "No faults reported". Silence isn't an answer, and the gearbox computer can't speak for the check engine light.

### `used_car_check`

- `since`: Cars differ in which of the two they report, so each is named only if it's there.
- Clearing erases every code, so any there now was set again since. The clear didn't hide them for long.

### `drive_summary`

- `believable = use is None or low <= use <= high or stats.distance_km < 3`: short trips are mostly idling

## car_copy.py

### Constants

- `REPLIES_KEPT`: Replies kept for each request. Live values change, so several are kept to play back in turn.
- `CHANGING_SERVICES`: Requests that change the car's memory. They are never kept, and a copy never pretends to carry them out.
- `LAST_REPLIES`: Anything but a live value plays from the last few replies. From the start, a copy saved because of a new fault opened without it.
- `REPLAY_DELAY_SECONDS`: The tests set it to 0.

## car_explorer.py

### Constants

- `PRESENCE_REQUESTS`: Asked of every address to see if a computer is there. Any answer counts, even a refusal: only silence means nothing.
- `DEEP_RANGES`: Number ranges a computer may keep its own data items in, asked only in a deep map. Kia uses BCxx on its body computer.
- `DEEP_SILENT_LIMIT = 40`: silent replies in a row before moving on from a range
- `NAMES_NOTE`: Item names come from community profiles of every model by the same maker, so a gasoline car showed diesel names.

### `describe`

- `echo = len(request) // 2`: the positive reply repeats the request after its first byte
- Zeros and other binary values are real data, such as a door switch that reads 00 when closed, so only text is shown as words and everything else as the bytes themselves.
- Other items hold measurements, where a few bytes can happen to be letters: a real engine's E004 showed '"1I1'. So they're shown as words only when the whole value is text.

### `known_items`

- `make.lower().replace(" ", "-")`: The catalog joins words with hyphens, as in Land-Rover-Defender.

### `map_module`

- `items.append(item_row(request, [], result))`: only items that exist are worth listing
- `if reached < total`: A deep map leaves a range early when nothing answers. The last step is still reported, so the next line of text starts on a line of its own.

### `read_again`

- Silence isn't a new value. A real car switched off mid-read gave 44 empty "changes" and an emptied map, so a missed item keeps what it had and is only marked as missed.

## car_modules.py

### Constants

- `READ_ONLY_SERVICES`: Only read requests may be sent to modules: read codes (18, 19) and read values (21, 22).
- `UNSUPPORTED_SETTINGS`: Command settings this tool doesn't handle. din/dout would open a special diagnostic session, which goes beyond plain reading. The others need addressing or connection setup it doesn't do.
- `MAX_SILENT`: Stop asking a module after this many requests in a row get no reply.
- `UDS_READ_CODES`: Mask AF leaves out "test not completed" entries. Asking for everything (FF) got a reply of 359 bytes from a real engine module, which came back cut off after the first frame.
- `IDENTITY_ITEMS`: The standard identity items a computer can be asked for (ISO 14229), all read without unlocking anything.
- `SWEEP_SILENT_AFTER_ANSWER`: Some computers stay silent on items they don't have instead of refusing, so one that has answered gets more room.
- `READABLE_RUN`: Shortest stretch of letters and digits worth showing from a value that's partly binary.
- `ECU_SILENT_LIMIT`: Stop asking a computer about itself after this many silent replies in a row.
- `REFUSALS`: Why a module refused a request, from its reply 7F \<service> \<reason>.
- `TRY_AGAIN`: Reasons that mean ask again, with the seconds to wait first.
- `STATUS_DETAILS`: What the other status bits of a UDS fault record mean. See ISO 15765-3 for the bits.
- `REPEATED_BYTES`: How much of the request a reply repeats after its first byte. A reply that repeats something else answers an earlier request.
- `LIKELY_MODULES`: What the Picanto profile's signals suggest each module does. Other cars may differ.

### `read_identity_items`

- `break`: a computer that didn't answer any standard item won't answer the rest
- Every computer asked has already answered normal requests, so all 32 standard items are worth asking.

### `download_profile`

- `files = ["default.json"]`: the listing can be rate limited; the raw file usually isn't
- Written whole or not at all, as a half-written profile would fail every time and never be fetched again.

### `decode_uds_codes`

- `continue`: It reports tests that haven't finished, not a fault that happened.

### `decode_standard`

- `absent`: The first byte of some values says which sensors the car has. One it lacks came out as -40 °C.

### `scan_modules`

- A long list needs the adapter to tell the module to carry on, which isn't automatic for every address.

### `readable_detail`

- `return None`: A real transmission computer filled its part number with FF.
- Some computers mix text with binary, as a real transmission did in its part number and description. The readable stretches are what a person can use, so they're shown and the binary is left out.

### `read_ecu_details`

- A real transmission computer answered two of these, skipped one, and could still have answered more.
- A long reply needs the adapter to tell the module to carry on, which isn't automatic for every address.

## car_recordings.py

### Constants

- `TAIL_BYTES`: The last row is found from the end of the file, so the list opens quickly however long the drives are.
- `MAX_BYTES`: A 95-minute drive takes about 1 MB, so only something that isn't a recording, or one left running for days, is larger.

### `car_mark`

- People share recordings, so the file beside them holds a mark instead of the VIN. A plain hash isn't enough: for a known model and year, trying every serial number takes seconds. So the mark also needs a secret from `settings.json`, which stays in another folder.

### `listing`

- `demo`: Demo pages get shared and screenshotted, so they never list real drives.

### `Recording.read_rows`

- `len(cells) == len(self.columns) + 1`: a row cut off by a crash or a full disk
- `max((stamp - before).total_seconds(), 0)`: The laptop's clock can go back in the middle of a drive.

## car_selftests.py

### Whole file

- Makers publish these conditions for repair shops, and they differ. Only what at least two of the sources below agree on is given. Nothing published was found for secondary air or a heated catalyst.
- Fuel level, parking time and temperature: [New York](https://dmv.ny.gov/brochure/what-do-you-mean-my-cars-not-ready), [New Jersey](https://www.nj.gov/mvc/pdf/inspections/Readiness_Brochure.pdf).
- Gasoline: [Toyota](https://www.ih8mud.com/tech/tsb/LexusLX450/eg002l02.pdf), [Ford](https://www.fordservicecontent.com/Ford_Content/catalog/motorcraft/OBD-Operations-Summary-Gasoline-2020-2023.pdf), [Subaru](https://static.nhtsa.gov/odi/tsbs/2016/SB-10083914-0699.pdf), [Prius](https://attachments.priuschat.com/attachment-files/2022/11/229906_Readiness_Monitors.pdf), [Kia](https://static.nhtsa.gov/odi/tsbs/2015/MC-10089083-5448.pdf).
- Diesel: Volkswagen [1](https://static.nhtsa.gov/odi/tsbs/2014/MC-10124424-9999.pdf) and [2](https://static.nhtsa.gov/odi/tsbs/2015/MC-10123033-9999.pdf), [Ford](https://www.fordservicecontent.com/Ford_Content/catalog/motorcraft/obd-summary-diesel-2023.pdf), Ram [1](https://static.nhtsa.gov/odi/tsbs/2015/MC-10217426-9999.pdf) and [2](https://static.nhtsa.gov/odi/tsbs/2024/MC-11001020-0001.pdf), [Mercedes](https://static.nhtsa.gov/odi/tsbs/2024/MC-11011223-0001.pdf).
- Eight weeks for a diesel against two for gasoline: [EPA](https://www.epa.gov/system/files/documents/2022-08/diesel-obd-im-readiness-14k-pounds-gwr-best-practices.pdf).

### Constants

- `FUEL_FOR_LEAK_TEST` and `OUTSIDE_FOR_LEAK_TEST`: Percent of a full tank, and °C. The warning uses the wide range that Ford gives, 15 to 85%.

### `ALWAYS_CHECKED`

- Misfire, fuel system and components: the car checks these all the time the engine runs.

## car_systems.py

### Constants

- `SYSTEMS`: id, name, what it covers. Shown on the page in this order.
- `NEEDS_PROFILE`: Standard OBD says little about these, so the page points to where more can be found.
- `_PATH_SYSTEMS`: Community value definitions, by the first part of their path.
- `_CODE_SYSTEMS`: Fault codes by their second and third characters, from the SAE ranges. Maker-specific P1 and P3 codes aren't covered by these ranges, so they stay under Engine rather than guessing.
- `_ELECTRICAL_CODES`: Low voltage and charging codes sit inside the ranges above but belong with the battery.

### `test_group_system`

- `return "engine"`: valve timing and misfire
- `return "fuel_air"`: fuel system and boost pressure

## demo.py

### Constants

- `DEMO_TESTS`: Detailed self-tests: one inside its limits, one outside them, and one that hasn't run.
- `DEMO_COUNTERS`: Drives, engine starts, then how often each self-test finished and had the chance. The leak test gets far fewer chances, as it does on a real car.
- `REPLY_SECONDS`: The tests set it to 0.

### `live_bytes`

- `0x01: [0x81, 0x07, 0xE5, 0x04]`: light on, one code, evaporative test not finished

### `DemoTransport.reply`

- `command = command[:4]`: the last digit only says how many replies to expect

## dtc_codes.py

### Constants

- `VIN_MAKERS`: The first characters of a VIN name the maker, longest prefix first. Fahis has a code list for only some of them. The others were added so a saved car has its maker's name, and so another maker's repair plans stay hidden. Codes that two brands share, such as 5XY for Hyundai and Kia, are left out. Taken on 2026-12-25 from [Wikibooks](https://en.wikibooks.org/wiki/Vehicle_Identification_Numbers_(VIN_codes)/World_Manufacturer_Identifier_(WMI)), and checked against [NHTSA's database](https://vpic.nhtsa.dot.gov/api/) for the ones it holds.
- `SAME_WORDS`: What people type, and what the code list calls it.
- `SHORT_WORD`: A word this short must match a whole word, or "map" would find "mapped" and "o2" would find "o2xx".

### `dtc_details`

- A code is shown in Arabic only if every one of its texts has been translated, as a half-translated list is harder to read than one in English.

## garage.py

### Constants

- `TEST_HISTORY_GAP_SECONDS = 3600`: readings closer together than this are the same visit
- `REFUELLED_BY_PERCENT = 10`: percent of the tank
- `YEAR_LETTERS`: VIN position 10 gives the model year. It repeats every 30 years, so this reads it as the most recent cycle.

### `car_key`

- `replace(", ", "")`: Two calibration IDs from one computer used to be saved run together. A car known only by them must keep the same file.

### `load_car`

- `path.replace(path.with_suffix(".damaged"))`: keep it for inspection and start fresh

### `test_keys`

- One real car reports the same self-test twice under one number, and the second value replaced the first.

### `summaries`

- `except OSError`: a file another program holds open hides one car, not all of them

### `remember_connection`

- `return {}`: Nothing identifies this car, so a record couldn't be matched to it later.

### `remember`

- `modules`: Which computers answered, and which one reported each code. A code missing from a reading only counts as gone if its computer answered that time.
- `since_clear`: How far and how many warm-ups since codes were cleared. A drop between readings means a clear in between.

### `remember_ecus`

- Some items arrive late or not at all on a visit, so one missing now isn't a change.

### `fault_followup`

- `clears.add(index)`: codes were cleared after the earlier reading and before this one

### `came_back`

- `after_clear`: A clear between its last showing and its return: one just before it went missing, or while it was gone.

### `save_session`

- A new connection. A fuel level well above where the last one ended means the car was filled up in between.

## i18n.py

- `"module {header}"` and the other Arabic module texts: The invisible marks keep a code like 7E8 in one piece inside Arabic text.

## obd_tool.py

### Whole file

- Wrapped in t(), the text in this file is shown in the user's language; see i18n.py.

### Constants

- `SUPPORTED_PROTOCOLS`: CAN with 11-bit and 29-bit addresses. Replies are parsed as CAN frames, so the older ways a car can answer are refused by name (`OTHER_PROTOCOLS`) instead of being called silent.
- `ADAPTER_NAME_HINTS` and `SERIAL_SERVICES`: The names and Bluetooth LE services of adapters that owners and other projects have described. Only `FFF0` has been tried on a real adapter. `18F0`: [OBDLink CX](https://support.obdlink.com/support/solutions/articles/43000746707-obdlink-cx-adapter-notes), [Vgate iCar Pro](https://stackoverflow.com/questions/61427535). `E7810A71`: [vLinker FD](https://github.com/SergeNS-mne/dpf-car-monitor/blob/main/reports/BLE_PROFILE.md). `FFF0`: [Veepeak](https://stackoverflow.com/questions/61090365), [Konnwei](https://github.com/andrewgould/ha-elm327-ble). `FFE0`: [LELink](https://github.com/pbutterworth/nissan-leaf-obd-ble).
- `DECIMALS`: Lambda moves by thousandths, and an oxygen sensor's voltage by hundredths. One decimal hid both.
- `LATE_REPLY_SECONDS`, `NAME_SECONDS` and `NAME_TRIES`: How long a late reply gets to arrive, then how long and how often to wait for the adapter's name. An adapter that's still busy drops the first request it gets.
- `AUTO_STOP_SECONDS`: A car that stops its engine at a red light is still on the same drive.
- `CLEAR_WAIT_SECONDS`: The window gives the backend 6 seconds to exit, so this has to be shorter.
- `KEEP_AWAKE` and `ALLOW_SLEEP`: Values for Windows's SetThreadExecutionState. A log of a real drive has a gap of six minutes where the laptop went to sleep.
- `USE_COUNTERS`: The order of the numbers in service 09 items 08 (gasoline) and 0B (diesel). The first 16 of item 08 are in SAE J1979 2002, tables G7 and G8. The last four and item 0B follow [Wikipedia's list](https://en.wikipedia.org/wiki/OBD-II_PIDs), which is a weaker source. One real gasoline engine answers with all 20.
- `MISFIRE_TEST_NAMES`: SAE J1979 2002, tables 160 and 161.
- `RUNS_TO_THE_END`: A clear can't be half done. The battery check takes seconds, and it resets the adapter.
- `CODES_SHOWN`: enough to choose from, and quick to draw
- `FUEL_STATUS`: 0 means closed/open loop doesn't apply right now: an engine that's off, or a diesel at any speed.
- `LIVE_PIDS`: pid: (name, unit, formula taking the data bytes)
- `LIVE_PIDS[0x5C]`: A tested diesel always sends 00 here with a warm engine, which means no sensor rather than -40.
- `LIVE_PIDS[0x2D]`: On a tested car FF came almost only with no EGR commanded, so it means no figure rather than +99%.
- `for _base in (0x24, 0x34)`: Cars use one range or the other for wideband oxygen sensors.
- `for _index, _pid in enumerate(range(0x14, 0x1C))`: These names follow the layout of PID 13. A car that reports PID 1D instead has two sensors to a bank, so its PID 16 is bank 2 sensor 1, and B1S3 is the wrong name for it. No such car has been tried.
- `FAST_PIDS`: Read on every update; everything else takes turns so the fast values stay responsive.
- `GROUP_SLOW_PER_STEP`: When the car accepts several values in one request, far more of the slow ones fit in each update.
- `GROUP_SIZES`: Some adapters only manage a shorter list, so try these sizes before giving up on grouping.
- `SINGLE_FRAME_GROUP_BYTES`: Room in one CAN frame for grouped values, each taking its PID byte plus its data. A reply that fits comes back about one Bluetooth interval sooner, measured at 240 ms against 300 ms on a real car.
- `SOURCE_MISSES_ALLOWED`: Replies a value's usual module can miss before another module's answer is used instead.
- `READS_BEFORE_COUNTING` and `SINGLE_FRAME_DATA_BYTES`: Reads of a value before trusting how many modules answer it, and the largest reply in one CAN frame.
- `FAST_STALE_SECONDS` and `SLOW_STALE_SECONDS`: A value older than this is marked as old. Slow values normally come round about every 20 seconds.
- `INDEX_PIDS`: PIDs that list other PIDs rather than holding a measurement.
- `THIS_DRIVE_PID`: Self-tests for this drive. The community definition reads these flags the opposite way round.
- `REFRESH_SECONDS`: How often a long session rereads the check engine light and fault codes. The page tells the driver "every minute".
- `CHARGING_ALERT_SECONDS`: Alternators on many modern cars dip for short periods, so only a lasting problem gets an alert.
- `CHARGING_RESTING_ALERT_SECONDS` and `CHARGING_DISCHARGING_VOLTS`: Some cars stop charging for minutes at a time to save fuel, resting near battery voltage, so wait longer there. Below the discharging level the battery is really being drained, so the shorter wait applies.
- `IDENTITY_COMMANDS` and `IDENTITY_REPLY`: Replies that identify the car stay out of the live log, since people share screenshots of it. The second one catches a VIN that arrives late, under another command.
- `BUS_PROBLEM_REPLY`: What the adapter says when the fault is in the connection to the car, rather than the car being quiet.
- `RESPONSE_PENDING`: A module that needs longer replies 7F \<service> 78, then has up to 5 seconds (ISO 15765-3), plus 20% tolerance, before it must answer or say so again. One real engine module repeated this for 30 seconds working out its calibration check.
- `TEST_UNITS`: Mode 06 units from SAE J1979: unit ID: (signed, scale, unit, offset)
- `O2_TEST_NAMES`: What the standard test numbers mean for oxygen sensor monitors. Higher numbers are defined by each maker.
- `FINGERPRINT_ITEMS`: What each computer says about its software. A change between visits means new software: an update, or a reflash.
- `WEB_ACTIONS`: What the web app can run on the car. `live` and `log` are terminal commands, since they never end.
- `MOMENT_SECONDS`: Readings kept from before and after something new goes wrong, so the moment itself can be looked at later.
- `CRANK_SEEN_DROP = 0.7`: a dip smaller than this isn't a start

### `parse_can`

- `continue` for a frame of kind 2: Not part of a message in progress, so it changes nothing.
- A new message replaces an earlier one, such as "please wait" before the answer.
- Frames are numbered, so a lost or repeated one must not shift the bytes after it into the wrong place.
- `continue` when `length is None`: only flow control or stray frames, so this module sent no message

### `TextTransport.send`

- `replace("\x00", "")`: some adapters send stray NULs
- `self.owed`: What the adapter still has to send before it's back in step, or None. In a real log the laptop woke from sleep and one reply came after its wait had ended. From then on, every answer was taken for the request after its own.

### `MeasuredTransport.send`

- `self.stop_asked = False`: Cleared before it raises, so the clean-up after a stopped command can still use the adapter.
- `raise OBDError(ADAPTER_RESTARTED)`: It lost its settings, so they must be sent again.
- `raise OBDError(ADAPTER_SILENT)`: Waiting out every remaining request could take minutes.

### `TextTransport.settle`

- Waiting a fixed time for the real answer only worked for fast cars. One that takes 0.35 s stayed one answer behind for the rest of the drive. The adapter's name can't be mistaken for anything else, so it marks where the old answers end.

### `ELM.__init__`

- `self.can_group = None`: None until tried on this car
- `self.group_off_at = None`: when grouping stopped after it had been working
- `self.sources = {}`: the module each value is read from, so it doesn't jump between modules
- `self.sizes = {}`: bytes each value used when this car answered it alone
- `self.busy = {}`: when each module last said it needs more time
- `self.heard = {}`: when each module last answered anything
- `self.explorer = None`: the latest explorer map, and the one before it for comparing
- `self.calibration = {}`: filled in when asked, or whenever a slow module finally answers

### `ELM.setup`

- `self.protocol`: Some adapters don't say, but only a car on CAN could have given the reply just read.
- `removeprefix("A")`: The adapter puts an A before a protocol it found by itself. A lone A means it hides the number.

### `ELM.request_all`

- `reply.complete`: A list of codes that was cut off would look like a shorter list.

### `ELM.module_request`

- `repeated`: A reply to an earlier request names another item, so it isn't taken as this one's value.

### `ELM.read_scales`

- Byte D of PID 4F is the top of the intake pressure scale, in steps of 10 kPa. A real turbo car sends 2D, which is 450 kPa, so its readings were shown at just over half. See https://diag.net/discussion/stoag3hkq40auexqv5dwizw75q

### `ELM.supported_pids`

- `PID_RANGE_ATTEMPTS`: A car can miss a request, and a missed first range would hide every live value.

### `ELM.counted_request`

- `self.use_counts = False`: this adapter doesn't understand it

### `ELM.from_usual_module`

- `return None`: It said it would be back, so keep its last reading.

### `ELM.read_group`

- A value whose usual module missed this reply stays None, so it keeps its last reading without asking again.
- `if len(answers) >= 2`: any module answering the whole list proves grouping works
- One lost reply doesn't prove anything, so only a clear refusal or the shortest list ends the trial.

### `ELM.read_pids`

- A car that accepted groups before may only have gone quiet for a moment, so try once more now and then.

### `decode_test_results`

- `state = "not_run"`: A test that hasn't run yet reports nothing but zeros.
- `open_low` and `open_high`: A limit of all zeros or all ones is the end of the range, so it isn't really a limit.

### `code_lines`

- Not answering doesn't mean no faults, so say so. Some cars never answer the permanent request.

### `read_freeze_frame`

- `payload`: only this module's values describe its fault

### `read_identity`

- `replies`: a module missed here would be forgotten for the session
- Some cars only give the VIN when the engine module is asked directly.

### `read_snapshot`

- `raise OBDError(CAR_SILENT)`: Connect again rather than stay connected with nothing to read.

### `format_report`

- A real car's report read "EGR error  Not reported %", so the unit goes only with a number.

### `page_saved_values`

- `written`: Records saved by earlier versions still hold "Not reported %", and wrote °C as C.

### `fuel_use`

- Two figures rather than one that changes its unit: a graph of the old one mixed litres an hour with litres per 100 km in stop-and-go traffic.

### `earlier_visits`

- `fuel.append(float(match.group()))`: visits saved before fuel was kept per visit

### `LiveReader.__init__`

- `self.updates = 0`: lets the page skip redrawing until there's something new
- `self.last_reading`: The page showed the clock as "updated", even while a scan held up the readings for a minute.

### `LiveReader.store`

- `return`: A missed reply keeps the last value, and age_note marks it if it gets old. It isn't a sign of life either: a value the car never answers would hide that the car has gone silent.

### `LiveReader.step`

- `slow_count`: Short lists take more requests, so they carry one slow value to keep the fast ones quick.

### `enable_console_ansi_codes`

- turns on ANSI screen clearing in older Windows consoles

### `run_log`

- `encoding="utf-8-sig"`: utf-8-sig lets Excel read Arabic headers correctly.

### `adapter_rating`

- `elm.can_group is None`: Until grouping has been tried, an adapter that turns out to answer several values would be called slow.

### `car_identity`

- Only a VIN of the right shape says where the car was built. The letters I, O and Q are never used.

### `CommandStopped`

- It isn't an OBDError, so code that expects trouble with the adapter doesn't take it for that and carry on.

### `Job`

- `changes = 0`: counts every change to any job, so the page can skip fetching outputs it already has

### `DashboardApp.__init__`

- `self.cars`: Demo pages get shared and screenshotted, so they never list real saved cars.
- `self.link = None`: the adapter currently connected, even while it's still reading the car
- `self.adapter = None`: the adapter that last answered, while the car itself isn't answering
- `self.link_state = "on"`: "stopping" and "off" follow the Disconnect button
- `self.recent = deque()`: (clock, time, values) for the last half minute
- `self.moment = None`: set while the half minute after a new problem is being collected
- `self.was_disconnected = False`: whether Disconnect had been pressed before a copy was opened
- `self.recording_declined = False`: The driver stopped a recording that began by itself, so it stays off until the engine starts again.
- `self.recording_problem = None`: Why this drive isn't being recorded, as (text, values). Somebody who asked for every drive to be recorded has to see it on any page, not only in the live log.
- `self.moments_of = None`: The car the saved moments belong to. They stay on the page when the same car reconnects, and go when another one does.
- `self.switching = False`: Letting go of an adapter takes up to 2 seconds. Until then the last car's readings are still held, and they were shown under the name of the copy being opened.

### `DashboardApp.close_car_copy`

- `self.stay_disconnected`: The driver was told the adapter is safe to unplug, so closing a copy mustn't start looking for it again.

### `DashboardApp.watch_moment`

- `self.known_trouble = trouble`: what was already wrong when the connection began isn't news

### `DashboardApp.refresh_parts`

- `return`: A command such as clear read everything again meanwhile, so this older reading mustn't be saved over it.

### `DashboardApp.clearing`

- A queued clear hasn't sent anything yet, so it can be dropped. It used to block Disconnect for as long as the commands before it ran.

### `DashboardApp.run_job`

- `elm.transport.stop_asked = False`: A stop that came as the command ended would otherwise end the live readings.
- `await elm.restore_addressing()`: Stop can land in the middle of the clean-up itself. The adapter was then left talking to one computer, and a clear sent after that reached only that one.
- `except OSError as error`: no internet is no reason to drop the car
- `await elm.setup()`: the battery check resets the adapter
- `job.status`: Once the command itself has finished, trouble reading the car again doesn't undo it.
- `raise` after `except (OBDError, ValueError)`: the adapter or car needs connecting again
- `raise` after `except Exception`: the connection is probably gone, so reconnect

### `DashboardApp.api`

- `/api/jobs`: The page asks often while a command runs. Outputs can be large, so they're only sent when something changed.
- `/api/reports`: Demo pages get shared and screenshotted, and real reports can contain a VIN.
- `/api/car/delete`: `self.elm.forgotten`: The connected car was saved again within 30 seconds, as an empty record.

### `DashboardApp.state`

- `state["session"] = self.connections`: changes with every new connection, so the page can drop the last car's graphs

### `DashboardApp.explorer_version`

- A deep map can be 670 KB, and it was sent with every state, several times a second.

### `DashboardApp.start_recording`

- `while True`: never write over a recording made earlier in the same second
- `written`: Readings taken before recording began aren't measurements from the recording.

### `DashboardApp.record_row`

- `cells`: A blank cell means no new reading came, so a value held from earlier isn't mistaken for a measurement.

### `DashboardApp.session`

- `self.save_moment(elm)`: a connection lost mid-way still keeps what led up to the problem

### `DashboardApp.connect`

- `elm.demo = True`: keeps it out of the saved cars, as it isn't a new visit to the car

### `DashboardApp.run`

- `raise`: the app itself is closing
- `continue`: only the connection was stopped, by the Disconnect button or a car copy
- `self.fail_waiting_jobs()`: or a queued command could run on the next car to connect
- `self.adapter`: Only a silent car proves the adapter is still there; any other failure may mean it's gone.

### `run_start_test`

- `offset`: Adapters often read high or low. The car's own reading, taken at the same moment, corrects for that.

### `run_battery`

- On a tested car the adapter read about 1 V higher than the car's own module, across several drives.

### `run_explore_again`

- `last`: Each terminal command is a new run, so the map comes from the saved car. Demo mode and car copies never read a real car's map.

### `run_clear`

- The web app asks for the typed confirmation before it queues this command.
- `holding`: One computer can accept a clear while another refuses it, so every one that holds codes has to confirm, and so does the engine computer. If it never answered the request for codes, the gearbox's word isn't enough.

### `wifi_address`

- Only private addresses are accepted, so a typing mistake can't send requests to a computer on the internet. The usual address, 192.168.0.10:35000, is from [OBDLink](https://www.obdlink.com/mxwf/troubleshooting-guide/) and [Car Scanner](https://www.carscanner.info/wifi/).

### `answering_transport`

- `if len(pairs) == 1`: The tested adapter has one pair, so nothing changes for it. [One project](https://github.com/Daniel085/OBD_Battery-diagnostics) found an adapter that lists a pair which ignores everything sent to it.

### `connect_and_run`

- Keep modules seen on earlier visits, so one that's silent today still gets reported.

### `main`

- Fetch and check the profile first, so a mistake doesn't use up battery connecting.

## test_obd_tool.py

### `EverythingTests.test_several_values_in_one_request_when_the_car_allows_it`

- `"010C0D"`: 7E8's reply is cut off after its first frame, so only 7E9's complete one may be used.

### `EverythingTests.test_lost_group_reply_tries_a_shorter_list`

- `await elm.read_pids(pids)`: the list of 4 gets no reply, so the next try is shorter

### `EverythingTests.test_short_lists_are_packed_into_single_frames`

- `elm.next_group([0x24, 0x0C])`: too large to share a frame

### `EverythingTests.test_a_silent_adapter_ends_the_connection_quickly`

- `await elm.transport.send("010C")`: a reply starts the count again

### `EverythingTests.test_live_log_records_and_reviews_traffic`

- `self.assertEqual(by_command["0902"]["reply"], [])`: it identifies the car

### `EverythingTests.test_records_and_self_tests_reach_the_page`

- `self.assertEqual([r["hdr"] for r in records], ["7E0"])`: the demo's transmission keeps no records

### `EverythingTests.test_a_group_reply_never_guesses_at_unexpected_bytes`

- `self.assertEqual(split([0x41, 0x0C, 1, 2, 0x0D]), {})`: cut short
- `self.assertEqual(split([0x41, 0x0C, 1, 2, 0x05, 3]), {})`: not asked for
- `self.assertEqual(split([0x7F, 0x01, 0x12]), {})`: a refusal

### `EverythingTests.test_grouped_updates_reach_slow_values_much_sooner`

- The first update tries it with 2 slow values, then each later one takes 8.

### `FaultDataTests.test_a_makers_code_is_only_named_for_that_makers_car`

- `dtc_codes.set_car_make("Hyundai")`: no list for this make, so it stays honest

### `CatalogTests.test_usable_commands`

- `{**good, "din": "03"}`: opens a special session
- `{**good, "cmd": {"2E": "F190"}}`: write
- `{**good, "cmd": {"14": "FFFFFF"}}`: clear codes
- `{**good, "cmd": {"22": "40;00"}}`: could inject another command
- `{**good, "hdr": "18DA"}`: 29-bit

### `BridgeTests.test_readme_opens_with_basmala_then_arabic_then_english`

- The opening is one plain Kufic picture with both lines in its alt text: the GitHub phone app loads no \<picture>.

### `BridgeTests.test_page_only_loads_its_own_content`

- `FAHIS_DEBUG_PORT`: The debugging port that tests use must never be in a release build.

### `StandardValueTests.test_tested_decoders_stay_first`

- `LIVE_PIDS[0x5D]`: OBDb's definition of this PID gave -210 on a reply that really means about 1.

### `LongSessionTests.test_resting_voltage_waits_longer_than_a_real_fault`

- `self.app.reader.values = {0x42: 11.9, 0x0C: 2000.0}`: draining the battery, and the wait starts again

### `NewFeatureTests.test_code_that_comes_back_is_pointed_out`

- Gone and back with no clear seen, as in readings saved before clears were tracked.
- Its computer being silent isn't the code going away.
- A clear seen while the code stays gone isn't a return.

### `NewFeatureTests.test_start_test_corrects_the_adapter_reading_and_judges_the_dip`

- The adapter reads 1 V above the car (13.0 against 12.0), so a dip to 10.9 at the adapter is 9.9 at the battery.

### `NewFeatureTests.test_adapter_rating`

- On a real car the first grouped request was lost, and the rating said "Slow" until grouping was settled.

### `EcuToolTests.test_identity_sweep_reads_everything_shared_and_stops_at_silence`

- All 32 standard items, all 128 maker items before them (each refused), then a limited run of silence after.

### `ExplorerCar.send`

- `return ["778 03 7F 22 11"]`: refuses, but that still shows it's there

### `ExplorerTests.test_replies_are_described`

- A real gasoline engine's E004 measurements held the bytes 22 31 49 31, which were shown as the word '"1I1'.

### `ExplorerTests.test_read_again_with_the_car_switched_off_keeps_the_map`

- A real car switched off during "read again" gave 44 empty "changes" and would have emptied the saved map.

## app/index.html

### Page script

- `window.fahis`: The page reaches the backend only through this one request, which the window passes on through a private pipe.
- `jobsVersion`: Outputs can be large, so the backend sends them only when a job changed since the version the page already has.
- `ASK_MS` and `HIDDEN_ASK_MS`: While the window is minimised or covered nobody sees the page, so it asks less often and saves the laptop's battery.
- `OLD_READING_SECONDS`: Slow values normally come round about every 20 seconds. At the cursor of a recording, one older than this is shown with its age.

### `ltr`, `isolated` and `shown`

- In an Arabic line, a minus sign lands after its number, and raw bytes read backwards: 10 20 3F 00 was shown as 3F 00 20 10. Invisible marks keep each of them in one piece. They're only added on the page, so saved files stay plain.

### `put`

- Text that hasn't changed isn't touched, so what the reader has selected stays selected.

### `saveLanguage`

- `catch`: the choice just won't be remembered

### `setLanguage`

- Messages from the last button press are in the old language, so they go rather than stay half translated.
- `logStale`: A paused log is one the reader is studying, so it stays as it is and starts again when they press Resume.

### `showPage`

- Just after a language switch the last reading is still in the old language, so it waits for the next one.

### `shortTime`

- Isolated, so an Arabic sentence around it can't reverse the date and the time.

### `redraw`

- Just after a language switch the last state is still in the old language, so the next one does the drawing.

### `renderSavedCars`

- Don't redraw under someone who is typing a name, or reading a menu.
- `last_seen`: It changes every 30 seconds while any car is connected. That alone used to rebuild the page, which lost a name being typed and the place in a long output.

### `drawGraphs`

- `reported`: Graphs chosen for another car may not exist on this one. They're remembered, but they don't count toward the four that fit.
- `graphViews`: Rebuilding the graphs several times a second made 9 of 24 presses on Remove do nothing.

### `changeGraphs`

- Graphs that this car reports but that didn't fit are forgotten on the first change, or removing one would bring another back.

### `fillChoices`

- Choosing and adding are separate because an arrow key changes a closed menu's choice at once, so one press used to add a graph.

### `tracePath`

- Many readings fall on one column of pixels in a long drive. Each column is drawn from its lowest to its highest, so a short spike still shows.

### `refreshActivity`

- `catch`: the next update tries again

### `fillIfChanged`

- Clickable things shouldn't be rebuilt under the pointer each second, so only redraw what changed.
- `focused`: Keep keyboard focus on the same control when the thing it's in has to be rebuilt.

### `renderSystemGrid`

- `signature`: The names come from the backend in the language it was asked for, so they're part of what decides a redraw.

### `renderEcus`

- `quiet`: How long since each computer answered changes every second, so only that line is updated.

### `copyText`

- The page may not be allowed the clipboard, so fall back to selecting the text and copying it.

### `renderExplorer`

- `explorerShown`: A map can hold thousands of items, so the page asks for it only when its version or the language changes, and only while this page is open.
- A value with no text is already shown as its bytes, so they aren't repeated underneath.

### `renderValues`

- With the same rows as last time, only the numbers change, so a selection or the mouse over a row isn't lost.

### `loadCopies`

- `catch`: keep the page usable without the list

### `confirmButton`

- Deleting can't be undone, so the first press only asks and the second one does it.
- `event.detail > 1`: The second half of a double-click isn't a second decision. It used to delete a saved car.

### `renderAlerts`

- `kinds`: A moving temperature is the same alert, so its number changes on the page without being announced again.

### `hearWarnings`

- `warningsHeard`: Null until the first state of a connection, so a warning that was already there makes no sound.

### `render`

- `shownSession`: A different car or copy, so the last one's history mustn't run on into its graphs.

### `fetchJobs`

- `catch`: the status line already shows a lost connection
- `downloadsSeen`: One finished download used to fetch the whole catalog again on every line that any later command printed.

### `renderJobs`

- `kept`: Each job keeps its box, so reading a long output isn't thrown back to the top while a command is still writing.
- `follow`: Follow the end of the output only if the reader was already there.
- `scrolled`: A new job goes on top. Moving the boxes loses their scroll position, so it's put back.

### `loadCatalog`

- `catch`: the status line already shows a lost connection

### `loadReports`

- `catch`: the status line already shows a lost connection

### `update`

- Asking often keeps the delay short, but redrawing is only worth it when something changed. The once-a-second redraw keeps details such as "last reply" true if readings stop.
- `console.error(error)`: a fault in drawing the page, which the next update may get past

### `start`

- `catch`: keep the English already on the page
- `UNTRANSLATED_MS`: An Arabic window waits this long for its text before showing the English page behind it.
- `scrollPaddingTop`: The header covers the top of the page, so anything scrolled to would end up under it.

## src-tauri/src/main.rs

### Whole file

- Desktop window for Fahis. Starts the Python backend, which owns the adapter, and passes the page's requests to it through a private pipe. There's no web server and no open network port.

### Constants

- `SOURCE_ROOT`: Where the source checkout is, for running without an installer. The installed app carries its own backend.

### `backend_command`

- `bundled`: Test builds always run the source code. Tauri copies the bundled backend next to them too, but that copy is only as new as the last installer build, so running it would test old code.
- `data`: The installed app saves in the user's own folder rather than beside its program files.

### `start_backend`

- A line that isn't a reply can't be matched to a request, so its timeout handles it.
- `backend.waiting.lock().unwrap().clear()`: waiting requests now fail with "backend stopped"

### `stop_backend`

- The backend disconnects from the adapter when its pipe closes.
- `BACKEND_EXIT_WAIT`: Give it time to tell the adapter to stop, let go of Bluetooth and save the drive and any recording. Killing it sooner could leave the adapter held, so the next start can't find it.

### `main`

- `tauri_plugin_single_instance`: The adapter serves one program at a time, so a second copy could never connect.
- `FAHIS_DEBUG_PORT`: Test builds can open a remote-debugging port, so the page can be checked the same way as before. Release builds never do, as the port would let other programs on the laptop drive the window.
- `tauri_plugin_single_instance::destroy`: The window is already gone, so a new copy started now must open its own instead of handing over to this one. It keeps trying until this copy has let go of the adapter.
- `on_navigation`: Only the app's own page loads in the window. Web links open in the normal browser.

## build.bat

### Whole file

- Builds the Windows installer. Needs the Setup steps from the README first, including Rust.
- The installer ends up in src-tauri\target\release\bundle\nsis.
- `build clean`: Use it after changing the icon files. A normal build can miss the change and keep the old icon in the program.
- `--add-data`: Only the profile files meant for release are listed, so a developer's downloads stay out of it.
