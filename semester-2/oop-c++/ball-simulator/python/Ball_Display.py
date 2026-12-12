import pygame
import csv
import os
from Ball_List import BallList
from plotter import Plotter, STATUS_COLORS
import threading


class OptimizedDisplay:
    def __init__(self):
        pygame.init()

        self.screen_width = 1100
        self.screen_height = 600
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height))
        pygame.display.set_caption("Infection simulation")

        self.BLACK = (0, 0, 0)
        self.WHITE = (255, 255, 255)
        self.GRAY = (128, 128, 128)

        self.simulation_surface = pygame.Surface((800, 600))

        self.ball_count = ball_count()
        print(f"Liczba kulek: {self.ball_count}")

        self.plotter = Plotter()
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 24)
        self.font_small = pygame.font.Font(None, 18)

        self.colours = {
            'blue': (0, 0, 255),
            'red': (255, 0, 0),
            'gray': (128, 128, 128),
            'grey': (128, 128, 128)
        }

        self.all_frames_data = []
        self.current_frame = 0
        self.total_frames = 0
        self.loading_complete = False
        self.loading_progress = 0

        self.playing = True
        self.frame_rate = 60
        self.last_frame_time = 0
        self.frame_interval = 1000 // self.frame_rate  # ms między klatkami

        self.image_loaded = False
        self.image_surface_scaled = None
        self.last_plot_update = 0
        self.plot_update_interval = 100

        self.load_status = "Rozpoczynam ładowanie danych..."

        self.plot_thread = None
        self.plot_pending = False

    def pygame_color_from_status(self, status):
        """Konwertuje status na kolor pygame przez STATUS_COLORS"""
        color_name = STATUS_COLORS.get(status, 'black')
        return self.colours.get(color_name, (0, 0, 0))

    def preload_all_frames(self):
        """Ładuje wszystkie klatki na początku"""
        self.load_status = "Ładowanie danych z CSV..."
        frames = []

        try:
            with open("data/simulator.csv", newline='') as csvfile:
                reader = csv.reader(csvfile)
                next(reader)

                current_frame_data = []
                balls_in_frame = 0
                processed_frames = 0

                for row_num, row in enumerate(reader):
                    current_frame_data.append(row)
                    balls_in_frame += 1

                    if balls_in_frame == self.ball_count:
                        frame_data = self.process_frame_data(
                            current_frame_data)
                        frames.append(frame_data)

                        processed_frames += 1

                        if processed_frames % 100 == 0:
                            self.loading_progress = processed_frames
                            self.load_status = f"Przetworzono {processed_frames} klatek..."
                            print(f"Przetworzono {processed_frames} klatek")

                        current_frame_data = []
                        balls_in_frame = 0

        except FileNotFoundError:
            self.load_status = "Błąd: Nie znaleziono pliku data/simulator.csv"
            print("Błąd: Nie znaleziono pliku data/simulator.csv")
            return []
        except Exception as e:
            self.load_status = f"Błąd ładowania: {str(e)}"
            print(f"Błąd podczas ładowania: {e}")
            return []

        self.load_status = f"Ładowanie zakończone! Załadowano {len(frames)} klatek"
        print(f"Ładowanie zakończone! Załadowano {len(frames)} klatek")
        return frames

    def process_frame_data(self, raw_frame_data):
        """Przetwarza surowe dane klatki na gotowe struktury do rysowania"""
        try:
            balls = BallList(raw_frame_data)

            frame_data = {
                'circles': [],
                'balls_for_plot': balls
            }

            for ball in balls.balls:
                frame_data['circles'].append((
                    int(ball.pos_x),
                    int(ball.pos_y),
                    int(ball.rad),
                    self.pygame_color_from_status(ball.infection_status)
                ))

            return frame_data

        except Exception as e:
            print(f"Błąd przetwarzania klatki: {e}")
            return {'circles': [], 'balls_for_plot': None}

    def draw_current_frame(self):
        """Rysuje aktualną klatkę - ultra szybko!"""
        if not self.loading_complete or self.current_frame >= self.total_frames:
            return

        self.simulation_surface.fill(self.BLACK)

        frame_data = self.all_frames_data[self.current_frame]

        for x, y, radius, color in frame_data['circles']:
            pygame.draw.circle(self.simulation_surface, color, (x, y), radius)

    def update_plot_if_needed(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_plot_update >= self.plot_update_interval:
            if self.loading_complete and self.current_frame < self.total_frames:
                if not self.plot_thread or not self.plot_thread.is_alive():
                    frame_data = self.all_frames_data[self.current_frame]
                    if frame_data['balls_for_plot']:
                        self.plot_thread = threading.Thread(
                            target=self._generate_and_load_plot,
                            args=(frame_data['balls_for_plot'],)
                        )
                        self.plot_thread.start()
                        self.last_plot_update = current_time

    def _generate_and_load_plot(self, balls_for_plot):
        try:
            self.image_surface_scaled = pygame.transform.scale(
                self.plotter.create_plot_surface(balls_for_plot), (300, 300))
            self.image_loaded = True
        except Exception as e:
            print(f"Błąd generowania wykresu: {e}")

    def update_image(self):
        """Aktualizuje obrazek z wykresu"""
        try:
            if os.path.exists("data/infection.png"):
                image = pygame.image.load("data/infection.png")
                self.image_surface_scaled = pygame.transform.scale(
                    image, (300, 300))
                self.image_loaded = True
        except pygame.error as e:
            print(f"Nie można załadować obrazka: {e}")

    def advance_frame(self):
        """Przechodzi do następnej klatki"""
        if not self.loading_complete:
            return

        current_time = pygame.time.get_ticks()
        if current_time - self.last_frame_time >= self.frame_interval:
            if self.playing:
                self.current_frame = (
                    self.current_frame + 1) % self.total_frames
                self.last_frame_time = current_time

    def draw_loading_screen(self):
        """Rysuje ekran ładowania"""
        self.screen.fill(self.BLACK)

        title = self.font.render(
            "Ładowanie danych symulacji...", True, self.WHITE)
        title_rect = title.get_rect(center=(self.screen_width // 2, 200))
        self.screen.blit(title, title_rect)

        status = self.font_small.render(self.load_status, True, self.WHITE)
        status_rect = status.get_rect(center=(self.screen_width // 2, 250))
        self.screen.blit(status, status_rect)

        if self.loading_progress > 0:
            bar_width = 400
            bar_height = 20
            bar_x = (self.screen_width - bar_width) // 2
            bar_y = 300

            pygame.draw.rect(self.screen, self.GRAY,
                             (bar_x, bar_y, bar_width, bar_height))

            if self.loading_progress > 0:
                progress_width = min(
                    bar_width, (self.loading_progress // 10) * (bar_width // 100))
                pygame.draw.rect(self.screen, self.GREEN,
                                 (bar_x, bar_y, progress_width, bar_height))

        instructions = [
            "Trwa ładowanie i optymalizacja danych...",
            "To może potrwać chwilę przy dużych plikach CSV"
        ]

        for i, instruction in enumerate(instructions):
            text = self.font_small.render(instruction, True, self.GRAY)
            text_rect = text.get_rect(
                center=(self.screen_width // 2, 400 + i * 30))
            self.screen.blit(text, text_rect)

    def draw_ui(self):
        """Rysuje interfejs użytkownika"""

        frame_info = self.font.render(
            f"Klatka: {self.current_frame + 1}/{self.total_frames}",
            True, self.WHITE
        )
        self.screen.blit(frame_info, (10, 35))

        speed_info = self.font.render(
            f"Prędkość: {self.frame_rate} FPS", True, self.WHITE)
        self.screen.blit(speed_info, (10, 60))

        instructions = [
            "SPACE - Pauza/Wznów",
            "ESC - Wyjście"
        ]

        y_offset = self.screen_height - len(instructions) * 20 - 10
        for i, instruction in enumerate(instructions):
            text = self.font_small.render(instruction, True, self.WHITE)
            self.screen.blit(text, (10, y_offset + i * 20))

    def handle_input(self, event):
        """Obsługuje input użytkownika"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.playing = not self.playing
            elif event.key == pygame.K_END:
                self.current_frame = self.total_frames - 1

    def run(self):
        """Główna pętla programu"""
        running = True

        print("Rozpoczynam ładowanie danych...")
        self.all_frames_data = self.preload_all_frames()
        self.total_frames = len(self.all_frames_data)
        self.loading_complete = True

        if self.total_frames == 0:
            print("Brak danych do wyświetlenia!")
            return

        self.update_plot_if_needed()

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    else:
                        self.handle_input(event)

            self.screen.fill(self.BLACK)

            if not self.loading_complete:
                self.draw_loading_screen()
            else:
                self.advance_frame()

                self.draw_current_frame()
                self.screen.blit(self.simulation_surface, (0, 0))

                pygame.draw.line(self.screen, self.WHITE,
                                 (800, 0), (800, self.screen_height), 2)

                if self.image_loaded and self.image_surface_scaled:
                    image_x = 800
                    image_y = (self.screen_height - 300) // 2
                    self.screen.blit(self.image_surface_scaled,
                                     (image_x, image_y))

                self.draw_ui()

                self.update_plot_if_needed()

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()


def ball_count(file="data/init.txt"):
    """Liczy liczbę kulek z pliku konfiguracyjnego"""
    out = 0
    try:
        with open(file, "r") as handle:
            for line in handle:
                out += int(line.strip())
        return out
    except FileNotFoundError:
        print(
            f"Plik {file} nie został znaleziony. Używam domyślnej wartości 100.")
        return 100
