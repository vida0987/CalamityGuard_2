init -10 python:
    def validate_registry_id(registry, registry_id):
        return registry_id in registry

    def validate_scenario_dependencies(scenario_id):
        scenario = get_scenario(scenario_id)
        if scenario is None:
            return False, ["Unknown scenario ID"]

        errors = []
        if not scenario["entry_label"]:
            errors.append("Scenario has no entry label")
        return not errors, errors
