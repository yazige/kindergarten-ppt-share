# Recurring Object Continuity

Use this for any story where an object, place, machine, vehicle, tree, door, bridge, house, cart, control panel, buttons, fruit, gem, key, badge, or magical item appears across multiple images.

The rule is generic: first identify the recurring thing for the current story, then lock its continuity. Do not assume the story has a candy cart.

## Build A Continuity Contract

Before generating images, create a short contract for every recurring key element:

- Name: what the object/place is called in the story.
- Story role: temptation, helper, boundary, problem, reward, home, classroom object, etc.
- Fixed silhouette: the exact overall shape that should remain recognizable.
- Fixed parts: roof, window, branch, door, handle, wheels, ribbon, buttons, eyes, pocket, sign, etc.
- Fixed colors: main color, accent color, glow color, clothing/object color.
- Ordered elements: buttons, doors, fruits, gems, lights, shelves, steps, keys, or labels that have a left-right/top-bottom order.
- Fixed position: where the object sits in the scene and where parts are attached.
- State changes: what is allowed to change across the story, such as open/closed, full/empty, glowing/dim, selected/unselected, taken/returned.
- Forbidden drift: what the model must not change, such as turning a cart into a shop, moving buttons, changing fruit count, reversing colors, or changing a character's accessory.

## Generic Prompt Snippet

Use this template and fill in the brackets for the current story:

```text
关键道具连续性：请保持【关键道具名称】在所有画面中的固定外形和部件位置一致。【固定外形描述】。【固定部件描述】。【颜色/顺序规则】。【状态变化规则】。不要把它改成别的物体，不要移动关键部件，不要改变有顺序元素的左右/上下顺序。
```

## Control And Ordered Element Rules

Use these rules whenever an object has buttons, doors, lights, fruit, gems, switches, shelves, cards, or other ordered elements:

- Count: keep the number exact when visible.
- Order: keep viewer-left to viewer-right or top-to-bottom order fixed.
- Position: keep elements attached to the same object part.
- Size relation: keep important elements larger/smaller according to the story.
- Selected state: highlighting one item may change glow or ring only; it must not change order or location.
- Visibility: if an element is hidden because of camera angle, do not replace it with a contradictory new layout.

## Examples

### Candy Cart Example

- Object: 彩虹糖果车/亭.
- Fixed shape: rounded rainbow canopy, central jelly display window, warm lights, candy jars, cream/pink body.
- Ordered controls: three buttons on the lower front panel.
- Button order: viewer-left red, middle yellow, viewer-right blue.
- State change: selected button may glow, but order and location do not change.

### Magic Tree Example

- Object: 发光果树.
- Fixed shape: same trunk curve, same main branch direction, same glowing fruit style.
- Ordered elements: if three special fruits appear, their position on the branch stays consistent.
- State change: after one fruit is taken, that position is empty; do not make the fruit reappear before return.

### Door Or Bridge Example

- Object: 神奇小门/桥.
- Fixed shape: same arch, handle side, pattern, and location.
- Ordered elements: if there are colored stones or steps, their order stays fixed.
- State change: open/closed is allowed; changing from left-hinged to right-hinged is not.

## QA Checklist

Before accepting each generated image, check:

1. What recurring object/place/control appears in this slide?
2. Does it match the continuity contract?
3. Are fixed parts still attached to the same place?
4. Are ordered elements in the same order?
5. Is the count correct?
6. Are allowed state changes correct for this story moment?
7. Did the image generator replace it with a different object type?
8. Would a child notice that this object changed from the previous slide?
