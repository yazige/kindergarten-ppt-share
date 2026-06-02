---
name: kindergarten-ppt-share
description: Turn a story prototype, target sharing duration, and kindergarten age group into a reusable kindergarten PPT sharing package. Use when Codex needs to help with 幼儿园PPT分享, 幼儿园开放日, 家长进课堂, 讲故事PPT, 绘本故事改编, 原创儿童故事, AI配图一致性, PowerPoint speaker notes, 讲师手册, 排练稿, or a 20-40 minute interactive story session for 小班/中班/大班 children.
---

# 幼儿园PPT分享

## Overview

Create a complete kindergarten story-sharing package from a source story idea: educational meaning, original adapted story, time-based PPT outline, image prompt plan, consistency QA, final PPTX with speaker notes, optional instructor handbook, and rehearsal suggestions.

Use a parent/teacher perspective, not only a writing perspective. The goal is a story children can understand, interact with, remember, and apply in kindergarten life.

## Inputs

Require or infer these inputs:

- Story prototype or source inspiration.
- Target duration: 20-40 minutes.
- Audience: 幼儿园小班, 中班, or 大班.
- Work mode:
  - `auto`: run the full workflow with self-review at each gate.
  - `stage-gate`: stop after each major phase, summarize the result, and wait for user confirmation.

If work mode is missing, use `stage-gate` until the adapted story and PPT outline are approved; then continue automatically for production unless the user wants more review.

## Intelligence Mode Guidance

At the start of a new run, tell the user the recommended Codex App intelligence level before doing heavy work. Do not assume the user wants to spend `超高` for the whole process.

Default recommendation:

- First use or normal full workflow: recommend `高`.
- Simple story analysis, outline, handbook, prompt writing, and file organization: recommend `中`.
- PPT production, image prompt consistency, and visual QA: recommend `高`.
- Final whole-package audit, difficult debugging, or creating/updating this skill itself: recommend `超高` only for that stage.

In `stage-gate` mode, include a short line at each gate:

> 下一阶段建议智能模式：【中/高/超高】，原因：【一句话】。

If the next stage is expensive image generation, suggest a small batch first, such as 1 sample image or 3 key slides, then ask for confirmation before generating the full deck. Read `references/intelligence-mode-guidance.md` for the detailed stage map.

## Core Principles

- Keep the educational point concrete and child-sized. Avoid abstract preaching.
- Do not copy the source story. Preserve the useful psychological or educational structure, then replace characters, setting, conflict, symbolic object, and ending.
- Make the story emotionally safe for kindergarten children: no graphic punishment, horror, shaming, or harsh moral judgment.
- Let children think and answer. Do not immediately label a child's answer as wrong.
- Turn the final lesson into operable behavior, such as "先问一问", "归还", "说对不起", "一起玩", or "分享".
- Treat visuals seriously. Children notice inconsistent hands, missing props, changing costumes, and continuity errors.
- Treat the final PPT layout as part of production quality. Small visible cue text should not drift too low or too far right after full-bleed image replacement.

## Workflow

### 1. Understand the Source

Identify:

- The source story's plot spine.
- The psychological conflict, such as desire, greed, fear, jealousy, lying, or boundary crossing.
- The child-facing educational meaning.
- Parts unsuitable for kindergarten and how to soften or replace them.

For the `Jack and the Beanstalk`-style case, do not reduce the lesson to "stealing is wrong." Extract the deeper structure: children have desire, must learn boundaries, and can repair mistakes through recognition, apology, return, correction, and sharing.

### 2. Confirm Age Fit

Choose the age-specific target:

- 小班: simple emotions, clear right action, 1-step questions, little suspense.
- 中班: basic choice and consequence, 2-option interaction, simple apology/repair.
- 大班: richer moral ambiguity, "what would you do" discussion, empathy for both sides.

Read `references/age-time-rules.md` for timing, slide count, language, and interaction rules.

### 3. Create The Adapted Story

Generate an original story with:

- New title.
- New protagonist and supporting characters.
- New magical or symbolic object.
- A desire or temptation moment.
- A choice moment for children to discuss.
- Mistake, discomfort, recognition, apology/return, correction, and a positive earned ending.
- A final sentence children can repeat.

After drafting, run an originality check in plain language:

- What is borrowed only as structure?
- What has been changed?
- Why is it suitable for the selected age group?

In `stage-gate` mode, stop here and ask the user to approve or request changes.

### 4. Plan The Session

Build a time-based plan:

- Opening warm-up.
- Storytelling with PPT.
- In-story interaction.
- Final discussion.
- Closing chant or repeated sentence.

For 30 minutes, a strong default is: 3 minutes opening, 12 minutes story, 10 minutes discussion, 5 minutes close. Adjust using `references/age-time-rules.md`.

### 5. Build The PPT Outline

Create a slide plan where each slide contains:

- Slide number and role.
- Main scene.
- Minimal on-slide text.
- Speaker notes or script.
- Interaction prompt, if any.
- Image prompt summary.

Use image-led slides. A good kindergarten story PPT is usually one strong scene per slide, one large image, and only a title or short sentence on screen.

Visible slide text is mainly a presenter cue, not reading material for children. Keep it small in footprint, place it near an edge or quiet negative-space area, and avoid covering faces, hands, key props, choice buttons, or story action. Prefer transparent text with a white outline/stroke or subtle shadow for readability. Do not use large white text panels, bottom white bars, or caption boxes that occupy too much of the illustration unless the user explicitly asks for a worksheet-like style.

For final deck production, apply the default cue-text placement refinement from the approved "彩虹糖果亭" iteration: move visible cue text 20 px left and 20 px up from the previous/default safe-edge placement, unless that would clip the text or cover key content. In PowerPoint coordinates, use about 15 pt for 20 px.

### 6. Create The Visual Bible

Before generating images, define:

- Overall style.
- Character bible: age, face, hair, clothing, accessories, size, personality.
- Key object bible: shape, color, size, glow, state changes.
- Scene continuity: home, path, special world, return path, final location.
- Negative prompts and consistency reminders.

Read `references/visual-consistency.md` before generating or editing images.

If the story has any recurring key object, location structure, vehicle, booth, magical item, door, tree, bridge, control panel, buttons, or state-changing prop, also read `references/recurring-object-continuity.md` and lock its shape, position, color order, control order, and state changes before generating images. Do this generically for the current story; do not assume every story has a candy cart.

### 7. Generate Or Request Images

If Codex has image generation available, generate images directly. If the user plans to use ChatGPT Image, Doubao, Midjourney, or another tool, provide copyable prompts instead.

Generate images in story order. After each image, check:

- Same protagonist.
- Same clothing and accessories.
- Correct number of people and hands.
- Correct key object count and state.
- Recurring key object or structure shape, color/order rules, position, and state changes are unchanged.
- No extra characters unless the slide calls for them.
- Continuity with previous and next slide.

### 8. Build The PPTX

Use the Presentations skill when creating the PPTX. The deck should include:

- 16:9 layout.
- Large image on each story slide.
- Minimal, large, readable Chinese text.
- On-slide text should sit near the edge and avoid blocking key image content; use white outline/stroke or subtle shadow instead of a white background block.
- For visible cue text on story slides, default to moving the text 20 px left and 20 px up from the earlier/default position. Keep a safe margin so text is not clipped. If using points, 20 px is approximately 15 pt.
- Speaker notes containing story script, interaction points, pace, tone, facial expression, and movement cues.
- A final Q&A slide and a final chant/summary slide.

Do not leave important storytelling only on the visible slide. The adult presenter should be able to use PowerPoint presenter view to tell the story smoothly.

### 9. Create The Instructor Handbook

Skip this phase when the user explicitly says not to generate a handbook, manual, rehearsal booklet, or extra document. For existing-deck continuation work, preserve the PPT and notes first; do not create a handbook unless the user asks for one.

Create a mobile-friendly handbook, ideally PDF, with:

- Slide number and thumbnail.
- What to say.
- Interaction question.
- Expected child answers or guidance.
- Pace/tone/action reminders.
- Warning notes such as "do not criticize this answer immediately."

The handbook should be usable in the worst case: the presenter can hold a phone and read from it.

### 10. Final QA

Run these gates before delivery:

- Educational meaning is age-appropriate.
- Story is original enough and not a thin copy.
- Slide count fits duration.
- Every story slide has one clear scene.
- Every important interaction has a presenter response.
- PPT speaker notes are complete.
- Handbook matches the PPT, if a handbook was requested.
- Story-slide cue text has been checked after image replacement: it is still readable, does not cover key content, and follows the 20 px left/up refinement unless the safe margin requires an exception.
- Images pass character, object, and continuity checks.

For existing PPTX files, use `scripts/inspect_story_pptx.py` to extract slide text, speaker notes, visible text-box positions, and basic media checks.

### 11. Rehearsal Handoff

End with practical suggestions:

- Read the handbook once slowly.
- Rehearse with slide switching.
- Mark 3-5 important pauses.
- Create an audio/podcast version from the handbook using Doubao or another AI audio tool, so the presenter can listen while commuting or doing chores.

## References

- `references/age-time-rules.md`: age group, timing, slide count, and interaction guidance.
- `references/intelligence-mode-guidance.md`: Codex App intelligence level suggestions for cost control.
- `references/visual-consistency.md`: image generation, character consistency, object continuity, and QA.
- `references/recurring-object-continuity.md`: generic rules for recurring key object, structure, control/button, and state continuity.
- `references/prompt-templates.md`: copyable prompts for each phase.
- `references/case-study-bell-fruit.md`: distilled example from the "小满和云上的铃铛果" project.

## Script

- `scripts/inspect_story_pptx.py`: inspect a PPTX, report slide text, notes, visible text-box positions, image counts, and common missing pieces; optionally output a Markdown handbook draft.
