def root_cause(data):

    # Machine Overload
    if data["load"] > 90:
        return "Machine Overload"

    # Too Many Alarms
    if data["alarm_count"] > 3:
        return "Repeated Alarm Issue"

    # Increasing Cycle Time
    if data["cycle_time"] > 70:
        return "Performance Degradation"

    # High Runtime
    if data["hours"] > 8000:
        return "Scheduled Maintenance Required"

    return "Normal Operation"

def maintenance_steps(cause):

    steps = {

        "Machine Overload": [
            "Reduce machine load",
            "Inspect cutting tool",
            "Check feed rate",
            "Verify spindle motor"
        ],

        "Repeated Alarm Issue": [
            "Check alarm logs",
            "Inspect tool condition",
            "Reset controller",
            "Test dry run"
        ],

        "Performance Degradation": [
            "Inspect lubrication",
            "Check axis alignment",
            "Clean machine",
            "Recalibrate system"
        ],

        "Scheduled Maintenance Required": [
            "Lubricate moving parts",
            "Replace worn components",
            "Check electrical connections",
            "Perform full inspection"
        ]
    }

    return steps.get(cause, ["Machine operating normally"])