init -10 python:
    STAT_TEST_REGISTRY = {}
    VALID_TEST_STAT_TYPES = ("knowledge", "strength", "willpower")

init -10 python:
    def describe_stat_test_result(result):
        if not result or not result.get("valid"):
            return "Không thể hoàn thành bài kiểm tra."

        margin = result["margin"]
        success = result["success"]
        override = result["automatic_override"]
        if override == "success":
            outcome_text = "thành công tự động"
        elif override == "failure":
            outcome_text = "thất bại tự động"
        elif success and margin == 0:
            outcome_text = "thành công vừa đủ"
        elif success:
            outcome_text = "thành công, vượt %d điểm" % margin
        else:
            outcome_text = "thất bại, thiếu %d điểm" % abs(margin)

        stat_names = {
            "knowledge": "Knowledge",
            "strength": "Strength",
            "willpower": "Willpower",
        }
        stat_name = stat_names.get(result["stat_type"], result["stat_type"])
        modifier = result["total_modifier"]
        bonus_text = "".join(
            " %+d (%s)" % (bonus["value"], bonus["label"])
            for bonus in result["clue_bonuses"]
        )
        score_text = "%s %d%s %+d (lá bài) = %d / độ khó %d" % (
            stat_name,
            result["stat_value"],
            bonus_text,
            modifier,
            result["final_score"],
            result["difficulty"],
        )
        drawn_cards = ", ".join(
            describe_test_card(card_id) for card_id in result["drawn_cards"]
        )
        if override is not None:
            score_text += " (chênh lệch điểm: %+d; lá bài ghi đè kết quả)" % margin
        return "Kết quả bài test: %s. %s. Lá đã rút: %s." % (
            outcome_text,
            score_text,
            drawn_cards or "không có",
        )

    def register_stat_test(test_id, data):
        if not isinstance(test_id, str) or not test_id or test_id in STAT_TEST_REGISTRY:
            return False
        if not isinstance(data, dict):
            return False

        stat_type = data.get("type")
        difficulty = data.get("difficulty")
        if stat_type not in VALID_TEST_STAT_TYPES:
            return False
        if not isinstance(difficulty, int) or isinstance(difficulty, bool) or difficulty < 0:
            return False
        if not isinstance(data.get("success_result"), str) or not data["success_result"]:
            return False
        if not isinstance(data.get("failure_result"), str) or not data["failure_result"]:
            return False

        test = dict(data)
        test["id"] = test_id
        STAT_TEST_REGISTRY[test_id] = test
        return True

    def get_stat_test(test_id):
        return STAT_TEST_REGISTRY.get(test_id)

    def get_active_test_bonuses(test):
        # Each bonus is {"value": int, "label": str, "conditions": {...}}.
        return [
            bonus for bonus in test.get("bonuses", [])
            if event_conditions_met(bonus.get("conditions", {}))
        ]

    def run_stat_test(test_id, stat_value=None, extra_bonuses=()):
        # stat_value replaces the player's current stat; extra_bonuses use the same form as test bonuses.
        test = get_stat_test(test_id)
        if test is None:
            return {
                "test_id": test_id,
                "valid": False,
                "status": "invalid_test",
                "success": False,
                "outcome": None,
                "drawn_cards": [],
                "applied_effects": [],
                "total_modifier": 0,
                "final_score": None,
                "margin": None,
                "automatic_override": None,
                "hp_changes": 0,
                "draw_limit_reached": False,
                "error": "invalid_test",
            }

        stat_type = test.get("type")
        if stat_type not in VALID_TEST_STAT_TYPES:
            return {
                "test_id": test_id,
                "valid": False,
                "status": "invalid_stat_type",
                "success": False,
                "outcome": None,
                "drawn_cards": [],
                "applied_effects": [],
                "total_modifier": 0,
                "final_score": None,
                "margin": None,
                "automatic_override": None,
                "hp_changes": 0,
                "draw_limit_reached": False,
                "error": "invalid_stat_type",
            }

        if stat_value is None:
            player_effective_stats = get_effective_character_stats("player")
            stat_value = player_effective_stats.get(stat_type) if player_effective_stats else None
        if stat_value is None:
            return {
                "test_id": test_id,
                "valid": False,
                "status": "invalid_stat_type",
                "success": False,
                "outcome": None,
                "drawn_cards": [],
                "applied_effects": [],
                "total_modifier": 0,
                "final_score": None,
                "margin": None,
                "automatic_override": None,
                "hp_changes": 0,
                "draw_limit_reached": False,
                "error": "invalid_character_stat",
            }

        initialize_test_card_pool()
        initial_card_id = draw_random_test_card()
        if initial_card_id is None:
            return {
                "test_id": test_id,
                "valid": False,
                "status": "empty_card_pool",
                "success": False,
                "outcome": None,
                "drawn_cards": [],
                "applied_effects": [],
                "total_modifier": 0,
                "final_score": None,
                "margin": None,
                "automatic_override": None,
                "hp_changes": 0,
                "draw_limit_reached": False,
                "error": "empty_card_pool",
            }

        drawn_cards = []
        applied_effects = []
        pending_extra_draws = 0
        extra_draw_count = 0
        draw_limit_reached = False
        total_modifier = 0
        hp_changes = 0
        auto_success = False
        auto_failure = False
        pending_card_ids = [initial_card_id]

        while pending_card_ids:
            card_id = pending_card_ids.pop(0)
            drawn_cards.append(card_id)
            card = get_test_card(card_id)
            if card is None:
                applied_effects.append({
                    "card_id": card_id,
                    "type": "unknown_card",
                    "applied": False,
                })
                continue

            for effect in card["effects"]:
                if not isinstance(effect, dict):
                    applied_effects.append({
                        "card_id": card_id,
                        "type": "unknown",
                        "applied": False,
                    })
                    continue

                effect_type = effect.get("type")
                if effect_type == "test_modifier":
                    value = effect.get("value", 0)
                    if not isinstance(value, int) or isinstance(value, bool):
                        applied_effects.append({
                            "card_id": card_id,
                            "type": effect_type,
                            "applied": False,
                        })
                        continue
                    total_modifier += value
                    applied_effects.append({
                        "card_id": card_id,
                        "type": effect_type,
                        "value": value,
                        "applied": True,
                    })

                elif effect_type == "hp_change":
                    value = effect.get("value", 0)
                    if not isinstance(value, int) or isinstance(value, bool):
                        applied_effects.append({
                            "card_id": card_id,
                            "type": effect_type,
                            "applied": False,
                        })
                        continue
                    actual_change = change_hp(value)
                    if actual_change is False:
                        actual_change = 0
                    hp_changes += actual_change
                    applied_effects.append({
                        "card_id": card_id,
                        "type": effect_type,
                        "value": actual_change,
                        "applied": True,
                    })

                elif effect_type == "auto_success":
                    auto_success = True
                    applied_effects.append({
                        "card_id": card_id,
                        "type": effect_type,
                        "applied": True,
                    })

                elif effect_type == "auto_failure":
                    auto_failure = True
                    applied_effects.append({
                        "card_id": card_id,
                        "type": effect_type,
                        "applied": True,
                    })

                elif effect_type == "draw_again":
                    value = effect.get("value", 1)
                    if not isinstance(value, int) or isinstance(value, bool) or value < 1:
                        value = 1
                    pending_extra_draws += value
                    applied_effects.append({
                        "card_id": card_id,
                        "type": effect_type,
                        "value": value,
                        "applied": True,
                    })

                else:
                    applied_effects.append({
                        "card_id": card_id,
                        "type": effect_type,
                        "applied": False,
                    })

            while pending_extra_draws > 0:
                if extra_draw_count >= TEST_CARD_MAX_EXTRA_DRAWS:
                    draw_limit_reached = True
                    pending_extra_draws = 0
                    break
                pending_extra_draws -= 1
                extra_draw_count += 1
                additional_card_id = draw_random_test_card()
                if additional_card_id is None:
                    draw_limit_reached = True
                    break
                pending_card_ids.append(additional_card_id)

        clue_bonuses = get_active_test_bonuses(test) + list(extra_bonuses)
        clue_bonus_total = sum(bonus["value"] for bonus in clue_bonuses)
        final_score = stat_value + clue_bonus_total + total_modifier
        margin = final_score - test["difficulty"]
        if auto_failure:
            success = False
            status = "failure"
            outcome = test["failure_result"]
            automatic_override = "failure"
        elif auto_success:
            success = True
            status = "success"
            outcome = test["success_result"]
            automatic_override = "success"
        else:
            success = final_score >= test["difficulty"]
            status = "success" if success else "failure"
            outcome = test["success_result"] if success else test["failure_result"]
            automatic_override = None

        return {
            "test_id": test_id,
            "valid": True,
            "status": status,
            "stat_type": stat_type,
            "stat_value": stat_value,
            "clue_bonuses": clue_bonuses,
            "difficulty": test["difficulty"],
            "drawn_cards": drawn_cards,
            "applied_effects": applied_effects,
            "total_modifier": total_modifier,
            "final_score": final_score,
            "margin": margin,
            "automatic_override": automatic_override,
            "hp_changes": hp_changes,
            "draw_limit_reached": draw_limit_reached,
            "result": "success" if success else "failure",
            "success": success,
            "outcome": outcome,
            "game_over": get_hp() <= 0,
            "error": None,
        }
