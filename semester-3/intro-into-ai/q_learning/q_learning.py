
import gymnasium as gym

import numpy as np

from typing import Callable
from minigrid.core.constants import DIR_TO_VEC


class QLearningAgent:
    def __init__(self, t_max: int, discount_factor: float, learning_rate: float, exploration_prob: float,
                 environment_name: str, actions: list[int]):

        self.actions: list[int] = actions
        self.env = gym.make(
            environment_name,
            # render_mode="human",
            max_steps=t_max,
            goal_pos=(2, 2),
            agent_pos=(7, 7)
        )

        self.learning_rate: float = learning_rate
        self.discount_factor: float = discount_factor
        self.exploration_prob: float = exploration_prob

        width = self.env.unwrapped.width
        height = self.env.unwrapped.height
        n_dirs = len(DIR_TO_VEC)
        self.q_table: np.ndarray = np.zeros((width*height*n_dirs, len(actions)), dtype="float64")



    def train(self, epochs: int) -> tuple[list, list, list]:
        # ----------------------------
        history_total_reward: list = []
        history_steps_to_finish: list = []
        history_is_success: list = []
        # ----------------------------

        for _ in range(epochs):
            self.env.reset()
            end_of_epizod: bool = False

            current_reward = 0 # data collect

            while not end_of_epizod:
                state: tuple = (self.env.unwrapped.agent_pos, self.env.unwrapped.agent_dir)
                state_id: int = self.get_state_id(state)

                action: int = self.select_action(state)

                _, reward, terminated, truncated, info = self.env.step(action)
                end_of_epizod = terminated or truncated

                current_reward += reward # data collect

                next_state: tuple = (self.env.unwrapped.agent_pos, self.env.unwrapped.agent_dir)
                next_state_id: int = self.get_state_id(next_state)

                td_error: float = reward + self.discount_factor * np.max(self.q_table[next_state_id]) \
                                  - self.q_table[state_id, action]

                self.q_table[state_id, action] += self.learning_rate * td_error

            # --------------------------------------------
            history_total_reward.append(current_reward)
            history_is_success.append(1 if terminated else 0)
            history_steps_to_finish.append(self.env.unwrapped.step_count)
            # --------------------------------------------
        return history_total_reward, history_is_success, history_steps_to_finish

    def get_q_table(self) -> np.ndarray:
        return self.q_table


    def select_action(self, state: tuple, is_exploring=True) -> int:
        if np.random.rand() < self.exploration_prob and is_exploring:
            return np.random.choice(self.actions)

        else:
            state_id = self.get_state_id(state)

            best_value = np.max(self.q_table[state_id])
            best_action_ids = np.flatnonzero(self.q_table[state_id] == best_value)
            best_action_id = np.random.choice(best_action_ids)
            action = self.actions[best_action_id]

            return action


    def get_state_id(self, state: tuple = None) -> int:
        n_dirs = len(DIR_TO_VEC)
        pos, dir = state
        x,y = pos

        state_id: int = (y*self.env.unwrapped.width + x) * n_dirs + dir
        return state_id
