# AI handover — CalamityGuard 2 / The Last Bell

**Prepared:** 2026-12-23  
**Purpose:** Give a new coding assistant enough project, story, architecture, and worktree context to continue safely.

## 1. Project identity and workspace

- **Project/repository directory:** `C:\Users\nguye\Documents\CalamityGuard_2`
- **Ren'Py source directory:** `C:\Users\nguye\Documents\CalamityGuard_2\game`
- **Current Git branch:** `main`
- **HEAD observed during handover:** `bfeb4b0 first commit`
- The active assistant workspace may be a different folder/repository (`Calamity Guard`). Do not assume its current directory is this project. Make sure commands and edits target `CalamityGuard_2`.
- Ren'Py **8.5.3** was reported in prior work. Verify the SDK path/version on the machine before using it; a previously reported SDK path was `C:\Users\nguye\Downloads\renpy-8.5.3-sdk`.
- Display resolution constants: **1280x720**.
- The Ren'Py project configuration identifies the game as **CalamityGuard 2**, version **1.0**.

There is no README at the repository root or under `game/`. `project.json` is Ren'Py project metadata, not a Python package/dependency manifest.

## 2. Important user preferences and constraints

- The user previously said not to run tests and that they would test the game themselves. **Ask before running tests, lint, or a full manual playthrough.** Source inspection and non-test formatting checks have been used instead.
- Make narrow changes that preserve the existing modular architecture. Do not rebuild unrelated systems.
- There is no Spirit stat, and the female ghost does not move or fight. On 2026-12-23 the user asked for random monsters, combat and mental damage; these use HP and are separate from the ghost.
- The user wants the successful escape to be a deliberate **“Chạy ra khỏi trường”** action at the gate after completing the ritual, not an automatic ending merely from entering the gate.
- `game/assets/images/backgrounds/` holds the final backgrounds of The Last Bell, made by the user with ChatGPT (flat vector style). `monsters/` (transparent sprites), `events/` and `characters/` come from the same chat.

## 3. Game concept and current intended gameplay

**The Last Bell** is a psychological-horror school exploration Visual Novel with a round limit, random-card stat checks, scenario state, inventory, and death/respawn.

### Current opening scenario

1. Main wakes in the initial classroom with **5/5 HP**, stats Knowledge 5, Strength 4, Willpower 5, and **20 rounds**.
2. Initial inventory: one handkerchief and one ritual coin. No ritual fragment, pen, Spirit item, or crucifix should be present.
3. Main can recall that the coin was placed on a ritual paper, which disappeared and was torn into three fragments.
4. Find the three fragments:
   - **Classroom B:** Willpower test; recall the draft and find the fragment behind the board.
   - **Library:** Knowledge test; find the fragment between misaligned books.
   - **Classroom A:** Strength test; pry open the stuck cabinet and get the fragment.
5. Return to the initial classroom and use **“Ghép và hoàn thành nghi thức”** when holding the coin and all three fragments. This marks `opening_ritual_completed` in the scenario's temporary state. The player also chooses where to put the coin; only the end of the ink line is right, and a wrong guess costs 2 rounds in total. It does not finish the game.
6. Travel to the gate:
   - **Before** completing the ritual: an invisible barrier blocks the gate. It does not kill Main and costs no round.
   - **After** completing the ritual: entering the gate does not end the game automatically. The gate's conditional action **“Chạy ra khỏi trường”** appears. Choosing it plays the ending and ends the scenario.
7. HP reaching zero or timer reaching zero also causes death. Respawn restores the scenario baseline, HP/stats/inventory/location/timer, and preserves Death Count. Permanent memories/lore/documents are managed separately and currently survive a respawn.

### Stat checks and card result narration

- Stat check definitions are in `game/scenarios/opening/tests.rpy`.
- `run_stat_test()` draws one random card from the configured weighted card pool, may process extra draws, applies card effects, and compares `stat + modifiers` to the test difficulty unless a card forces success/failure.
- After `run_stat_test()`, call the label `show_card_draw(result)` before anything that gives the result away (HP changes, story text). It plays the draw animation (`game/screens/gameplay/card_draw.rpy`), then shows outcome and score. Fights split this into `draw_monster_turn` and `resolve_monster_turn`.
- Cards live in `game/systems/event/test_cards.json`, a list: `id`, `quantity` (copies in the starting deck; 0 = defined but not in it), `color`, optional `icon` (`game/assets/images/ui/cards/<icon>.svg`), `description` (guide text) and `effects`. Cards have no name; the number on the face comes from `test_modifier`. The file is checked at startup.
- **Potential design question:** the current draw helper selects a card from pool weights but does not decrement the pool quantity. If the design expects a finite deck with cards removed after drawing, confirm with the user before changing this behavior.

## 4. Architecture and file map

### Ren'Py entry and screens

- `game/script.rpy`: jumps to `scenario_selection`.
- `game/screens.rpy`: say, choice, and main-menu screens; Start leads to scenario selection.
- `game/screens/core/scenario_selection.rpy`: lists enabled scenarios and calls `start_scenario`.
- `game/systems/scenario/scenario_loader.rpy`: scenario start/end labels, return-to-selection and respawn labels.
- `game/screens/gameplay/hud.rpy`: HUD with character profile, MAP, ACTIONS, INVENTORY.
- `game/screens/gameplay/action_menu.rpy`: lists current location actions and displays test stat/difficulty requirements.
- `game/screens/core/game_over.rpy`: death reason, Death Count, Respawn and Main Menu buttons.
- `game/screens/core/scenario_ending.rpy`: reusable ending panel with a return-to-scenario-selection button.
- `game/screens/location/location_base.rpy`: location navigation. Navigation calls `enter_location_flow`.
- `game/screens/location/location_intro.rpy`: paginated location intro; any click outside a button goes to the next page or closes it. "Nhìn quanh" in `action_menu.rpy` reopens it for free in every location (it is a menu button, not a registered action).

### Core systems

- `game/systems/core/game_state.rpy`: Ren'Py `default` state (scenario/location, stats, timer, death state, scenario states, permanent progress, test-card pool).
- `game/systems/scenario/scenario_registry.rpy`: scenario registry and lookups.
- `game/systems/scenario/scenario_manager.rpy`: start/end scenario, capture setup, status.
- `game/systems/scenario/scenario_state.rpy`: per-scenario state, action completion, temporary state, permanent memories/lore/documents.
- `game/systems/core/time_manager.rpy`: configurable timer and idempotent round-token handling.
- `game/systems/core/death_manager.rpy`: death checks/reasons, one-time Death Count increment.
- `game/systems/core/respawn_manager.rpy`: explicit baseline capture and reset; does not reset the entire Ren'Py store.
- `game/systems/core/navigation_manager.rpy`: navigation-related shared logic.
- `game/systems/character/character_manager.rpy`: character registry, per-scenario profile copies, effective stats and passive item bonuses.
- `game/systems/character/character_stats_manager.rpy`: primary stats and HP operations.
- `game/systems/inventory/{item_manager,inventory_manager}.rpy`: item registry and inventory stored in the player's scenario profile.
- `game/systems/exploration/{location_manager,action_manager,exploration_manager,interaction_manager}.rpy`: locations, actions, transitions, interaction flow.
- `game/systems/event/{condition_manager,event_manager,test_manager,test_card_manager}.rpy`: conditions/events and random-card stat tests.
- `game/systems/investigation/{clue_manager,journal_manager}.rpy`: clues and journal.
- `game/systems/utility/{helper,validation}.rpy`: shared helpers/validation.

### Opening scenario content

- `game/scenarios/opening/scenario_config.rpy`: The Last Bell configuration (20 rounds, start location, HP/stats/inventory).
- `game/scenarios/opening/characters.rpy`: player character profile.
- `game/scenarios/opening/items.json`: every item of The Last Bell. Required: `name`, `description`, `image` (a file in `game/assets/images/items/`), `item_type` (`key_item`, `consumable`, `equipment`, `passive`). Optional: `stackable`, `max_stack`, `effects` (`heal`, or `stat_bonus` with `stat`), `weapon` (`damage`, `hit_bonus`), `throwable` (`damage`, `text`), `enabled`. `load_items` checks the file at startup and stops with the item and field at fault. The key is the item id used by actions and saves: do not rename it.
- `game/scenarios/opening/scenario_data.rpy`: loads `items.json`; clues and other scenario data.
- `game/scenarios/opening/locations.rpy`: seven locations and navigation/actions.
- `game/scenarios/opening/actions.rpy`: registered action metadata, conditions, and handler labels.
- `game/scenarios/opening/tests.rpy`: opening stat-test definitions.
- `game/scenarios/opening/script/opening.rpy`: opening, location flow, gameplay handlers, gate death, escape action, ending.
- `docs/THE_LAST_BELL_STORY_BIBLE.md`: story, locations, actions, and visual-reference prompts.

## 5. Critical flow details

### Scenario configuration

`scenario_config.rpy` registers the opening scenario as version 3 and supplies the actual gameplay config. The opening configuration currently includes:

- `max_rounds: 20`
- `initial_location: opening_location`
- `initial_hp` / `initial_max_hp: 5`
- stats: Knowledge 5, Strength 4, Willpower 5
- inventory: handkerchief x1, ritual coin x1
- the library and Classroom B tests get +2 from clues (`bonuses` in `game/scenarios/opening/tests.rpy`)

### Location entry and escape

- `enter_location_flow(location_id)` enters a location and presents its intro.
- If the entered location is `opening_gate` and the ritual has not been completed, it calls `opening_gate_barrier`.
- If the ritual is complete, the player remains at the gate. The gate location contains `opening_escape_school`; its `temporary_state` condition only makes it available when `opening_ritual_completed == True`.
- The action handler `opening_action_escape_school` validates the flag, calls `opening_ending`, then the ending calls the reusable ending screen. Confirming it jumps to `end_selected_scenario`, which marks the scenario complete and returns to scenario selection.
- Do not move the ending call back into `enter_location_flow`; that would bypass the requested explicit gate action.

### Death/respawn

- `trigger_death()` is guarded against repeat processing while already dead and accepts `hp_depleted` and `time_expired`.
- `reset_gameplay_state()` resets scenario state, profiles, stats, inventory, interaction/UI state, test-card pool, and timer using the scenario baseline.
- Death Count is intentionally not reset by respawn.
- Opening migration in `opening.rpy` removes legacy inventory entries from old saves (old fragment IDs, Spirit tonic, crucifix, pen) and updates the captured initial inventory to remove them.

### Round/time handling

- `advance_round(round_token)` is the central round-advance path; duplicate token calls do not deduct another round.
- Rendering/dialogue does not itself advance time.
- Every registered location action consumes a round, including reading and completing the ritual. The map (`location_base.rpy`) draws a round button per location at its `map_pos` with its `map_icon` (`assets/images/ui/map/*.svg`) and a line per `navigation` link, over `school_map.png` (made with ChatGPT; rooms are drawn where the buttons sit). A new location needs both fields. Moving through MAP also costs one round (`travel_to_location` in `opening.rpy`); spawning in the first room does not. The escape action jumps to the ending before its round is counted.

### Prologue and test guide

- The scenario's `entry_label` is `opening_prologue`; `respawn_label` is `opening_placeholder`, so dying does not replay the prologue. `persistent.opening_prologue_seen` unlocks the skip option.
- `game/screens/gameplay/test_tutorial.rpy` is the test guide, also opened by HELP in the HUD. Its card odds are read from the live pool.
- Narration is second person ("bạn") in a psychological-horror tone; the rules are in section 1 of the Story Bible.

### Random events and combat

- `game/systems/event/hazard_manager.rpy` holds the generic logic, `game/screens/gameplay/event_window.rpy` the window, and `game/scenarios/opening/hazards.rpy` the monsters, events and harmful books.
- `random_hazards` in `scenario_config.rpy` sets the interval (5 rounds), one event list per location (`pools`), the `default_pool` for all other locations, and when events stop.
- To add an event: register it in `hazards.rpy` (types `test`, `direct`, `monster`), then add its id to a list in `pools`. Its picture is `game/assets/images/events/<id>.png`; a placeholder shows while the file is missing. Monsters use `sprite` instead, shown over the current room and framed by `sprite_view` (width, height, top offset).
- `run_location_action` and `travel_to_location` trigger a due event after the round is counted. Timer, used events, monster health, defeated and pushed monsters all live in the scenario's temporary state, so respawn resets them.
- Weapons are items with `weapon: {"damage", "hit_bonus"}`. Fights use the player's Strength without item bonuses plus the chosen weapon's `hit_bonus`; the rules are in section 7.2 of the Story Bible.
- A living monster blocks its location (`get_waiting_monster`): one set as the location's `entry_hazard`, pushed there, or left there when the player ran. `travel_to_location` runs `run_waiting_monsters` before the location intro, and this replaces a random event due on arrival. Running sets `flee_destination`; `finish_fleeing` then does the move.
- A monster's optional `sprite` (file in `game/assets/images/monsters/`) is drawn over the current background in the event window.
- Items with `throwable: {"damage", "text"}` always hit and are used up.
- Items with a `heal` effect can be used from the inventory, but not while the event window is open.

## 6. Worktree and change status (important)

The project is **not clean**. The observed status showed many modified and untracked files, including changes to scenario content, managers, UI, and framework systems. The current HEAD is still `bfeb4b0 first commit`; the accumulated work has not been committed.

Important safety instructions for the next assistant:

- Do **not** use `git reset`, checkout/revert, or broad cleanup to “get back to a clean tree”.
- Do not assume every current change was authored by the latest task. Inspect diffs before touching related files and preserve unrelated edits.
- `game/scenarios/opening/events.rpy` and `game/scenarios/opening/interactions.rpy` are deleted in the current worktree. Do not restore them without checking why they were removed.
- Current added files include the modular action/test/death/time/respawn/card systems and the ending screen. Keep their work intact.

Recent behavior added/changed during the current work sequence:

- Opening scenario now uses three semantic fragment item IDs:
  `ritual_fragment_classroom_b`, `ritual_fragment_library`, `ritual_fragment_classroom_a`.
- Ghost movement/combat and Spirit mechanics were removed from the scenario flow; the ghost is only known through documents; the gate has a barrier instead.
- A new conditional escape action is registered and attached to the gate.
- An ending screen now returns to scenario selection after the ending.
- The card screen reports drawn card(s), score, difficulty, and margin.

## 7. Known issues, risks, and follow-up checks

1. **Duplicate opening scenario registration:** `game/systems/scenario/scenario_registry.rpy` contains an older placeholder `opening` config (version 1, “Opening Scenario”), while `game/scenarios/opening/scenario_config.rpy` registers The Last Bell (version 3). The latter currently replaces the former because of init priorities. This duplication is easy to break; consolidate or document a single source of truth in a separate, scoped change.
2. **Tests are not verified:** `game/tests.rpy` contains an opening flow test and UI navigation tests; `game/scenarios/opening/tests.rpy` contains stat-test data. None of these were run during the latest work because the user asked to test manually themselves. Do not report them as passing.
3. **Ending needs a user playthrough:** Verify the exact path: gather three fragments + coin → complete ritual in initial classroom → visit gate → see “Chạy ra khỏi trường” → choose it → ending → scenario selection. Also verify visiting the gate before the ritual shows the barrier.
4. **Save migration needs real save validation:** migration removes old inventory items and trims the initial inventory snapshot. Verify this against an older save if one is available; do not delete user saves.
5. **Finite deck semantics are unsettled:** `draw_random_test_card()` uses weighted pool entries but does not consume them. Ask whether the pool is meant to be finite or replacement-based before altering it.
6. **Visual assets:** `register_background` scales any size to cover the screen and shows black if a file is missing; `enter_location_flow` shows the picture named in the location's `background`. Character sprites (`characters/thanh.png`, `characters/woman.png`) are declared at the top of `opening.rpy`. Event pictures and a frightened Thanh are still missing.
7. **Stale story text may remain:** the Story Bible has been updated for three fragments and the new gate flow, but scan for old four-fragment/Spirit/combat descriptions if narrative documentation is edited further.
8. **Old runtime files exist:** repository root contains `errors.txt`, `log.txt`, and `traceback.txt`. They were not examined for this handover; inspect only if relevant to a reported runtime error.

## 8. Testing and validation instructions

- User preference: ask before running tests or launching a manual playthrough.
- Last source-only validation after the recent gate-action work: `git diff --check` completed successfully (with only Git's existing LF/CRLF warning for `game/screens.rpy`).
- No Ren'Py lint, compile, automated tests, or full game playthrough has been run for the current uncommitted state.
- If the user later approves verification, use the installed Ren'Py 8.5.3 launcher/test runner available on their machine; first confirm the SDK location, then test in a disposable/backup-safe save setup.

## 9. Story Bible and image-generation status

`docs/THE_LAST_BELL_STORY_BIBLE.md` documents:

- psychological-horror / mystery art direction and story timeline;
- Main, the female friend, the ghost, the nurse, and the ending contact;
- seven locations and their intended actions;
- three-fragment ritual flow and death/respawn rules;
- image prompts for each environment and a separate ghost sprite/composite reference.

Do not claim that other images exist until their files are added.

## 10. Suggested safe first steps for the next AI

1. Read this handover, `THE_LAST_BELL_STORY_BIBLE.md`, and the current diffs for any files being changed.
2. Confirm the user’s exact requested outcome before expanding scope.
3. Confirm the active repository path is `C:\Users\nguye\Documents\CalamityGuard_2`; the default workspace may point elsewhere.
4. Preserve all uncommitted changes and avoid broad resets.
5. For gameplay changes, inspect `actions.rpy`, `locations.rpy`, `condition_manager.rpy`, `action_manager.rpy`, and `opening.rpy` together.
6. Ask before running tests/manual playthrough; otherwise limit validation to source inspection and `git diff --check`.
