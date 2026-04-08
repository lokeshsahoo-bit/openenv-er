def compute_reward(state, treated):

    # reward for treating patients
    treat_score = treated / (state.waiting_patients + 1)

    # penalty if critical patients are not handled
    critical_penalty = 0.2 if state.critical_patients > 5 else 0

    # penalty if no doctors
    doctor_penalty = 0.1 if state.available_doctors <= 0 else 0

    reward = treat_score - critical_penalty - doctor_penalty

    if reward < 0:
        reward = 0.0
    if reward > 1:
        reward = 1.0

    return reward