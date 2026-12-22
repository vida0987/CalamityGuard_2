init -10 python:
    def get_death_count():
        return death_count

    def is_dead():
        return bool(death_state.get("dead"))

    def get_death_reason():
        return death_state.get("reason")

    def check_death_conditions():
        if is_dead():
            return True
        if get_hp() <= 0:
            return trigger_death("hp_depleted")
        if is_time_expired():
            return trigger_death("time_expired")
        return False

    def trigger_death(reason):
        global death_count
        global death_state

        if is_dead() or current_scenario_id is None:
            return False
        if reason not in ("hp_depleted", "time_expired"):
            return False

        death_state = {
            "dead": True,
            "reason": reason,
        }
        death_count += 1
        mark_interaction_terminal()
        renpy.show_screen("game_over")
        return True

    def get_death_reason_text():
        reason = get_death_reason()
        scenario_texts = get_scenario_gameplay_config().get("death_reason_texts", {})
        if reason in scenario_texts:
            return scenario_texts[reason]
        if reason == "hp_depleted":
            return "Bạn nằm xuống. Chỉ một lát thôi, bạn tự nhủ. Ở đâu đó, chuông lại reo."
        if reason == "time_expired":
            return "Hoàng hôn tắt. Trong bóng tối, có ai đó ngồi xuống chiếc ghế đối diện."
        return ""
