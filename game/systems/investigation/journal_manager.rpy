init -10 python:
    def get_collected_clues():
        if current_scenario_id is None:
            return []
        state = ensure_scenario_state(current_scenario_id)
        clue_ids = list(state["collected_clues"])
        if current_scenario_id == "opening":
            for clue_id in CLUE_REGISTRY:
                if has_permanent_progress("lore", clue_id) and clue_id not in clue_ids:
                    clue_ids.append(clue_id)
        return clue_ids

    def get_journal_entries():
        entries = []
        for clue_id in get_collected_clues():
            clue = get_clue(clue_id)
            if clue is not None:
                entries.append(clue)
        return entries
