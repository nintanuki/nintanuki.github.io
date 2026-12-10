// The retro night sky behind every page: navy in four flat bands, a few stars
// (some blink), and two layers of pixel clouds drifting to the right.
// It draws on a small canvas (1 sky pixel = 4 screen pixels) that the page
// stretches with image-rendering: pixelated, so every pixel stays square.
// A small button in the corner starts and stops the clouds. It starts on the computer's own
// reduce-motion setting and remembers the visitor's choice after that (Frankie, 12/10).

(function () {
  const SCALE = 4;
  const BANDS = ["#04050f", "#060817", "#080b1f", "#0a0e27"];
  const CLOUDS = [
    ["......XXXX..........", "....XXXXXXXX..XXX...", "..XXXXXXXXXXXXXXXXX.", ".XXXXXXXXXXXXXXXXXXX", "XXXXXXXXXXXXXXXXXXXX", ".XXXXXXXXXXXXXXXXXX."],
    ["....XXX.......", "..XXXXXXX.XX..", ".XXXXXXXXXXXX.", "XXXXXXXXXXXXXX", ".XXXXXXXXXXXX."],
    ["...XXXX.....XXX.....", ".XXXXXXXXXXXXXXXX...", "XXXXXXXXXXXXXXXXXXXX", "XXXXXXXXXXXXXXXXXXX."],
    ["..XX....", ".XXXXXX.", "XXXXXXXX"],
  ];
  // far clouds: dim and slow; near clouds: white and a little faster (sky pixels per second)
  const FAR = { fill: "#5c6488", shade: "#484f73", speed: 2.5, per: 520 };
  const NEAR = { fill: "#e8eaf2", shade: "#b9bfd6", speed: 5, per: 760 };

  const saved = localStorage.getItem("sky-motion");
  let still = saved ? saved === "off" : window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const cv = document.createElement("canvas");
  cv.setAttribute("aria-hidden", "true");
  cv.style.cssText = "position:fixed;inset:0;width:100vw;height:100vh;z-index:-1;image-rendering:pixelated;";
  document.body.prepend(cv);
  const g = cv.getContext("2d");

  function sprite(rows, fill, shade) {
    const c = document.createElement("canvas");
    c.width = rows[0].length;
    c.height = rows.length;
    const s = c.getContext("2d");
    rows.forEach((r, y) => [...r].forEach((ch, x) => {
      if (ch !== "X") return;
      const bottom = y === rows.length - 1 || rows[y + 1][x] !== "X";
      s.fillStyle = bottom ? shade : fill;
      s.fillRect(x, y, 1, 1);
    }));
    return c;
  }

  let W, H, stars, clouds;

  function setup() {
    W = Math.ceil(window.innerWidth / SCALE);
    H = Math.ceil(window.innerHeight / SCALE);
    cv.width = W;
    cv.height = H;
    g.imageSmoothingEnabled = false;
    stars = [];
    const n = Math.round(W * H / 600);
    for (let i = 0; i < n; i++) {
      stars.push({
        x: Math.floor(Math.random() * W),
        y: Math.floor(Math.random() * H * 0.6),
        blink: Math.random() < 0.25,
        phase: Math.random() * 6.28,
      });
    }
    clouds = [];
    for (const layer of [FAR, NEAR]) {
      const count = Math.max(2, Math.round(W * H / (layer.per * 10)));
      for (let i = 0; i < count; i++) {
        const shape = CLOUDS[Math.floor(Math.random() * CLOUDS.length)];
        clouds.push({
          img: sprite(shape, layer.fill, layer.shade),
          x: Math.random() * (W + 20) - 20,
          y: Math.floor(Math.random() * (H - 8)),
          v: layer.speed * (0.8 + Math.random() * 0.4),
        });
      }
    }
  }

  let last = performance.now();
  let raf = 0;
  function kick() { cancelAnimationFrame(raf); raf = requestAnimationFrame(draw); }
  function draw(t) {
    const dt = Math.min(0.1, (t - last) / 1000);
    last = t;
    const bh = Math.ceil(H / BANDS.length);
    BANDS.forEach((c, i) => { g.fillStyle = c; g.fillRect(0, i * bh, W, bh); });
    for (const s of stars) {
      if (s.blink && !still && Math.sin(t / 700 + s.phase) < -0.3) continue;
      g.fillStyle = s.blink ? "#fff6c8" : "#c8d0ff";
      g.fillRect(s.x, s.y, 1, 1);
    }
    for (const c of clouds) {
      if (!still) {
        c.x += c.v * dt;
        if (c.x > W) { c.x = -c.img.width; c.y = Math.floor(Math.random() * (H - 8)); }
      }
      g.drawImage(c.img, Math.round(c.x), Math.round(c.y));
    }
    if (!still) raf = requestAnimationFrame(draw);
  }

  // the toggle: a small pixel-style button in the bottom right corner
  const btn = document.createElement("button");
  btn.type = "button";
  btn.style.cssText = "position:fixed;right:14px;bottom:14px;z-index:10;font:600 13px system-ui,sans-serif;" +
    "color:#e8ebf1;background:#1b1f27;border:2px solid #4a5270;border-radius:0;padding:6px 10px;cursor:pointer;" +
    "box-shadow:3px 3px 0 #05061a;";
  function label() {
    btn.textContent = still ? "\u25B6 Move clouds" : "\u275A\u275A Stop clouds";
    btn.setAttribute("aria-pressed", String(!still));
  }
  btn.addEventListener("click", () => {
    still = !still;
    localStorage.setItem("sky-motion", still ? "off" : "on");
    label();
    last = performance.now();
    kick();
  });
  label();
  document.body.append(btn);

  setup();
  kick();
  let timer;
  window.addEventListener("resize", () => {
    clearTimeout(timer);
    timer = setTimeout(() => { setup(); kick(); }, 150);
  });
})();
