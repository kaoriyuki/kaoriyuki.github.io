🧱 四十歲後的新玩具
大叔的 樂 高 日 記
小時候買不起的積木，現在買得起了。順便學會用 Python 叫機器人動起來，用 Pybricks 與 EV3 MicroPython，把「大人的下班後」玩得像週末的孩子。
右邊的小機器人是迷你遊樂場：寫一行，走一步，試試把它送到旗子那裡。
🏁
嗶！
# 按下按鈕，機器人就會照做
🎉 抵達終點！大叔笑到假牙掉出來（開玩笑的）。
為什麼大叔適合玩這個？
不趕進度、不比誰厲害，樂趣就是最大的 KPI。
🛠️
手感是老本行
組裝、除錯、反覆調整，這些經驗在機器人上全部用得到。
🐍
Python 夠白話
Pybricks 把馬達、感測器包成簡單的指令，幾行就能讓車子動。
☕
十五分鐘也能玩
泡杯茶，改一個數字，馬上看到結果。不用整個週末。
大叔學習地圖
從會動，到會想，慢慢升級就好。
Lv1
讓它動起來
馬達轉一圈、車子直走 200 mm，再發出一聲嗶。
Lv2
認識感測器
用顏色、超音波、觸碰感測器，讓機器人「看見」世界。
Lv3
學會判斷
if、while 登場：看到黑線就轉彎，碰到牆就後退。
Lv4
整理成函式
把常用動作打包，程式變短，腦袋也輕鬆。
Lv5
自創關卡
排一條賽道、設計任務，邀孩子或朋友來挑戰。
第一段程式長這樣
兩種玩法的寫法很像，先挑你手上有的硬體。
```
#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor
from pybricks.parameters import Port
from pybricks.robotics import DriveBase

ev3 = EV3Brick()
left = Motor(Port.B)
right = Motor(Port.C)
robot = DriveBase(left, right, wheel_diameter=55.5, axle_track=104)

robot.straight(200)  # 前進 200 mm
robot.turn(90)        # 右轉 90 度
ev3.speaker.beep()
```
EV3 版：馬達接在 B、C 埠，輪徑與輪距請換成你自己車子的數字。
大叔闖關清單
打勾就會長積木條，滿格就是畢業。
[ ] 把積木倒在地板上，先深呼吸
[ ] 讓馬達轉起來
[ ] 讓機器人走 20 公分
[ ] 加一聲嗶，慶祝一下
[ ] 用感測器避開一堵牆
[ ] 讓孩子（或老婆）說一句「欸，還不錯」
已完成 0 / 6 關
「機器人撞牆沒關係，我們也是這樣長大的。」 —— 每個在客廳地板爬來爬去的大叔
用積木與 Python 做成 · 別忘了起身伸展腰椎 🧱
