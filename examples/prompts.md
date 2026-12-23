# 生成示例与完整提示词

以下保留四次测试提交的英文文本。四次均为纯文本生成，没有输入原站图片。使用 GPT Image 2、medium 质量，经 CC Switch direct-provider CLI 调用。请求尺寸为 `1536x1024`；生成具有随机性，结果以实际输出文件为准。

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

## 3. 温暖立体绘本：植物学家的雨后厨房

输出：[cozy-kitchen.png](cozy-kitchen.png) · [原始输入文本](inputs/cozy-kitchen.txt)

```text
Use case: illustration-story.
Asset type: original warm storybook environment concept, landscape, full bleed, no typography.
Apply the cozy-diorama mode of the Lovania Art Style skill: rounded chunky objects, an inhabited gentle world, painted material instead of a polished game render.
Scene: a tiny botanist's kitchen grown into the hollow of a living pear tree, after a spring rain. An oval window shows a pale rainy garden. A moss-green enamel stove, a butter-yellow kettle, mismatched ceramic bowls, drying herbs, a wooden stool and a tiny breakfast occupy a believable lived-in space. A small original pear-leaf-hooded gardener with a charcoal bob and simple small eyes is stirring tea, comfortably inside the scene. One cream-colored sleeping moth-cat curls under the stool. Quiet everyday storytelling, not a catalog of props.
Composition: child-height wide view, a single organic tree arch encloses the room, asymmetrical furniture arrangement; warm stove left, oval window right, figure about one fifth of image height. A curved floor and floorboards guide the gaze. Leave some simple open painted surfaces.
Medium: painterly gouache with translucent watercolor underpainting, visible broad opaque brush shapes, dry-brush strokes, thin irregular colored-pencil contours on selected edges, limited localized paper tooth. Avoid uniform grain overlay. Distinct opaque and transparent passages, not everything washed out. Softly imperfect geometry, hand-painted illustrative volume.
Palette: butter cream, fresh moss green, muted peach, warm terracotta, pale blue rainy window, small lemon-yellow highlights. Use coherent colored shadow shapes and reserved crisp details around the kettle and face. Gently luminous diffuse daylight plus a small warm stove glow, not excessive bloom.
Original scene and characters. No logo, no title, no readable writing, no UI, no border, no watermark. Avoid photorealism, shiny plastic, vector symmetry, cel-shaded anime, hyperdetailed anime eyes, generic medieval fantasy, sepia parchment, overly dense ornament, photographic bokeh.
```

## 4. 墨色神话夜景：墨鲸与提灯旅人

输出：[ink-whale.png](ink-whale.png) · [原始输入文本](inputs/ink-whale.txt)

```text
Use case: stylized-concept.
Asset type: original ink-mythic night environment concept art, landscape, full bleed, no typography.
Apply the ink-mythic night mode of the Lovania Art Style skill: large brushy mythic silhouettes, tiny tender traveler, dark-negative-space composition, painted marks with one small warm focal light.
Scene: under a moonless sky a vast ink-whale made of dissolving navy brush strokes, curling water and a few translucent milky aqua fins glides over a shallow sea. A tiny original hooded boat-mender standing in a wooden nutshell boat holds one warm star-shaped lantern. The whale bends gently toward that light; the feeling is protective, mysterious and quiet, never aggressive. One softly luminous eye, asymmetrical broad silhouette. No teeth, no weapons.
Composition: whale sweeps from upper right toward lower left, dominating about half the canvas; the traveler is under one tenth of canvas height at lower left. Deep breathing room in the sky. A few flat distant wave shapes, reflection narrowly around the lantern. No symmetric centered portal or giant moon.
Medium: expressive charcoal and ink underdrawing, opaque indigo gouache slabs, watery transparent teal passages, dry black bristles, broken chalk-white scratches on selected edges, erasures and sparse flecks of paint. Mix sharp broken brush edges at the head with dissolved edges at the tail; preserve broad shapes, not microtexture everywhere. Local pearl iridescence and thin painted light, not airbrushed glossy 3D.
Palette: near-black indigo and muted blue-gray cover most of the painting; milky teal and off-white fins and one small mustard-yellow lantern. Strong values and restrained highlights. Texture should come from brush direction, not a uniform paper filter.
Original creatures and setting. No text, logos, borders, UI or watermark. Avoid photorealism, plastic shine, vector outlines, anime cel shading, neon cyberpunk, generic epic fantasy battle poster, ubiquitous sparkles, warm beige wash, overly detailed face, photographic depth of field.
```

## 调整时从哪里开始

选定媒介后，优先修改具体主体、画面焦点和构图。环境图可以先换地点或时间，设定页可以先换角色轮廓或道具用途。一次只改一个关键因素，更容易分辨画面变化的来源。

四条提示词分别服务于环境叙事、设定页、生活场景和夜景。角色三视图需要足够大的主体、清楚的结构与较平的光线，不宜机械套用环境图的“小角色、大留白”要求。
