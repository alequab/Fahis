# Code notes

Notes on why the code does what it does, and what was seen on real cars and a real adapter, grouped by file, then by function or constant.

## bridge.py

### `answer`

- `except Exception as error`: The page waits for every answer, so a failure must still send one.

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
- `HARD_ACCELERATION, HARD_BRAKING = 10, -12`: km/h gained or lost each second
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

### `used_car_check`

- `since`: Cars differ in which of the two they report, so each is named only if it's there.
- Clearing erases every code, so any there now was set again since. The clear didn't hide them for long.

### `drive_summary`

- `believable = use is None or low <= use <= high or stats.distance_km < 3`: short trips are mostly idling

## car_copy.py

### Constants

- `REPLIES_KEPT`: Replies kept for each request. Live values change, so several are kept to play back in turn.
- `CHANGING_SERVICES`: Requests that change the car's memory. They are never kept, and a copy never pretends to carry them out.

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

### `map_module`

- `items.append(item_row(request, [], result))`: only items that exist are worth listing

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
- `SCAN_IDS`: Request IDs to try. Replies come from the ID plus 8, so only low digits 0-7 can be requests.
- `LIKELY_MODULES`: What the Picanto profile's signals suggest each module does. Other cars may differ.

### `read_identity_items`

- `break`: a computer that didn't answer any standard item won't answer the rest
- Every computer asked has already answered normal requests, so all 32 standard items are worth asking.

### `download_profile`

- `files = ["default.json"]`: the listing can be rate limited; the raw file usually isn't
- Written whole or not at all, as a half-written profile would fail every time and never be fetched again.

### `decode_uds_codes`

- `continue`: It reports tests that haven't finished, not a fault that happened.

### `scan_modules`

- A long list needs the adapter to tell the module to carry on, which isn't automatic for every address.

### `readable_detail`

- `return None`: A real transmission computer filled its part number with FF.
- Some computers mix text with binary, as a real transmission did in its part number and description. The readable stretches are what a person can use, so they're shown and the binary is left out.

### `read_ecu_details`

- A real transmission computer answered two of these, skipped one, and could still have answered more.
- A long reply needs the adapter to tell the module to carry on, which isn't automatic for every address.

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

### `live_bytes`

- `0x01: [0x81, 0x07, 0xE5, 0x04]`: light on, one code, evaporative test not finished

### `DemoTransport.reply`

- `command = command[:4]`: the last digit only says how many replies to expect

## dtc_codes.py

### Constants

- `VIN_MAKERS`: The first characters of a VIN name the maker. Only makes with a code list are here, longest prefix first.

## garage.py

### Constants

- `TEST_HISTORY_GAP_SECONDS = 3600`: readings closer together than this are the same visit
- `REFUELLED_BY_PERCENT = 10`: percent of the tank
- `YEAR_LETTERS`: VIN position 10 gives the model year. It repeats every 30 years, so this reads it as the most recent cycle.

### `load_car`

- `path.replace(path.with_suffix(".damaged"))`: keep it for inspection and start fresh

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

- `SUPPORTED_PROTOCOLS`: CAN with 11-bit headers. Replies are parsed as "7E8 06 41 ..." so others are refused.
- `FUEL_STATUS`: 0 means closed/open loop doesn't apply right now: an engine that's off, or a diesel at any speed.
- `LIVE_PIDS`: pid: (name, unit, formula taking the data bytes)
- `LIVE_PIDS[0x5C]`: A tested diesel always sends 00 here with a warm engine, which means no sensor rather than -40.
- `LIVE_PIDS[0x2D]`: On a tested car FF came almost only with no EGR commanded, so it means no figure rather than +99%.
- `for _base in (0x24, 0x34)`: Cars use one range or the other for wideband oxygen sensors.
- `FAST_PIDS`: Read on every update; everything else takes turns so the fast values stay responsive.
- `GROUP_SLOW_PER_STEP`: When the car accepts several values in one request, far more of the slow ones fit in each update.
- `GROUP_SIZES`: Some adapters only manage a shorter list, so try these sizes before giving up on grouping.
- `SINGLE_FRAME_GROUP_BYTES`: Room in one CAN frame for grouped values, each taking its PID byte plus its data. A reply that fits comes back about one Bluetooth interval sooner, measured at 240 ms against 300 ms on a real car.
- `SOURCE_MISSES_ALLOWED`: Replies a value's usual module can miss before another module's answer is used instead.
- `READS_BEFORE_COUNTING` and `SINGLE_FRAME_DATA_BYTES`: Reads of a value before trusting how many modules answer it, and the largest reply in one CAN frame.
- `FAST_STALE_SECONDS` and `SLOW_STALE_SECONDS`: A value older than this is marked as old. Slow values normally come round about every 20 seconds.
- `INDEX_PIDS`: PIDs that list other PIDs rather than holding a measurement.
- `THIS_DRIVE_PID`: Self-tests for this drive. The community definition reads these flags the opposite way round.
- `REFRESH_SECONDS`: How often a long session rereads the check engine light and fault codes.
- `CHARGING_ALERT_SECONDS`: Alternators on many modern cars dip for short periods, so only a lasting problem gets an alert.
- `CHARGING_RESTING_ALERT_SECONDS` and `CHARGING_DISCHARGING_VOLTS`: Some cars stop charging for minutes at a time to save fuel, resting near battery voltage, so wait longer there. Below the discharging level the battery is really being drained, so the shorter wait applies.
- `IDENTITY_COMMANDS`: Replies that identify the car stay out of the live log, since people share screenshots of it.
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

### `BleTransport.send`

- `text = self.buffer.decode("ascii", "replace").replace(">", "").replace("\x00", "")`: some adapters send stray NULs

### `MeasuredTransport.send`

- `raise OBDError(ADAPTER_RESTARTED)`: It lost its settings, so they must be sent again.
- `raise OBDError(ADAPTER_SILENT)`: Waiting out every remaining request could take minutes.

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

- `self.protocol`: Some adapters don't say, but only a car on 11-bit CAN could have given the reply just read.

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

### `earlier_visits`

- `fuel.append(float(match.group()))`: visits saved before fuel was kept per visit

### `LiveReader.__init__`

- `self.updates = 0`: lets the page skip redrawing until there's something new

### `LiveReader.store`

- `return`: A missed reply keeps the last value, and age_note marks it if it gets old.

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

### `DashboardApp.close_car_copy`

- `self.stay_disconnected`: The driver was told the adapter is safe to unplug, so closing a copy mustn't start looking for it again.

### `DashboardApp.watch_moment`

- `self.known_trouble = trouble`: what was already wrong when the connection began isn't news

### `DashboardApp.refresh_parts`

- `return`: A command such as clear read everything again meanwhile, so this older reading mustn't be saved over it.

### `DashboardApp.run_job`

- `except OSError as error`: no internet is no reason to drop the car
- `await elm.setup()`: the battery check resets the adapter
- `job.status`: Once the command itself has finished, trouble reading the car again doesn't undo it.
- `raise` after `except (OBDError, ValueError)`: the adapter or car needs connecting again
- `raise` after `except Exception`: the connection is probably gone, so reconnect

### `DashboardApp.api`

- `/api/jobs`: The page asks often while a command runs. Outputs can be large, so they're only sent when something changed.
- `/api/reports`: Demo pages get shared and screenshotted, and real reports can contain a VIN.

### `DashboardApp.state`

- `state["session"] = self.connections`: changes with every new connection, so the page can drop the last car's graphs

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

### `saveLanguage`

- `catch`: the choice just won't be remembered

### `setLanguage`

- Messages from the last button press are in the old language, so they go rather than stay half translated.

### `showPage`

- Just after a language switch the last reading is still in the old language, so it waits for the next one.

### `shortTime`

- Isolated, so an Arabic sentence around it can't reverse the date and the time.

### `redraw`

- Just after a language switch the last state is still in the old language, so the next one does the drawing.

### `renderSavedCars`

- Don't redraw under someone who is typing a name, or reading a menu.

### `refreshActivity`

- `catch`: the next update tries again

### `fillIfChanged`

- Clickable things shouldn't be rebuilt under the pointer each second, so only redraw what changed.
- `focused`: Keep keyboard focus on the same control when the thing it's in has to be rebuilt.

### `renderSystemGrid`

- `signature`: The names come from the backend in the language it was asked for, so they're part of what decides a redraw.

### `renderEcus`

- `quiet`: How long since each computer answered changes every second, so it's left out of what decides a full redraw.

### `copyText`

- The page may not be allowed the clipboard, so fall back to selecting the text and copying it.

### `renderExplorer`

- `shown`: A map can hold thousands of items, and each new map has a new time, so the time stands for the whole map.
- A value with no text is already shown as its bytes, so they aren't repeated underneath.

### `renderValues`

- With the same rows as last time, only the numbers change, so a selection or the mouse over a row isn't lost.

### `loadCopies`

- `catch`: keep the page usable without the list

### `confirmButton`

- Deleting can't be undone, so the first press only asks and the second one does it.

### `render`

- `alerts`: Only changed when the alerts change, so a screen reader announces each one once rather than every second.
- `shownSession`: A different car or copy, so the last one's history mustn't run on into its graphs.

### `fetchJobs`

- `catch`: the status line already shows a lost connection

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
