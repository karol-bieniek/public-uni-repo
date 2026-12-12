from enum import Enum


class Infection_Status(Enum):
    Healthy = "Healthy"
    Infected = "Infected"
    After_Infection = "After_Infection"


class Ball:
    def __init__(self, pos_x, pos_y, rad, infection_status):
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.rad = rad
        if infection_status == "Healthy":
            self.infection_status = Infection_Status.Healthy
        elif infection_status == "Infected":
            self.infection_status = Infection_Status.Infected
        else:
            self.infection_status = Infection_Status.After_Infection
