import random
from env.models import State, Action
from env.reward import compute_reward

class EREnv:

    def __init__(self, difficulty="easy"):
        self.difficulty = difficulty
        self.reset()

    def reset(self):
        self.state_data = State(
            waiting_patients=random.randint(10, 20),
            critical_patients=random.randint(1, 5),
            available_doctors=5,
            available_beds=10,
            time_step=0
        )
        return self.state_data

    def step(self, action: Action):

        treated = min(action.treat_patients, self.state_data.waiting_patients)

        self.state_data.waiting_patients -= treated
        self.state_data.available_doctors -= min(action.assign_doctors, self.state_data.available_doctors)
        self.state_data.available_beds -= min(action.allocate_beds, self.state_data.available_beds)

        # new patients arrive
        self.state_data.waiting_patients += random.randint(1, 4)
        self.state_data.critical_patients += random.randint(0, 2)

        self.state_data.time_step += 1

        reward = compute_reward(self.state_data, treated)

        done = self.state_data.time_step >= 30

        return self.state_data, reward, done

    def state(self):
        return self.state_data