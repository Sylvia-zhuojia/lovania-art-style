# 宣传图与分享文案

[返回首页](../README.md) · [使用教程](USAGE.md)

## 主宣传语

**画出你的奇妙世界。**

副标题：一套可复用的 AI 绘画 Skill，陪你画场景、造角色、设计生活里的小物。

备用标题：

- 给想象一个手绘的世界。
- 从一间树洞厨房，到一片发光的海。
- 下一位小旅人，由你来创造。

## 宣传图下载

| 图片 | 尺寸 | 推荐使用 |
| --- | --- | --- |
| [横版主图](../media/petal-tailor-cover.jpg) | 1672 × 941 | 仓库首页、文章头图、横版分享 |
| [竖版分享海报](../media/petal-tailor-poster.jpg) | 1080 × 1500 | 社交平台图文、竖版分享 |

![竖版分享海报](../media/petal-tailor-poster.jpg)

两张宣传图使用为本项目单独生成的「花瓣裁缝」插画：小老鼠裁缝在巨大的鸢尾花瓣下，用金色丝线缝补裂口。文字另行排版。生成时没有输入游戏图片，提示词也未要求复现任何游戏或角色。查看 [插画原文件](../media/source/petal-tailor.png) 与 [完整生成提示词](../media/source/petal-tailor-prompt.txt)。

研究案例另见首页作品总览，宣传海报不再使用「旅人与水母云」画面。

## GitHub 简介

从 Lovania 公开美术中提炼的 AI 绘画 Skill：画环境、造角色、设计道具。四条美术方向、四张实测作品、完整提示词与安装教程。

## 短版分享

画出你的奇妙世界。

我把喜欢的 Lovania 美术拆成了一份 AI 绘画 Skill：透明水母云下的小旅人、植物学家的树洞厨房、角色与道具设定页、墨色夜景里的巨大生物，都可以从这里找到创作方向。

放了 4 张实际生成作品、完整提示词和从安装到改图的教程。给它一个你想画的世界，试着画出第一张。

https://github.com/Sylvia-zhuojia/lovania-art-style

配图建议：新版花瓣裁缝竖版海报。

## 长版分享

我想画一间长在树里的厨房。

窗外刚下过雨，炉子上有一把黄色茶壶，一个戴叶帽的小园丁正在泡茶。画面要能看见纸的纹理，也要让人觉得，坐在这里喝杯茶应该很舒服。

这个画面已经做出来了，放在 Lovania Art Style 仓库里。

因为喜欢 Lovania 的公开美术，我把里面的角色轮廓、手绘笔触、配色、光线和场景构图整理成了一份 AI 绘画 Skill。现在有四个方向可以选：

- 记忆海洋：画透光的水面、漂浮的云和旅途里的微光。
- 温暖立体绘本：画小屋、花园、厨房和有生活气息的家具。
- 手绘设定页：探索原创角色、表情、服装和旅行道具。
- 墨色神话夜景：用大剪影、干刷和一盏小灯画出神秘感。

仓库里有四张实际生成作品，每张都附完整输入。教程从安装写到调用，再到“太光滑怎么办”“三视图不一致怎么改”。你也可以不安装，直接拿提示词到自己的图像工具里试。

这是一个独立的美术学习项目，仍有需要继续打磨的地方。希望它能帮你把脑海里那个小世界，画成第一张可以看见的作品。

https://github.com/Sylvia-zhuojia/lovania-art-style

配图建议：新版花瓣裁缝横版主图或竖版海报。

## English

**Give your imagination a hand-painted world.**

Lovania Art Style is an independent AI art skill built from a study of Lovania’s public artwork. Turn an idea into a concrete brief for a storybook environment, an original character, a prop sheet, or an atmospheric night scene.

Explore four art directions through four actual generated examples, complete prompts, installation instructions, and practical iteration recipes. Bring a tree-house kitchen, a floating post office, or your next little traveler to life with your configured image tool.

https://github.com/Sylvia-zhuojia/lovania-art-style

## 重新排版宣传图

图片由 [scripts/build_promo.py](../scripts/build_promo.py) 使用 Pillow 合成，不需要再次调用图像 API。安装 Pillow 后，在仓库根目录运行：

```bash
python3 -m pip install Pillow
python3 scripts/build_promo.py
```

默认读取 macOS 的宋体与黑体。其他系统需传入可用的中文字体文件，例如：

```bash
python3 scripts/build_promo.py \
  --serif /path/to/chinese-serif.ttf --serif-index 0 \
  --sans /path/to/chinese-sans.ttf --sans-index 0
```

脚本会重新生成 `media/` 中两张宣传图、研究案例总览及四张压缩预览。不同字体会改变字宽，重新生成后需查看排版。仓库不分发系统字体。

本文案可直接复制使用；没有代替你向社交平台发布。生成图片的使用说明见 [SOURCES.md](SOURCES.md#使用范围)。
