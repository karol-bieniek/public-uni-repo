from dots_and_boxes import DotsAndBoxesState
from ComputerPlayer import ComputerPlayer
from player import Player



def dots_and_boxes_heuristic(state: DotsAndBoxesState, player: Player) -> float:
    player_scores = state.get_scores().get(player)
    opponets_scores = sum(state.get_scores().values()) - player_scores

    return player_scores - opponets_scores
