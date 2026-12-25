/*
 * Camera, hand and ball for a launch film. Needs GSAP and one paused timeline.
 * Copy this file into the project and change it freely.
 *
 *   <div id="lens"><div id="world"> the product, and <svg id="hand"> </div></div>
 *   <div id="ball"></div>
 *
 *   #lens  { position: absolute; left: 50%; top: 50%; width: 0; height: 0; transform-style: preserve-3d; }
 *   #world { position: absolute; left: 0; top: 0; width: 1400px; transform-style: preserve-3d; }
 *   #hand, #ball { position: absolute; left: 0; top: 0; }
 *
 * Build the product at the size of its closest shot, for example with `zoom: 2` on an element inside #world.
 * A small product that is scaled up looks soft.
 */

/** A view is { x, y, s, rx, rz }: the point of the world in the middle of the frame, the zoom, and the tilt in degrees. */
function makeCamera(tl, { lens, world, first, frame = { w: 1920, h: 1080 } }) {
  const full = (view) => ({ s: 1, rx: 0, rz: 0, ...view });
  const zoom = (view) => ({ scale: view.s, rotationX: view.rx, rotationZ: view.rz });
  const pan = (view) => ({ x: -view.x, y: -view.y });
  let last = full(first);
  gsap.set(lens, { transformPerspective: 2600, ...zoom(last) });
  gsap.set(world, pan(last));

  /** Where an element is in the world. Call it before you build tweens that move or resize the element. */
  function boxOf(element) {
    const keep = lens.style.transform;
    lens.style.transform = "none";
    const a = world.getBoundingClientRect(), b = element.getBoundingClientRect();
    lens.style.transform = keep;
    return { x: b.left - a.left, y: b.top - a.top, w: b.width, h: b.height };
  }

  /** The view where a box fills this part of the frame, but never closer than `most`. */
  function closeUp(box, { fill = 0.7, most = 2 } = {}) {
    return full({ x: box.x + box.w / 2, y: box.y + box.h / 2, s: Math.min(most, (frame.w * fill) / box.w, (frame.h * fill) / box.h) });
  }

  function fly(view, time, duration, ease = "power3.inOut") {
    const next = full(view);
    tl.fromTo(lens, zoom(last), { ...zoom(next), duration, ease, immediateRender: false }, time);
    tl.fromTo(world, pan(last), { ...pan(next), duration, ease, immediateRender: false }, time);
    last = next;
  }

  /** A slow push while a scene is read, so that it never freezes. */
  function drift(time, duration, amount = 0.03) {
    fly({ ...last, s: last.s * (1 + amount) }, time, duration, "none");
  }

  /** From the world to the frame, for things outside the lens, such as the ball. Correct for views without tilt. */
  function toFrame(point, view = last) {
    return { x: frame.w / 2 + (point.x - view.x) * view.s, y: frame.h / 2 + (point.y - view.y) * view.s };
  }

  return { boxOf, closeUp, fly, drift, toFrame };
}

/** The hand lives in the world, so it stays on its target when the camera moves. */
function makeHand(tl, { hand, at }) {
  let last = at;
  gsap.set(hand, at);

  function move(point, time, duration = 0.55) {
    tl.fromTo(hand, { x: last.x, y: last.y }, { x: point.x, y: point.y, duration, ease: "power2.inOut", immediateRender: false }, time - duration);
    last = point;
  }

  /** Arrives, waits a moment, and presses at `time`. The target gives way under it. */
  function press(target, box, time, travel = 0.55) {
    move({ x: box.x + box.w * 0.6, y: box.y + box.h * 0.6 }, time - 0.12, travel);
    tl.to(hand, { scale: 0.82, duration: 0.06, ease: "power2.out", transformOrigin: "10% 5%" }, time - 0.05);
    tl.to(hand, { scale: 1, duration: 0.2, ease: "back.out(2.5)" }, time + 0.02);
    tl.to(target, { scale: 0.94, duration: 0.06, ease: "power2.out" }, time - 0.02);
    tl.to(target, { scale: 1, duration: 0.24, ease: "back.out(2.5)" }, time + 0.05);
  }

  return { move, press };
}

/** A ball with weight. It shows from its first jump until `hide`. A point is { x, y, d }: the floor under the ball in frame pixels, and its diameter. */
function makeBall(tl, { ball }) {
  const base = ball.offsetWidth;
  const spot = (point) => ({ x: point.x - base / 2, y: point.y - base });
  gsap.set(ball, { transformOrigin: "50% 100%", opacity: 0 });

  function squash(point, time, force = 0.2) {
    const s = point.d / base;
    tl.set(ball, { scaleX: s * (1 - force * 0.5), scaleY: s * (1 + force * 0.6) }, time - 0.02);
    tl.to(ball, { scaleX: s * (1 + force), scaleY: s * (1 - force), duration: 0.035, ease: "power2.out" }, time);
    tl.to(ball, { scaleX: s, scaleY: s, duration: 0.11, ease: "power1.inOut" }, time + 0.035);
  }

  /** One jump that lands at `end`. `rise` is how far it goes above the higher of the two floors. */
  function hop(from, to, start, end, { rise = 120, force = 0.2 } = {}) {
    const a = spot(from), b = spot(to);
    tl.set(ball, { opacity: 1 }, start);
    const top = Math.min(a.y, b.y) - rise;
    const up = Math.sqrt(a.y - top), down = Math.sqrt(b.y - top);
    const peak = up + down === 0 ? start : start + ((end - start) * up) / (up + down);
    tl.fromTo(ball, { x: a.x }, { x: b.x, duration: end - start, ease: "none", immediateRender: false }, start);
    if (peak > start) tl.fromTo(ball, { y: a.y }, { y: top, duration: peak - start, ease: "power1.out", immediateRender: false }, start);
    if (end > peak) tl.fromTo(ball, { y: top }, { y: b.y, duration: end - peak, ease: "power1.in", immediateRender: false }, peak);
    tl.fromTo(ball, { scale: from.d / base }, { scale: to.d / base, duration: end - start - 0.03, ease: "sine.inOut", immediateRender: false }, start);
    squash(to, end, force);
  }

  const hide = (time) => tl.set(ball, { opacity: 0 }, time);

  return { hop, squash, hide };
}
