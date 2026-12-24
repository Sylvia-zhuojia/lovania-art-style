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

hero=Image.open(ROOT/'media/source/petal-tailor.png').convert('RGBA')
w,h=hero.size
shade=Image.new('RGBA',hero.size)
d=ImageDraw.Draw(shade)
for x in range(int(w*.43)):
    alpha=int(115*max(0,1-x/(w*.43)))
    d.line((x,0,x,h),fill=(22,22,43,alpha))
hero=Image.alpha_composite(hero,shade)
txt(hero,(76,74),'LOVANIA',28,'#F4EBDD')
txt(hero,(76,115),'ART STYLE / 绘画 SKILL',19,'#D8CEDD')
txt(hero,(69,333),'画出你的',83,'#F4EBDD',True)
txt(hero,(69,440),'奇妙世界',83,'#F4EBDD',True)
txt(hero,(76,799),'从一句想法，到一幅画。',25,'#E7DCE6')
txt(hero,(76,868),'独立美术学习项目 · AI 生成插画',17,'#CBBFD0')
hero.convert('RGB').save(OUT/'petal-tailor-cover.jpg',quality=95)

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

poster=Image.new('RGB',(1080,1500),'#252336')
txt(poster,(65,55),'LOVANIA / ART STYLE',25,'#D8CEDD')
txt(poster,(58,128),'画出你的奇妙世界',77,'#F4EBDD',True)
txt(poster,(65,241),'从一句想法，到一幅画。',29,'#D8CEDD')
source=Image.open(ROOT/'media/source/petal-tailor.png').convert('RGB')
source=source.crop((int(source.width*.33),0,source.width,source.height))
poster.paste(ImageOps.fit(source,(1080,910),method=Image.Resampling.LANCZOS),(0,326))
txt(poster,(65,1280),'AI 绘画 Skill · 场景 / 角色 / 道具',28,'#F4EBDD')
txt(poster,(65,1342),'github.com/Sylvia-zhuojia/lovania-art-style',24,'#D8CEDD')
txt(poster,(65,1423),'独立美术学习项目 · AI 生成插画',20,'#BCAECA')
save(poster,'petal-tailor-poster.jpg')
for name,_,_ in items:
    src=Image.open(ROOT/'examples'/f'{name}.png').convert('RGB')
    src.thumbnail((1200,800),Image.Resampling.LANCZOS)
    save(src,f'{name}.jpg')
for name,_,_ in items:
    with Image.open(ROOT/'examples'/f'{name}.png') as im:
        print(name, im.size)
print('Built 2 promotional graphics, 1 study gallery and 4 previews in media/')
