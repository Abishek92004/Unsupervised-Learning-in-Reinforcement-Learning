import pygame
import sys
import random
import time
import csv
import os

# ================== CONFIG ==================
WIDTH, HEIGHT = 1200, 600
FPS = 60

ROAD_COLOR = (60, 60, 60)
LANE_COLOR = (255, 255, 255)
BG_COLOR = (25, 25, 25)

RL_CAR_COLOR = (0, 120, 255)
USL_CAR_COLOR = (0, 200, 120)

LANE_X = [-180, -120, -60, 0, 60, 120]
TARGET_LANE = 3          # BOTH must reach lane 3

CAR_SPEED = 2.5
MAX_STEPS = 4000
PARK_Y = 120

# ============================================

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Normal RL vs USL Parking")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 22)

LANE_POSITIONS = [200 + lx for lx in LANE_X]
TARGET_X = LANE_POSITIONS[TARGET_LANE - 1] - 10

LEFT_BOUND = LANE_POSITIONS[0] - 20
RIGHT_BOUND = LANE_POSITIONS[-1] + 20

# ================== CAR CLASS ==================
class Car:
    def __init__(self, x, y, color, name):
        self.x = x
        self.y = y
        self.width = 20
        self.height = 40
        self.color = color
        self.name = name

        self.action = "idle"
        self.prev_action = None

        # -------- METRICS --------
        self.steps = 0
        self.left_count = 0
        self.right_count = 0
        self.oscillations = 0
        self.lane_error_sum = 0

        self.start_time = time.time()
        self.finish_time = None

        self.parked = False
        self.timeout = False

    # ---------- MOVEMENT ----------
    def move_forward(self):
        self.action = "forward"
        self.y -= CAR_SPEED
        if self.y < PARK_Y:
            self.y = PARK_Y

    def move_left(self):
        self.action = "left"
        self.x -= CAR_SPEED
        self.left_count += 1
        if self.x < LEFT_BOUND:
            self.x = LEFT_BOUND

    def move_right(self):
        self.action = "right"
        self.x += CAR_SPEED
        self.right_count += 1
        if self.x > RIGHT_BOUND:
            self.x = RIGHT_BOUND

    # ---------- METRICS ----------
    def update_metrics(self):
        self.steps += 1
        self.lane_error_sum += abs(self.x - TARGET_X)

        if self.prev_action:
            if (self.prev_action == "left" and self.action == "right") or \
               (self.prev_action == "right" and self.action == "left"):
                self.oscillations += 1

        self.prev_action = self.action

    def elapsed_time(self):
        if self.finish_time:
            return round(self.finish_time - self.start_time, 2)
        return round(time.time() - self.start_time, 2)

    def draw(self, surface, offset_x):
        rect = pygame.Rect(self.x + offset_x, self.y, self.width, self.height)
        pygame.draw.rect(surface, self.color, rect)

# ================== POLICIES ==================

def normal_rl_policy(car):
    if car.parked or car.timeout:
        return

    # IMPORTANT: At parking row, do NOT allow forward anymore
    if car.y <= PARK_Y:
        action = random.choice(["left", "right"])
    else:
        action = random.choice(["left", "right", "forward"])

    if action == "left":
        car.move_left()
    elif action == "right":
        car.move_right()
    else:
        car.move_forward()

    # Parking condition
    if car.y <= PARK_Y and abs(car.x - TARGET_X) < 8:
        car.parked = True
        car.action = "parked"
        car.finish_time = time.time()

    if car.steps > MAX_STEPS:
        car.timeout = True
        car.action = "timeout"
        car.finish_time = time.time()

    car.update_metrics()

def usl_policy(car):
    if car.parked:
        return

    # Skill: lane alignment
    if abs(car.x - TARGET_X) > 3:
        if car.x < TARGET_X:
            car.move_right()
        else:
            car.move_left()
    else:
        car.move_forward()

    if car.y <= PARK_Y and abs(car.x - TARGET_X) < 5:
        car.parked = True
        car.action = "parked"
        car.finish_time = time.time()

    car.update_metrics()

# ================== DRAWING ==================
def draw_road(offset_x):
    pygame.draw.rect(screen, ROAD_COLOR, (offset_x + 50, 50, 300, 500))
    for lx in LANE_X:
        pygame.draw.line(
            screen,
            LANE_COLOR,
            (offset_x + 200 + lx, 60),
            (offset_x + 200 + lx, 540),
            3
        )

def draw_text(text, x, y):
    screen.blit(font.render(text, True, (255, 255, 255)), (x, y))

# ================== SAVE METRICS ==================
def save_metrics(cars):
    os.makedirs("metrics", exist_ok=True)

    with open("metrics/run_metrics.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Model", "Steps", "Control_Effort",
            "Avg_Lane_Error", "Oscillations",
            "Time", "Success"
        ])

        for car in cars:
            writer.writerow([
                car.name,
                car.steps,
                car.left_count + car.right_count,
                round(car.lane_error_sum / max(car.steps, 1), 2),
                car.oscillations,
                car.elapsed_time(),
                car.parked
            ])

    print("\n===== FINAL METRIC COMPARISON =====")
    for car in cars:
        print(f"\nModel: {car.name}")
        print(f"Steps-to-Goal: {car.steps}")
        print(f"Control Effort: {car.left_count + car.right_count}")
        print(f"Avg Lane Error: {round(car.lane_error_sum / car.steps, 2)}")
        print(f"Oscillations: {car.oscillations}")
        print(f"Time Taken: {car.elapsed_time()} s")
        print(f"Success: {car.parked}")

# ================== INIT ==================
rl_car = Car(190, 480, RL_CAR_COLOR, "Normal_RL")
usl_car = Car(190, 480, USL_CAR_COLOR, "USL")

# ================== MAIN LOOP ==================
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    normal_rl_policy(rl_car)
    usl_policy(usl_car)

    screen.fill(BG_COLOR)

    # LEFT: Normal RL
    draw_road(0)
    rl_car.draw(screen, 0)
    draw_text("Normal RL", 90, 15)
    draw_text(f"Action: {rl_car.action}", 70, 560)
    draw_text(f"Steps: {rl_car.steps}", 70, 580)

    # RIGHT: USL
    draw_road(WIDTH // 2)
    usl_car.draw(screen, WIDTH // 2)
    draw_text("USL (Skill-based)", WIDTH // 2 + 70, 15)
    draw_text(f"Action: {usl_car.action}", WIDTH // 2 + 70, 560)
    draw_text(f"Steps: {usl_car.steps}", WIDTH // 2 + 70, 580)

    pygame.display.flip()
    clock.tick(FPS)

    if rl_car.parked and usl_car.parked:
        save_metrics([rl_car, usl_car])
        pygame.quit()
        sys.exit()
