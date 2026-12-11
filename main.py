#!/usr/bin/env pybricks-micropython
"""
EV3 / IKEA LILLABO 火車 v1 首測程式（Pybricks / LEGO EV3 MicroPython）

- 中型馬達接 A 埠
- 緩慢加速，避免起步打滑或把導向銷頂出溝槽
- 行駛中按 UP / DOWN 調速，按 CENTER 停車
- 90 秒後自動停車，避免首測時失控太久

若火車方向相反：把 DIRECTION 改成 -1 再重新上傳。
"""

from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor
from pybricks.parameters import Port, Button
from pybricks.tools import wait, StopWatch

# ---- 可調參數（單位：馬達度/秒；齒輪總減速約 10:1）----
DIRECTION = 1          # 方向相反時改成 -1
START_SPEED = 300      # 起步速度
CRUISE_SPEED = 600     # 預設巡航速度，首測先用這個
MAX_SPEED = 900        # 調速上限，首測不要再高
MIN_SPEED = 200
SPEED_STEP = 100       # 每按一次 UP/DOWN 的增減量
RAMP_STEP = 50         # 每 100 ms 增加的速度
RUN_LIMIT_MS = 90000   # 自動停車時間

ev3 = EV3Brick()
motor = Motor(Port.A)


def show(speed):
    ev3.screen.clear()
    ev3.screen.draw_text(10, 20, "LILLABO train")
    ev3.screen.draw_text(10, 50, "Speed: {}".format(speed))
    ev3.screen.draw_text(10, 80, "UP/DOWN: adjust")
    ev3.screen.draw_text(10, 100, "CENTER: stop")


def ramp_to(target, current):
    while current < target:
        current = min(target, current + RAMP_STEP)
        motor.run(DIRECTION * current)
        wait(100)
    return current


def main():
    ev3.speaker.beep(600, 150)
    speed = ramp_to(CRUISE_SPEED, START_SPEED)
    show(speed)

    timer = StopWatch()
    while timer.time() < RUN_LIMIT_MS:
        pressed = ev3.buttons.pressed()

        if Button.CENTER in pressed:
            break
        if Button.UP in pressed and speed < MAX_SPEED:
            speed += SPEED_STEP
            motor.run(DIRECTION * speed)
            show(speed)
            while Button.UP in ev3.buttons.pressed():
                wait(10)
        elif Button.DOWN in pressed and speed > MIN_SPEED:
            speed -= SPEED_STEP
            motor.run(DIRECTION * speed)
            show(speed)
            while Button.DOWN in ev3.buttons.pressed():
                wait(10)

        wait(20)

    # 緩慢降速後煞車，不要瞬間鎖死車輪
    while speed > 0:
        speed = max(0, speed - RAMP_STEP)
        motor.run(DIRECTION * speed)
        wait(80)
    motor.brake()
    ev3.speaker.beep(400, 200)
    ev3.screen.clear()
    ev3.screen.draw_text(10, 50, "Stopped")


main()
