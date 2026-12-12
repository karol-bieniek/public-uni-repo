
import random

from dots_and_boxes import DotsAndBoxes, DotsAndBoxesMove, DotsAndBoxesState

from game import Game
from move import Move
from player import Player
from state import State

from typing import Callable, List, Iterable




class ComputerPlayer(Player):
    def __init__(self, depth: int, heuristic: Callable[[State, "ComputerPlayer"], float], char: str):
        super().__init__(char)
        self.depth: int = depth
        self.heuristic: Callable[[State, ComputerPlayer], float] = heuristic


    def choose_move(self, current_state: State) -> Move:
        best_score: float = float('-inf')
        best_move: Move = None
        best_moves: list = []

        for move in current_state.get_moves():
            next_state: State = current_state.make_move(move)

            maxing_next_move: bool = (self == next_state.get_current_player())

            score = self._min_max(next_state, self.depth, maxing_next_move)

            if score > best_score:
                best_moves.clear()
                best_score = score
                best_move = move


            elif score == best_score:
                best_moves.append(move)

        if best_moves:
            best_move = random.choice(best_moves)


        return best_move


    def _min_max(self, state: State, depth: int, is_maximizing: bool, \
                 alpha: float=float('-inf'), beta: float=float('inf')) -> float:
        if state.is_finished() or depth == 0:
            return self.heuristic(state, self)

        if is_maximizing:
            for move in state.get_moves():
                next_state: State = state.make_move(move)

                maxing_next_move: bool = (state.get_current_player() == next_state.get_current_player())

                alpha = max(alpha, self._min_max(next_state, depth-1, maxing_next_move, alpha, beta))
                if alpha >= beta:
                    return alpha
            return alpha
        else:
            for move in state.get_moves():
                next_state: State = state.make_move(move)

                maxing_next_move: bool = (state.get_current_player() == next_state.get_current_player())
                beta = min(beta, self._min_max(next_state, depth-1, not maxing_next_move, alpha, beta))
                if alpha >= beta:
                    return beta
            return beta



