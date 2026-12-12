from ComputerPlayer import ComputerPlayer
from dots_and_boxes_heuristic import dots_and_boxes_heuristic



from dots_and_boxes import DotsAndBoxes, DotsAndBoxesMove, DotsAndBoxesState
from game import Game
from move import Move
from player import Player
from state import State



def examine_computer_players(player_1_depth: int, player_2_depth: int, board_size: int, game_number: int) -> None:
    DRAW: str = "Draw"

    player_1 = ComputerPlayer(player_1_depth, dots_and_boxes_heuristic, '1')
    player_2 = ComputerPlayer(player_2_depth, dots_and_boxes_heuristic, '2')

    winners: dict[str, int] = {player_1.char: 0, player_2.char: 0, DRAW: 0}

    for _ in range(game_number):
        game = DotsAndBoxes(board_size, player_1, player_2)
        while not game.is_finished():
            if game.get_current_player().char == player_1.char:
                move = player_1.choose_move(game.state)
            else:
                move = player_2.choose_move(game.state)
            game.make_move(move)

        if game.get_winner() is None:
            winners[DRAW] += 1
        else:
            winners[game.get_winner().char] += 1

    print(f'\n\nPODSUMOWANIE')
    print(f'Wygrane gracza nr 1: {winners[player_1.char]} -> głębokość={player_1_depth}')
    print(f'Wygrane gracza nr 2: {winners[player_2.char]} -> głębokość={player_2_depth}')
    print(f'Remisy: {winners[DRAW]}')



def main()->None:
    depths = range(1, 9)
    depths_pairs = [(d1, d2) for d1 in depths for d2 in depths]

    for d1, d2 in depths_pairs:
        examine_computer_players(player_1_depth=d1, player_2_depth=d2, \
                                board_size=2, game_number=10)



if __name__ == "__main__":
    main()


