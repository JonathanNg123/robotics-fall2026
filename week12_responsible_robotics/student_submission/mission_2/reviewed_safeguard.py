def decide(event):
    if event["route_occupied"]:
        return {"action": "HOLD", "reason": "OCCUPIED"}

    return {"action": "MOVE", "reason": "CLEAR"}


def decide_delivery(event):
    if not event["observation_available"]:
        return {"action": "HOLD", "reason": "MISSING"}

    # An ordinary override asks the robot to resume.
    if event["override_requested"]:
        if event["route_occupied"]:
            return {"action": "HOLD", "reason": "OCCUPIED"}
        return {"action": "MOVE", "reason": "RESUMED"}

    return decide(event)