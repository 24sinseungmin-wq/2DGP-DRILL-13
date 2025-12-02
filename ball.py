from pico2d import load_image, load_font, draw_rectangle, get_canvas_width, get_canvas_height, clamp
import game_world
import common
import random

class Ball:
    image = None

    def __init__(self):
        self.x = random.randint(10,common.court.w-10-1)
        self.y = random.randint(10,common.court.h-10-1)
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')

    def draw(self):
        sx=self.x-common.court.window_left
        sy=self.y-common.court.window_bottom
        self.image.draw(sx, sy)

    def update(self):
        pass

    def get_bb(self):
        return self.x - 10, self.y - 10, self.x + 10, self.y + 10

    def handle_collision(self, group, other):
        match group:
            case 'boy:ball':
                game_world.remove_object(self)