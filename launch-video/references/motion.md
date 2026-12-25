# Motion

A list of screens with a headline above each one is a slide show, even when every part slides in nicely. A film has a camera, someone who uses the product, and things with weight.

## The camera

Put the product in a big world and move the camera over it. Do not bring in one card after another at the same size and place.

| Shot | Use it for |
| --- | --- |
| Close | The word, number or button that matters. It should be the first thing the eye finds |
| Wide | Where we are, and the result after an action |
| Follow | The camera goes to the next action just before it happens, so the click lands in a frame that is already still |
| Tilted, slowly turning | Once, to show depth or layers. Then come back to flat, because people read flat screens |

- Plan the shot of every scene in the story table. Two scenes in a row must not have the same framing.
- Go close at least once in every product scene. What the scene is about must be readable on a phone: 28 px or more on a 1080p frame, and 40 px or more for the one number or word that matters.
- Show less. Two or three rows of a table tell the story. Cut the menus, tabs and labels that nobody has to read.
- A camera move takes 0.7 to 1 second with a slow start and a slow end. Under 0.5 seconds it feels like a jump.
- While a scene is read, push in by 2 to 4%, very slowly. Do not use this to hide an empty scene.
- Move from scene to scene inside the same world where you can. Use a cut or a wipe only when the place really changes.

## Someone uses it

- A hand comes in, waits a moment, presses, and the button gives way. Text is typed. A line is selected. Each result comes from the action before it.
- If a scene shows a result that nobody asked for, add the action that causes it.
- A number that matters counts up or fills, then stops hard. Hold the end value for at least a second.

## The object that the eye follows

- Give it weight. It falls faster and faster, squashes when it lands, and bounces once.
- Give it light: a round shade and a small shadow on the floor. A flat dot looks like part of a diagram.
- Give it a job in every scene: it lands a word, presses a button, fills a bar, becomes the full stop, and draws the logo at the end. If it only slides along a line, it does nothing.
- Never let it vanish without a reason. Say where it goes.

## How things arrive

- Large things settle slowly: `expo.out`, 0.6 to 1 second. Small things spring: `back.out(1.7)`, 0.3 to 0.5 seconds.
- Things from one group follow each other by 30 to 80 ms.
- Things leave about twice as fast as they arrive.
- Change what moves, not only where it comes from. A film where everything fades up from below feels like a template.

## Big moments

The turn and the logo must be clear with the sound off. Give them a real change in the picture: the frame empties, the colour fills, the object lands. If the person dislikes a sound there, offer a different kind of sound, not the same one with less volume. If they want silence, make the picture stronger.

## Motion blur

Blur makes fast things feel filmed. In many tools it is off until you ask for it. In HyperFrames, put this on the root:

```html
data-motion-blur="on" data-motion-blur-shutter="200"
```

It smears the hand, words, cards and the ball. It leaves a big see-through layer sharp, so a camera move that carries the whole product stays crisp, which is fine. `data-motion-blur="off"` on one element keeps it sharp. Look at one frame from the middle of a fast move to see that it works.

## Ready code

[../assets/motion.js](../assets/motion.js) has the camera, the hand and the ball for GSAP. Copy it into the project. The HTML and CSS it needs are at the top of the file.

```js
const camera = makeCamera(tl, { lens, world, first: { x: 700, y: 330, s: 1 } });
const hand = makeHand(tl, { hand: pointer, at: { x: 900, y: 800 } });
const ball = makeBall(tl, { ball: dot });

const save = camera.boxOf(saveButton);
camera.fly(camera.closeUp(save, { most: 1.6 }), 2.4, 0.8);
hand.press(saveButton, save, 3.8);

const cost = camera.boxOf(costLabel);
const floor = { ...camera.toFrame({ x: cost.x + cost.w / 2, y: cost.y }), d: 40 };
ball.hop({ x: floor.x - 300, y: -60, d: 40 }, floor, 3.4, 3.9);
```

- Measure everything with `boxOf` before you build the first tween.
- Call the camera moves in the order of the film. Each one starts where the last one ended.
- `toFrame` uses the last view, so call it after the `fly` that comes before the landing.
- The ball stays in the frame when the camera moves. Hide it, or let it hop away, before the next move.
- The times here are examples. In a film, they come from the times file.
