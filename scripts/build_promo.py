"""Compose promotional artwork from the repository's generated examples.
Requires Python 3 + Pillow. macOS fonts are detected; pass font paths elsewhere.
"""
from pathlib import Path
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--serif', default='/System/Library/Fonts/Supplemental/Songti.ttc')
p.add_argument('--sans', default='/System/Library/Fonts/STHeiti Medium.ttc')
p.add_argument('--serif-index', type=int, default=1)
p.add_argument('--sans-index', type=int, default=1)
a = p.parse_args()
for path in (a.serif, a.sans):
    if not Path(path).is_file():
        p.error('Supply available Chinese fonts with --serif and --sans; use index 0 for standalone TTF/OTF files.')
OUT = ROOT / 'media'
OUT.mkdir(exist_ok=True)
cream = '#f5efdf'
navy = '#142d3b'
muted = '#6e7b79'
gold = '#efd79b'
def font(size, serif=False):
    return ImageFont.truetype(a.serif if serif else a.sans, size, index=a.serif_index if serif else a.sans_index)
def txt(im, xy, text, size, fill=navy, serif=False):
    ImageDraw.Draw(im).text(xy, text, font=font(size, serif), fill=fill)
def art(name, size, contain=False):
    src=Image.open(ROOT/'examples'/f'{name}.png').convert('RGB')
    return ImageOps.pad(src, size, color=cream) if contain else ImageOps.fit(src,size,method=Image.Resampling.LANCZOS)
def save(im, name):
    im.convert('RGB').save(OUT/name, quality=92, optimize=True)

def promo_art(size, crop=False):
    src=Image.open(ROOT/'media/source/paper-garden.png').convert('RGB')
    if crop:
        src=src.crop((int(src.width*.42),0,src.width,src.height))
    return ImageOps.fit(src,size,method=Image.Resampling.LANCZOS)

hero=promo_art((1800,1000))
# Keep text over a quiet paper field while retaining the original painted texture.
veil=Image.new('RGBA',hero.size)
d=ImageDraw.Draw(veil)
for x in range(960):
    alpha=int(175*max(0,1-x/960))
    d.line((x,0,x,1000),fill=(247,241,226,alpha))
hero=Image.alpha_composite(hero.convert('RGBA'),veil)
txt(hero,(86,74),'LOVANIA ART STYLE  /  INDEPENDENT STUDY',23,navy)
txt(hero,(80,219),'把想象，',95,navy,True)
txt(hero,(80,341),'画成一本绘本。',95,navy,True)
ImageDraw.Draw(hero).line((88,507,164,507),fill='#b76743',width=4)
txt(hero,(87,548),'一套可复用的 AI 绘画 Skill',32,navy)
txt(hero,(87,606),'环境插画 · 角色设定 · 道具设计',26,muted)
txt(hero,(87,852),'从一句想法开始，画出自己的作品。',27,navy)
txt(hero,(87,916),'独立美术学习项目  /  AI 生成宣传插画',21,muted)
save(hero,'paper-garden-cover.jpg')

gallery=Image.new('RGB',(1800,1370),cream)
txt(gallery,(66,47),'从一个想法，到四种画面。',65,navy,True)
txt(gallery,(68,137),'四张实际生成示例 · 每张都附完整输入，可替换主体继续创作',27,muted)
items=[('memory-ocean','01 / 记忆海洋','旅人与水母云 · 叙事插画'),('cozy-kitchen','02 / 温暖立体绘本','雨后厨房 · 场景概念'),('character-props','03 / 手绘设定页','小生物与旅行道具 · 角色开发'),('ink-whale','04 / 墨色神话夜景','墨鲸与提灯旅人 · 情绪主视觉')]
for i,(name,title,caption) in enumerate(items):
    x=66+(i%2)*852;y=220+(i//2)*551
    gallery.paste(art(name,(816,448),name=='character-props'),(x,y))
    txt(gallery,(x,y+462),title,31,navy,True)
    txt(gallery,(x,y+504),caption,23,muted)
txt(gallery,(66,1322),'GPT IMAGE 2  /  本项目的生成探索，不是官方原画',22,muted)
save(gallery,'gallery.jpg')

poster=Image.new('RGB',(1080,1500),cream)
txt(poster,(57,48),'LOVANIA ART STYLE / INDEPENDENT STUDY',22,navy)
txt(poster,(51,125),'让你的想法，',76,navy,True)
txt(poster,(51,221),'在纸上生长。',76,navy,True)
txt(poster,(57,333),'AI 绘画 Skill · 场景 / 角色 / 道具',27,muted)
poster.paste(promo_art((1080,760),crop=True),(0,411))
txt(poster,(57,1204),'给一个想法。选一种画法。开始创作。',30,navy,True)
txt(poster,(57,1262),'美术指引 + 提示词 + 安装与改图教程',25,muted)
ImageDraw.Draw(poster).line((57,1336,1023,1336),fill='#c8cbbb',width=2)
txt(poster,(57,1369),'github.com/Sylvia-zhuojia/lovania-art-style',24,navy)
txt(poster,(57,1425),'独立美术学习项目 / AI 生成宣传插画',20,muted)
save(poster,'paper-garden-poster.jpg')
for name,_,_ in items:
    src=Image.open(ROOT/'examples'/f'{name}.png').convert('RGB')
    src.thumbnail((1200,800),Image.Resampling.LANCZOS)
    save(src,f'{name}.jpg')
for name,_,_ in items:
    with Image.open(ROOT/'examples'/f'{name}.png') as im:
        print(name, im.size)
print('Built 2 promotional graphics, 1 study gallery and 4 previews in media/')
