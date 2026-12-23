# 从一句想法到第一张画

[返回首页](../README.md) · [选一个创作配方](RECIPES.md)

这个 Skill 负责组织美术要求：选方向、定造型、写媒介与色光、检查结果。实际生成图片由你配置的图像工具完成。仓库示例使用 GPT Image 2，经 CC Switch direct-provider CLI 调用；其他工具也能使用这些文字指引，但效果与可用功能会有差异。

## 1. 安装 Skill

### macOS / Linux

需要 Git。在终端运行：

```bash
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Sylvia-zhuojia/lovania-art-style.git \
  "$HOME/.agents/skills/lovania-art-style"
```

### Windows PowerShell

```powershell
$skillsDir = Join-Path $HOME ".agents/skills"
New-Item -ItemType Directory -Force -Path $skillsDir | Out-Null
git clone https://github.com/Sylvia-zhuojia/lovania-art-style.git (Join-Path $skillsDir "lovania-art-style")
```

如果已经存在同名目录，不要直接覆盖；先确认是否有自己的修改。用 Git 安装的副本可以在目录中运行 `git pull --ff-only` 更新，遇到本地改动冲突时先处理改动。

### 不想用命令行

1. 在 [GitHub 仓库](https://github.com/Sylvia-zhuojia/lovania-art-style) 点击 **Code → Download ZIP**。
2. 解压，将目录名改为 `lovania-art-style`。
3. 移到用户目录中的 `.agents/skills/`。macOS 可在 Finder 的「前往文件夹」输入 `~/.agents/skills`；不存在时先创建。
4. 确认最终是 `.agents/skills/lovania-art-style/SKILL.md`，不要多嵌套一层解压目录。

也可以把目录放到某个项目的 `.agents/skills/lovania-art-style/`，只为该项目提供 Skill。

以上位置依据 [Codex 官方 Skills 文档](https://developers.openai.com/codex/skills)。Codex 通常会自动发现变化；列表里没有时重启会话或应用。旧环境可能使用其他路径，以客户端文档为准。

## 2. 确认已经加载

在支持 `$` 提及的 Codex CLI / IDE 中输入 `$lovania-art-style`，或使用 `/skills` 查看。在提供技能选择器的客户端中选择本 Skill。也可以直接发送：

```text
请使用 lovania-art-style，先读取 SKILL.md 和 references/art-direction.md，
告诉我它有哪些美术方向；暂时只列出方向，不生成图片。
```

预期会看到记忆海洋、温暖立体绘本、手绘设定页、墨色神话夜景四个方向。如果 Agent 找不到文件，检查安装层级和当前客户端支持的路径。

## 3. 写出需求

最有用的五项信息是：**画什么、选哪条方向、用在哪里、画幅、哪些特征必须保留**。

| 信息 | 示例 |
| --- | --- |
| 主体与动作 | 戴叶帽的小园丁正在树洞厨房泡茶 |
| 美术方向 | 温暖立体绘本 |
| 用途 | 一张室内场景概念图 |
| 画幅 | 横向，完整展示圆窗与炉灶 |
| 必须保留 | 苔绿炉灶、黄色茶壶、窗外雨后花园 |

把它们组合起来，就可以直接发给 Agent：

```text
使用 lovania-art-style 的温暖立体绘本方向，
生成一张横向室内场景概念图：戴叶帽的小园丁在树洞厨房泡茶。
必须保留苔绿炉灶、黄色茶壶、圆窗和窗外的雨后花园。
使用奶油色、桃色与苔绿，水彩底层配不透明水粉色块，边缘有干刷痕迹。
请读取参考文档，整理最终提示词，调用已配置的图像工具生成，
检查图中的笔触、配色与空间关系，并交付图片与提示词。
```

下面是本项目厨房题材的实际输出；生成时的精确英文输入见 [cozy-kitchen.txt](../examples/inputs/cozy-kitchen.txt)。上面的中文需求是入门写法，不是该次 API 的逐字输入。

[![植物学家的雨后厨房](../media/cozy-kitchen.jpg)](../examples/cozy-kitchen.png)

## 4. 看图与修改

先判断画面是否服务于用途，再检查风格。一次只改一个主要问题，有利于观察变化。

| 看到的问题 | 可以这样继续说 |
| --- | --- |
| 表面像光滑塑料 | “保留构图，减少高光与平滑渐变，增加水粉色块、纸面颗粒和干刷边缘。” |
| 整张图太灰，没有焦点 | “保留冷色环境，只在主角手里的灯上增加暖光，拉开焦点附近的明暗。” |
| 小屋也被画成蓝色夜景 | “这是温暖立体绘本方向，改用奶油、桃色和苔绿，以窗外柔光照亮室内。” |
| 三视图大小与衣服不一致 | “保持相同头身比和衣服结构，让正侧背并排、脚底对齐；先删掉装饰，只校正视图。” |
| 角色图里主角太小 | “这是角色设定页，让角色占据画面的主要区域，使用平光，清楚展示轮廓。” |
| 场景细节太多 | “保留主角和一个叙事道具，减少背景小物，扩大安静留白。” |

图像工具支持编辑时，要求它基于已生成的图片编辑；不支持时只能重新生成，主体与构图可能变化。Skill 本身不能保证跨图角色完全一致。

## 5. 保存可复用的结果

建议每次保留成图、最终提示词、使用的模型与参数、简短检查结果。后续改同一角色时，把已选定的图片作为参考输入（如工具支持），并重申不能改变的轮廓、服装和颜色。

想做系列作品，可以先定一页角色设定与三到五个关键色，再展开场景。多视图、连续故事和产品级资产都需要额外的一致性校正。

## 只要提示词，或使用其他工具

不需要安装，也可以阅读 [美术指引](../references/art-direction.md)，直接复制 [四张样例的完整输入](../examples/prompts.md) 到自己的图像工具。也可以让 Agent：

```text
阅读 lovania-art-style，为“森林邮差的四件旅行用品”写一个完整生图提示词。
只输出美术方案、提示词和检查要点，不调用图像工具。
```

图像工具只提供单个提示词输入框时，把需要避免的效果写在末尾即可；不用强行寻找单独的“负面提示词”字段。

## 常见问题

**安装之后为什么只得到文字？**

Skill 不是生图服务。检查当前会话是否有可调用的图像工具，并在请求中明确“生成图片”。没有工具时先拿到提示词，再粘贴到自己的工具。

**需要 CC Switch 吗？**

阅读、写提示词和安装这个美术 Skill 不需要。仓库的四幅示例通过 CC Switch direct-provider CLI 生成；它是示例作者使用的工具，需要独立配置，不随本仓库安装。

**为什么没有和示例一模一样？**

模型、参数、编辑参考与随机性都会影响输出。示例提供可检查的结果和精确文本输入，不承诺逐像素复现。先比较媒介、色光和轮廓是否接近目标，再局部调整。

**能直接用于游戏或印刷吗？**

它适合概念探索。上线前需要检查结构、一致性、分辨率、透明背景和具体使用条件。这里的设定页不是已验证可直接建模的生产图，宣传图也不是印刷文件。
