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

hero=art('memory-ocean',(1800,1000)).convert('RGBA')
shade=Image.new('RGBA',hero.size)
d=ImageDraw.Draw(shade)
for x in range(1800):
    alpha=int(242*max(0,1-x/1450)**1.15)
    d.line((x,0,x,1000), fill=(12,30,43,alpha))
hero=Image.alpha_composite(hero,shade)
txt(hero,(95,88),'LOVANIA  /  ART STYLE',29,gold)
txt(hero,(88,230),'把想象，',104,cream,True)
txt(hero,(88,362),'画成一本绘本。',104,cream,True)
ImageDraw.Draw(hero).line((98,545,174,545), fill=gold,width=3)
txt(hero,(96,584),'一套可复用的 AI 绘画 Skill',36,cream)
txt(hero,(96,647),'环境插画  ·  角色设定  ·  道具设计',29,'#cddedc')
txt(hero,(96,855),'4 条美术方向   /   4 张实测作品   /   完整提示词',25,cream)
txt(hero,(96,918),'INDEPENDENT ART STUDY  ·  AI-GENERATED EXAMPLE',19,'#a7bcbf')
save(hero,'hero.jpg')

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
txt(poster,(57,41),'LOVANIA  /  ART STYLE',24,navy)
txt(poster,(51,101),'给想象一个',74,navy,True)
txt(poster,(51,194),'手绘的世界。',74,navy,True)
txt(poster,(57,304),'AI 绘画 Skill · 从美术观察到自己的作品',27,muted)
poster.paste(art('memory-ocean',(1080,562)),(0,369))
poster.paste(art('cozy-kitchen',(478,269)),(57,958))
poster.paste(art('character-props',(478,269),True),(545,958))
txt(poster,(57,1248),'画场景。造角色。设计生活里的小物。',31,navy,True)
txt(poster,(57,1301),'四条方向 + 完整提示词 + 安装与改图教程',25,muted)
ImageDraw.Draw(poster).line((57,1362,1023,1362),fill='#c8cbbb',width=2)
txt(poster,(57,1386),'github.com/Sylvia-zhuojia/lovania-art-style',24,navy)
txt(poster,(57,1435),'独立美术学习项目 · 画面为 AI 生成示例',20,muted)
save(poster,'social-poster.jpg')
for name,_,_ in items:
    src=Image.open(ROOT/'examples'/f'{name}.png').convert('RGB')
    src.thumbnail((1200,800),Image.Resampling.LANCZOS)
    save(src,f'{name}.jpg')
for name,_,_ in items:
    with Image.open(ROOT/'examples'/f'{name}.png') as im:
        print(name, im.size)
print('Built 3 promotional graphics and 4 previews in media/')
