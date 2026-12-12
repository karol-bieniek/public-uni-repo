import csv
import argparse



def read_transition_function_csv(path) -> dict:
    transition_function: dict = {}
    with open(f"transition_function/{path}") as file:
        reader = csv.DictReader(file, delimiter=',')
        for row in reader:
            state = row["current_state"]
            symbol = row["current_symbol"]
            new_symbol = row["new_symbol"]
            direction = row["direction"]
            new_state = row["new_state"]
            transition_function.setdefault((state, symbol), []).append((new_symbol, direction, new_state))
    return transition_function


def turing(tape: str, transitions: dict) -> list:
    tape: list = list(tape)
    position: int = 0
    state: str = 'init'
    history: list = []

    return process(tape, position, state, history, transitions)


def process(tape: list, position: int, state: str, history: list, transitions:dict) -> list:

    history = history + [(list(tape), position, state)]

    if state.startswith('halt'):
        return history

    current_symbol = tape[position]

    for new_symbol, direction, next_state in transitions.get((state, current_symbol), []):

        new_tape = list(tape)
        new_tape[position] = new_symbol
        new_pos = position

        removed = False
        if '_' in new_tape:
            new_tape.remove('_')
            removed = True

        if direction == 'L':
            new_pos -= 1
            if new_pos < 0:
                new_tape = ['_'] + new_tape
                new_pos = 0
        elif direction == 'R':
            new_pos += 1
            if new_pos >= len(new_tape):
                new_tape.append('_')
        else:
            if removed and new_pos > 0:
                new_tape.append('_')
            elif removed and new_pos == 0:
                new_tape = ['_'] + new_tape


        next_stage = process(new_tape, new_pos, next_state, history, transitions)

        if next_stage:      # mamy halt
            return next_stage  
    return None  # brak ścieżki w tej gałęzi


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('csv', type=str)
    parser.add_argument('tape', type=str)

    args = parser.parse_args()

    try:
        transition_function = read_transition_function_csv(args.csv)
        result = turing(args.tape, transition_function)

        if not result:
            print("No halting sequence found.")
        else:
            for tape, position, state in result:
                tape_str = ''.join(tape)
                print(f"{tape_str} {state}")
                print(' ' * position + '^')
    except FileNotFoundError:
        print(f"'transition_function/{args.csv}' not found.")
    except Exception as e:
        print(f"An error occurred: {e}")