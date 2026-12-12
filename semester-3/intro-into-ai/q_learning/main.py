import gymnasium as gym
import minigrid
import numpy as np
from tqdm import trange


from minigrid.core.constants import DIR_TO_VEC
from q_learning import QLearningAgent
from plotter import make_plot

MAX_STEPS = 250
EPOCHS = 100
N_RUNS = 20

all_rewards = np.zeros((N_RUNS, EPOCHS))
all_success = np.zeros((N_RUNS, EPOCHS))
all_steps = np.zeros((N_RUNS, EPOCHS))

for run in trange(N_RUNS, desc="Training runs"):
    print(f"Run {run+1}/{N_RUNS}")

    agent = QLearningAgent(
        t_max=MAX_STEPS,
        discount_factor=0.9,
        learning_rate=0.9,
        exploration_prob=0.6,
        environment_name="MiniGrid-FourRooms-v0",
        actions=[0, 1, 2]
    )

    history_total_reward, history_is_success, history_steps_to_finish = agent.train(epochs=EPOCHS)

    all_rewards[run] = history_total_reward
    all_success[run] = history_is_success
    all_steps[run] = history_steps_to_finish

mean_rewards = np.mean(all_rewards, axis=0)
mean_success = np.mean(all_success, axis=0)
mean_steps = np.mean(all_steps, axis=0)

epochs_list = np.arange(1, EPOCHS + 1)

make_plot(mean_rewards, mean_success, mean_steps, epochs_list)



# POKAZ AGENTA
strategy = agent.get_q_table()

env = gym.make(
    "MiniGrid-FourRooms-v0",
    render_mode="human",
    max_steps=MAX_STEPS,
    goal_pos=(2, 2),
    agent_pos=(7, 7)
)

width = env.unwrapped.width
height = env.unwrapped.height
n_dirs = len(DIR_TO_VEC)

obs, info = env.reset()
done = False
while not done:
    state = (env.unwrapped.agent_pos, env.unwrapped.agent_dir)
    state_id = agent.get_state_id(state)
    action = agent.select_action(state, is_exploring=False)

    obs, reward, terminated, truncated, info = env.step(action)
    done = terminated or truncated
env.close()