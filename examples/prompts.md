# 生成示例与完整提示词

以下保留两次测试提交的英文文本。两次均为纯文本生成，没有输入原站图片。使用 GPT Image 2、medium 质量，经 CC Switch direct-provider CLI 调用。请求尺寸为 `1536x1024`；生成具有随机性，结果以实际输出文件为准。

## 1. 记忆海洋

输出：[memory-ocean.png](memory-ocean.png)

```text
Use case: illustration-story. Asset type: original narrative key art. Create an original wide storybook scene in the visual art language distilled from Lovania: a tiny long-eared child traveler in a dark navy cloak stands on a floating lily-pad of glassy water, holding a small irregular warm-yellow star companion, while an enormous translucent jellyfish-cloud and a slow ribbon of memory-water arc across the sky. The character must be small in the environment, seen mostly from behind, with a quiet tender feeling and strong negative space. Medium: layered watercolor and gouache over visible cold-press paper, granulating pigment, dry-brush edges, colored-pencil contour, rubbed-out highlights, hand-painted matte surface, soft paper tooth. Palette: deep ink navy and charcoal underpainting, milky aqua and desaturated teal light, mist white, one warm star-yellow accent, tiny touches of peach and lilac. Lighting: diffuse inner glow, soft pearl rim light, watery caustics, atmospheric haze, sparse bioluminescent flecks and bubbles. Composition: cinematic wide establishing shot, low horizon, sweeping organic diagonal from upper left to lower right, soft foreground blur, focal glow behind the traveler. Original setting and characters only. No text, no logo, no interface, no watermark. Avoid photorealism, anime cel shading, glossy 3D, plastic surfaces, vector-clean geometry, hard neon gradients, metallic armor, realistic anatomy, detailed anime eyes, generic epic fantasy poster.
```

## 2. 角色与道具设定页

输出：[character-props.png](character-props.png)

```text
Use case: stylized-concept. Asset type: original hand-drawn concept page. Create an original character and prop development sheet for a gentle memory-world game: a small round fin-eared water creature, shown front, side, back, and three tiny expressions, plus a teacup-shaped floating home, a star lantern, and three leaf-like trees. Arrange everything on warm off-white cold-press paper with generous margins and a quiet notebook composition. Medium: graphite and colored-pencil contour, translucent watercolor and gouache fills, pigment pooling, dry brush, imperfect hand-drawn outlines, erased construction marks, tiny handwritten-like marks that are not readable text. Palette: butter cream, faded aqua, moss green, peach, muted lilac, charcoal ink, small warm yellow star accents. The characters should be chibi, soft, matte, simple dark eyes, minimal face, one memorable fin-ear silhouette. The page should look like a real illustrator's working sheet, tactile and handmade, with no polished vector geometry. No logos, no readable text, no watermark, no UI. Avoid photorealism, anime cel shading, glossy 3D, hard black outlines, perfect symmetry, plastic toy rendering, neon colors, realistic anatomy, generic fantasy armor.
```

## 调整时从哪里开始

选定媒介后，优先修改具体主体、画面焦点和构图。环境图可以先换地点或时间，设定页可以先换角色轮廓或道具用途。一次只改一个关键因素，更容易分辨画面变化的来源。

两条提示词分别服务于环境叙事与设定页。角色三视图需要足够大的主体、清楚的结构与较平的光线，不宜机械套用环境图的“小角色、大留白”要求。
