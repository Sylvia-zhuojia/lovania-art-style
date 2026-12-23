---
name: lovania-art-style
description: Distill and apply Lovania's illustration language for original game art, concept sheets, characters, environments, props, and storybook scenes. Use when the user asks for Lovania-like painting, worldbuilding visuals, character art, or an art-style analysis; do not use for webpage UI styling alone.
---

# Lovania visual art style

This skill captures the art direction of the live Lovania project as observed on 2026-11-28. It is about the images, drawings, characters, environments, materials, and lighting. It is not a web-layout recipe. Read [references/art-direction.md](references/art-direction.md) before writing a prompt or designing an asset.

## Core direction

Make an original scene that feels like a page from a tactile memory storybook: a small, endearing character inside a much larger, strange and tender world. Use hand-painted watercolor/gouache washes, dry-brush grain, pencil or ink marks, translucent paper tooth, and soft luminous atmosphere. Let the image carry the emotion; copy or interface elements should be absent unless explicitly requested.

For luminous memory scenes, the signature contrast is **deep ink-blue night + milky aqua/teal light + one warm star-yellow accent**. Cozy scenes favor peach, butter-cream, moss, and warm wood; concept sheets favor a light paper ground and legible contours. Environmental subjects can be small in frame among sweeping organic forms and quiet horizons. Character sheets and close-ups need larger, readable subjects.

## Workflow

1. Identify the deliverable: environment, character, prop sheet, concept sheet, or narrative key art.
2. Choose one of the art modes in the reference: luminous memory, cozy diorama, hand-drawn concept page, or ink-mythic night. Keep one mode dominant and use the others only as a supporting layer.
3. Specify the subject and emotional beat before describing decoration. Preserve asymmetry and negative space.
4. Describe medium and surface explicitly: layered watercolor/gouache, granulating washes, dry brush, colored-pencil contour, rough paper, soft bloom, imperfect edges.
5. Add the palette and lighting relationship, then the composition and camera distance.
6. Add the negative prompt. Reject cel-shaded anime, glossy 3D, photorealism, vector-clean shapes, hard gradients, plastic surfaces, generic fantasy armor, and UI text.
7. Generate an original sample when validating the style. Inspect it at full size, compare it with the source art catalog, and make one targeted retry if it lacks the painted surface or the selected mode’s palette, scale, and lighting.

## Non-negotiables

- Use expressive, organic silhouettes with one memorable feature: long ears, a star crown, a fin, a tail, a hood, or a soft creature body.
- Keep faces simple and readable: small dark eyes, tiny mouth, minimal facial rendering, rounded cheeks, and a gentle silhouette.
- Prefer soft indirect light, haze, caustic shimmer, rim light, and bioluminescent flecks over sharp studio lighting.
- Make every hard edge earn its place. Most edges should dissolve into washes, bloom, paper, mist, or overlapping brush marks.
- Preserve the feeling of a handmade artifact. The image should show controlled imperfections, not a sterile digital finish.
- Keep any logo, title, or recognizable original character out of generated art unless the user explicitly asks for a transformation of supplied material.

## Output check

Before delivery, inspect the generated image against the selected mode and intended deliverable. Check handmade surfaces, readable organic silhouettes, purposeful composition, and a coherent palette. For luminous memory scenes, check translucent color layers and a restrained warm focal light; for cozy scenes, check warm painted forms and believable living spaces; for concept pages, check large readable subjects, aligned views, and structural consistency; for ink-mythic night, check expressive dark masses and a clear light focal point. Do not impose small characters or dark blue palettes on every deliverable. If two relevant checks fail, revise the prompt and retry once. Report visible limitations rather than claiming exact style reproduction.

For a prompt template, material recipes, character rules, environment motifs, and a negative prompt, read [references/art-direction.md](references/art-direction.md).
