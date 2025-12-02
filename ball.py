from pico2d import load_image, load_font, draw_rectangle, get_canvas_width, get_canvas_height, clamp
import game_world,common
import random

DEF_RANGE_TOP=890
DEF_RANGE_BOTTOM=245
TOP_BOTTOM_DELTA=100
DEF_RANGE_LEFT_TOP=160
DEF_RANGE_RIGHT_TOP=1837-DEF_RANGE_LEFT_TOP
#DEF_RANGE_LEFT_BOTTOM=DEF_RANGE_LEFT_TOP+TOP_BOTTOM_DELTA
#DEF_RANGE_RIGHT_BOTTOM=DEF_RANGE_RIGHT_TOP-TOP_BOTTOM_DELTA


class Ball:
    image = None

    def __init__(self):
        #기본 랜덤-플레이어가 이동 가능한 모든 영역
        #self.x=random.randint(10,common.court.w-10-1)
        #self.y=random.randint(10,common.court.h-10-1)

        #사다리꼴 풋살 경기장 내
        self.y = random.randint(DEF_RANGE_BOTTOM,DEF_RANGE_TOP)
        x_range_delta_mul=float(self.y-DEF_RANGE_BOTTOM)/(DEF_RANGE_TOP-DEF_RANGE_BOTTOM)
        self.x = random.randint(int(DEF_RANGE_LEFT_TOP+TOP_BOTTOM_DELTA*x_range_delta_mul),int(DEF_RANGE_RIGHT_TOP-TOP_BOTTOM_DELTA*x_range_delta_mul))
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