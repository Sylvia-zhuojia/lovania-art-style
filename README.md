![Lovania Art Style：把想象，画成一本绘本。](media/paper-garden-cover.jpg)

# Lovania Art Style

**给想象一个手绘的世界。** 从 Lovania 公开美术中学习造型、笔触、配色与光线，整理成可复用的 AI 绘画 Skill，帮助你创作自己的场景、角色和道具。

[快速开始](#快速开始) · [完整使用教程](docs/USAGE.md) · [创作配方](docs/RECIPES.md) · [原始提示词](examples/prompts.md) · [宣传图与文案](docs/SHARE.md)

## 用这个 Skill，能做出什么？

一位收集星光的小旅人，一间长在树里的厨房，一套属于原创角色的旅行用具。你给出想法，Skill 帮你把想法展开成**造型、媒介、色光和构图明确的画图要求**，再配合图像工具生成与检查。

![四条美术方向与四张实际生成示例](media/gallery.jpg)

*上图四幅作品均由本项目提示词实际生成；可查看原图与完整输入。它们是创作探索，不是官方原画，也不表示精确复现原作。*

| 想做什么 | 选择的方向 | 这次实际画出来的作品 | 还可以尝试 |
| --- | --- | --- | --- |
| **环境插画 / 故事主视觉** | 记忆海洋：透光色层、漂浮形体、冷暖微光 | [旅人与水母云](examples/memory-ocean.png) | 漂浮邮局、云海车站、旅途封面 |
| **室内 / 小屋 / 花园概念** | 温暖立体绘本：奶油桃色、圆润家具、生活小物 | [植物学家的雨后厨房](examples/cozy-kitchen.png) | 树洞书店、温室茶馆、小动物卧室 |
| **角色 / 道具设定页** | 手绘设定页：浅色纸面、铅笔线、水彩铺色 | [鳍耳小生物与道具](examples/character-props.png) | 原创角色三视图、表情探索、旅行装备 |
| **神秘生物 / 夜景主视觉** | 墨色神话夜景：大剪影、干刷、微小暖光 | [墨鲸与提灯旅人](examples/ink-whale.png) | 森林守护者、夜航故事、情绪插画 |

右侧选题是可尝试的创作方向，尚未逐一生成验证。头像、壁纸、绘本封面等用途也可基于这些方向扩展；需要重新指定画幅、主体大小与留白，具体配方见 [创作配方](docs/RECIPES.md)。

## 它把哪些美术细节写进了 Skill？

- **角色有记忆点**：用鳍耳、叶帽、尾巴等轮廓特征建立识别度，配合简洁表情与柔软比例。
- **表面有手绘感**：水彩薄层、不透明水粉色块、干刷边缘、铅笔线和颜料沉积分别怎么写。
- **颜色有主次**：海洋方向用冷色与局部暖光；小屋方向用奶油、桃色和苔绿；设定页保留浅纸底。
- **构图服务于用途**：环境图强调尺度与情绪，设定页强调结构可读性，封面则留出标题区域。
- **出图之后还能继续改**：检查笔触、轮廓、色光与视图一致性，针对问题调整下一张。

完整分析、色板建议和提示词模板在 [美术方向文档](references/art-direction.md)。

## 快速开始

**需要：支持 Skills 的 Codex，以及已配置的图像生成工具。** 本仓库提供创作指引，不包含图像服务或 API 额度。只想写提示词时，可以不配置生图工具。

### 1. 安装

macOS / Linux 已安装 Git 的情况下，运行：

```bash
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Sylvia-zhuojia/lovania-art-style.git \
  "$HOME/.agents/skills/lovania-art-style"
```

已有同名目录时先检查自己的版本。Windows、无命令行安装和项目内安装见 [完整教程](docs/USAGE.md)。

### 2. 给它一个想法

在 Codex 中选择 `lovania-art-style`，或直接发送：

```text
使用 lovania-art-style，画一间植物学家的雨后厨房。
选温暖立体绘本方向：树洞小屋、圆窗、苔绿炉灶、旧茶壶，
一个戴叶帽的小园丁正在泡茶，窗外是刚下过雨的花园。
做一张横向场景插画，保留水粉笔触和纸面质感。
请先读取 Skill 的美术指引，再调用已配置的图像工具生成，
看图检查后给我图片和最终提示词。
```

### 3. 看图，再改一件事

```text
保留这张图的角色、家具位置与暖色调。
下一版只加强手绘感：减少光滑渐变，让水粉色块和干刷边缘更明显。
如果工具支持编辑，请基于当前图片修改。
```

不知道如何选方向？从 [四个可直接复制的创作配方](docs/RECIPES.md) 开始。想用其他图像工具？复制 [完整示例提示词](examples/prompts.md)，替换主体即可。

## 一个想法，怎样变成画面？

**你的想法** → “我想要一个替森林送信的小邮差。”

**Skill 展开** → 手绘设定页；叶形兜帽作为轮廓识别点；奶油、苔绿与桃色；铅笔轮廓加水彩；正侧背视图、邮包与雨靴分别排布。

**你可以要求的交付** → 一页原创角色探索图 + 最终提示词 + 一致性检查。三视图属于概念探索，投入建模或动画前还需校正结构。

## 分享这个小世界

主宣传语：**把想象，画成一本绘本。**

下载 [横版主图](media/paper-garden-cover.jpg) · [竖版分享海报](media/paper-garden-poster.jpg)。[分享文案](docs/SHARE.md) 已备好短版、长版和英文版，可搭配图片使用。

<details>
<summary>查看竖版分享海报</summary>

<img src="media/paper-garden-poster.jpg" alt="Lovania Art Style 竖版宣传海报" width="540">

</details>

## 仓库导航

| 文件 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | Agent 入口、创作流程与检查要求 |
| [references/art-direction.md](references/art-direction.md) | 四方向分析、媒介、色板与模板 |
| [docs/USAGE.md](docs/USAGE.md) | 安装、调用、出图、修改与常见问题 |
| [docs/RECIPES.md](docs/RECIPES.md) | 场景、角色、道具、夜景及画幅扩展配方 |
| [examples/prompts.md](examples/prompts.md) | 四幅实际作品的完整文本输入 |
| [docs/SHARE.md](docs/SHARE.md) | 宣传语、下载图片与分享文案 |
| [docs/SOURCES.md](docs/SOURCES.md) | 来源、生成记录、验证范围与素材说明 |
| [scripts/build_promo.py](scripts/build_promo.py) | 用实际示例重新排版宣传图 |

## 来源与验证范围

基于 2026-11-28 对 [Lovania 官网](https://lovania.moonton.com/) 公开图像的观察，研究资料为 42 个 JPG 文件，含重复、裁切和非美术内容；不代表 42 张独立原画或游戏全部美术。

目前有 **4 张实际生成示例**，覆盖四条方向，使用 `gpt-image-2`、medium 质量，经 CC Switch direct-provider CLI 生成。已逐张查看；没有多模型、多轮稳定性或客观相似度测试。水彩环境图比部分原作更柔和，设定页也需要进一步校正一致性。完整记录见 [来源与素材说明](docs/SOURCES.md)。

独立、非官方的美术学习项目，与 Lovania 或沐瞳无隶属关系。官方素材只记录来源，不作为下载素材包发布。原创文字指引与提示词采用 [MIT 许可](LICENSE)；AI 图片另见 [素材说明](docs/SOURCES.md#使用范围)。
