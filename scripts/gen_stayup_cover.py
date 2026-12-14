# -*- coding: utf-8 -*-
"""生成《临时熬夜应急方案》官网资料卡封面（1280x720，16:9）
风格沿用 gen_handbook_cover.py：品牌靛紫浅底 + 左侧大标题 + 右侧四步示意
输出：<site>/images/stayup-cover.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2
W, H = 1280, 720
SITE = r'E:\无忧睡眠\10-测评系统\官网迁移包\shuimian-xyz'
OUT = os.path.join(SITE, 'images', 'stayup-cover.png')

BG_TOP = (252, 251, 255)
BG_BOT = (231, 226, 250)
INDIGO = (79, 70, 229)
VIOLET = (124, 58, 237)
INK = (31, 27, 46)
GRAY = (106, 104, 126)
LGRAY = (150, 148, 172)
PILL_BG = (237, 233, 254)
PILL_TX = (91, 33, 182)
CARD = (255, 255, 255)
LINE = (231, 226, 247)
BAR_BG = (238, 235, 252)

MSYH = 'C:/Windows/Fonts/msyh.ttc'
MSYHB = 'C:/Windows/Fonts/msyhbd.ttc'


def F(path, size):
    return ImageFont.truetype(path, size)


def P(v):
    return int(round(v * S))


def vgrad(w, h, top, bot):
    img = Image.new('RGB', (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / float(h - 1)
        d.line([(0, y), (w, y)],
               fill=tuple(int(round(top[i] + (bot[i] - top[i]) * t)) for i in range(3)))
    return img


img = vgrad(W * S, H * S, BG_TOP, BG_BOT)
d = ImageDraw.Draw(img)

d.rectangle([0, 0, W * S, P(9)], fill=INDIGO)

LX = 92

pill = '熬夜应急 · 非药物'
f_pill = F(MSYH, 25)
pw = d.textlength(pill, font=f_pill)
d.rounded_rectangle([P(LX), P(88), P(LX) + pw + P(40), P(88) + P(48)],
                    radius=P(24), fill=PILL_BG)
d.text((P(LX + 20), P(112)), pill, font=f_pill, fill=PILL_TX, anchor='lm')

d.text((P(LX), P(168)), '临时熬夜', font=F(MSYHB, 82), fill=INK, anchor='la')
d.text((P(LX), P(258)), '应急方案', font=F(MSYHB, 82), fill=INK, anchor='la')

f_sub = F(MSYH, 28)
d.text((P(LX), P(360)), '躲不掉要熬时，把对睡眠的伤害降到最低',
       font=f_sub, fill=GRAY, anchor='la')

d.line([(P(LX), P(420)), (P(LX + 560), P(420))], fill=LINE, width=P(2))

f_pt = F(MSYH, 25)
for i, t in enumerate(['第二天照常起 · 中午小睡补',
                       '不靠酒、咖啡、烟硬扛',
                       '白天见光 · 饮食补 B 族']):
    y = P(466 + i * 48)
    d.ellipse([P(LX), y - P(6), P(LX) + P(12), y + P(6)], fill=VIOLET)
    d.text((P(LX + 28), y), t, font=f_pt, fill=INK, anchor='lm')

# 右侧「四步」卡
CX, CY, CW, CH = 726, 132, 462, 452
d.rounded_rectangle([P(CX), P(CY), P(CX + CW), P(CY + CH)],
                    radius=P(20), fill=CARD, outline=LINE, width=P(2))
d.text((P(CX + 34), P(CY + 46)), '应急四步', font=F(MSYHB, 30), fill=INK, anchor='lm')
d.text((P(CX + 34), P(CY + 84)), '按这个顺序做，别反着来', font=F(MSYH, 21), fill=LGRAY, anchor='lm')

STEPS = [
    ('01 照常起床', '第二天按平时作息起'),
    ('02 午休补眠', '10–30 分钟，别睡太久'),
    ('03 见光活动', '白天多晒太阳、到有光处'),
    ('04 饮食平衡', 'B 族维生素 + 蔬果'),
]
for i, (name, desc) in enumerate(STEPS):
    y = P(CY + 140 + i * 76)
    d.text((P(CX + 34), y), name, font=F(MSYHB, 23), fill=VIOLET if i % 2 == 0 else INDIGO, anchor='lm')
    d.text((P(CX + 34), y + P(30)), desc, font=F(MSYH, 19), fill=GRAY, anchor='lm')

d.line([(P(LX), P(640)), (P(W - 92), P(640))], fill=LINE, width=P(2))
d.text((P(LX), P(674)), '无忧睡眠 · 不靠药睡好觉', font=F(MSYH, 22), fill=LGRAY, anchor='lm')
d.text((P(W - 92), P(674)), 'shuimian.xyz', font=F(MSYH, 22), fill=LGRAY, anchor='rm')

out = img.resize((W, H), Image.LANCZOS)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
out.save(OUT, 'PNG', optimize=True)
print('已生成:', OUT, out.size, os.path.getsize(OUT), '字节')
