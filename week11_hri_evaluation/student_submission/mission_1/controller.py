"""Complete decide() using the transition requirements in the Lab 10 guide."""


def decide(state, event):
    phase = state["phase"]
    kind = event["kind"]
    target = event["target"]

    if kind == "CANCEL":
        return "cancel"  

    if kind == "REQUEST" and phase in ("IDLE", "CLARIFY", "CONFIRM", "RECOVERY", "CANCELLED"):
        if target in ("red", "blue"):
            return "select"
        return "clarify"

    if kind == "CORRECT":
        if target in ("red", "blue"):
            return "select"
        return "clarify"

    if kind == "CONFIRM" and phase == "CONFIRM":
        return "begin"

    if phase == "WAIT_READY" and kind == "READY":
       return "release"

    if kind == "TIMEOUT" and phase == "WAIT_READY":
        return "timeout"

    if kind == "TICK" and phase == "EXECUTING":
        return "advance"

    return "hold"
