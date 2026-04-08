from env.er_env import EREnv
from env.models import Action
import gradio as gr

env = EREnv()

def reset_env():
    state = env.reset()
    return str(state)

def step_env(treat, doctors, beds):
    action = Action(
        treat_patients=int(treat),
        assign_doctors=int(doctors),
        allocate_beds=int(beds)
    )
    state, reward, done = env.step(action)
    return str(state), reward, done

with gr.Blocks() as demo:
    gr.Markdown("# ER OpenEnv")

    btn = gr.Button("Reset")
    out1 = gr.Textbox()

    btn.click(reset_env, outputs=out1)

    treat = gr.Number()
    doc = gr.Number()
    bed = gr.Number()

    btn2 = gr.Button("Step")

    state_out = gr.Textbox()
    reward_out = gr.Number()
    done_out = gr.Textbox()

    btn2.click(step_env, inputs=[treat, doc, bed],
               outputs=[state_out, reward_out, done_out])

demo.launch()