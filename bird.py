import random

from pico2d import load_image, get_time, load_font

import game_world
import game_framework
from state_machine import StateMachine

FLY_SPEED_PPS = 667 # 20m/s * (1 / 0.03) = 667(소수점 반올림)

TIME_PER_ACTION = 1 / 14
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 14

class Fly:
    def __init__(self, Bird):
        self.Bird = Bird
        
    def enter(self, e):
        pass

    def exit(self, e):
        pass

    def do(self):
        self.Bird.frame = (self.Bird.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % 14
        self.Bird.x += self.Bird.dir * FLY_SPEED_PPS * game_framework.frame_time
        if self.Bird.x < 0 + self.Bird.image.w * 0.1 / 2 or 1600 - self.Bird.image.w * 0.1 / 2 < self.Bird.x:
            self.Bird.x -= self.Bird.dir * FLY_SPEED_PPS * game_framework.frame_time
            self.Bird.dir = self.Bird.face_dir = self.Bird.face_dir * -1


    def draw(self):
        if self.Bird.face_dir == 1: # right
            self.Bird.image.clip_composite_draw(int(self.Bird.frame) % 5 * 181, 338 - int(self.Bird.frame) // 5 * 170, 181, 170, 0, '', self.Bird.x, self.Bird.y, self.Bird.image.w * 0.1, self.Bird.image.h * 0.1)
        else: # face_dir == -1: # left
            self.Bird.image.clip_composite_draw(int(self.Bird.frame) % 5 * 181, 338 - int(self.Bird.frame) // 5 * 170, 181, 170, 0, 'h', self.Bird.x, self.Bird.y, self.Bird.image.w * 0.1, self.Bird.image.h * 0.1)


class Bird:
    image = None
    def __init__(self):
        self.x, self.y = random.randint(100, 1500), 300
        self.frame = 0
        self.face_dir = random.randint(0, 1)
        if self.face_dir is 0:
            self.face_dir = -1
        self.dir = self.face_dir
        if Bird.image is None:
            self.image = load_image('bird_animation.png')

        self.FLY = Fly(self)
        self.state_machine = StateMachine(self.FLY, {})

    def update(self):
        self.state_machine.update()

    def handle_event(self, event):
        self.state_machine.handle_state_event(('INPUT', event))

    def draw(self):
        self.state_machine.draw()