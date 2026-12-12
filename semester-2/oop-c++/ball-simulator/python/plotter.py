import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from Ball import Infection_Status
from Ball_List import BallList
import io
import pygame


STATUS_COLORS = {
    Infection_Status.Healthy: 'blue',
    Infection_Status.Infected: 'red',
    Infection_Status.After_Infection: 'gray'
}


class Plotter:
    def create_plot_surface(self, ball_list: BallList) -> pygame.Surface:
        infection_counts = ball_list.calculate_infection_numbers()

        labels, sizes, colors = zip(*[
            (status.value, count, STATUS_COLORS.get(status, 'black'))
            for status, count in infection_counts.items()
        ])

        fig, ax = plt.subplots(figsize=(5, 5))
        ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
        ax.axis('equal')
        ax.set_title('Infection status')

        buf = io.BytesIO()
        fig.savefig(buf, format='png')
        plt.close(fig)
        buf.seek(0)

        return pygame.image.load(buf, 'PNG')
