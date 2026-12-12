from Ball import Ball
from collections import Counter


class BallList:
    def __init__(self, lines):
        self.balls = []
        for line in lines:
            self.balls.append(Ball(
                        float(line[0]),
                        float(line[1]),
                        float(line[2]),
                        line[3]
                    ))

    def calculate_infection_numbers(self):
        return Counter(ball.infection_status for ball in self.balls)
