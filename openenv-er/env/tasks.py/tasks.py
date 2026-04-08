def easy(state):
    if state.waiting_patients < 10:
        return 1.0
    return 0.0


def medium(state):
    if state.waiting_patients < 5 and state.critical_patients < 3:
        return 1.0
    return 0.0


def hard(state):
    if state.waiting_patients == 0 and state.critical_patients == 0:
        return 1.0
    return 0.0