import os
import random
from env.er_env import EREnv
from env.models import Action

API_BASE_URL = os.getenv("API_BASE_URL")
MODEL_NAME = os.getenv("MODEL_NAME")
HF_TOKEN = os.getenv("HF_TOKEN")

print("[START]")

env = EREnv()
state = env.reset()

total_reward = 0

for step in range(30):

    action = Action(
        treat_patients=random.randint(1, 3),
        assign_doctors=random.randint(0, 2),
        allocate_beds=random.randint(0, 2)
    )

    state, reward, done = env.step(action)
    total_reward += reward

    print(f"[STEP] step={step} reward={reward}")

    if done:
        break

print(f"[END] total_reward={total_reward}")