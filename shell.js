// The sidebar on every page, modeled on Nuitai's site (Frankie, 12/11): the logo and name at
// the top, a menu of the projects with this page's entry lit in its color, and at the foot the
// AI art and animation switches, the credits link and the date the site was last updated.
// Each page loads this file first thing in <body>, so the sidebar is there before the page draws.

(function () {
  // Read the visitor's choices before anything is drawn, so hidden pictures never flash in.
  const root = document.documentElement;
  if (localStorage.getItem("ai-art") === "off") root.dataset.art = "off";

  // The menu: each project by its kind, as the old front page cards labeled them (Frankie, 12/11).
  // Each entry: name, link, color, icon, made with AI.
  // A link of null means "coming soon": shown faded, not clickable.
  const PROJECTS = [
    ["Ants", "/ant-sim/", "#ff6f66", "ants.png", false],
    ["Automation", "/automation/", "#3cc3d4", "automation.png", true,
      [["Thinking Out Loud About AI", "/automation/thinking-out-loud/"]]],
    ["Education", null, "#6cc870", "education.png", true],
    ["Games", "/arcade-cabinet/", "#ff8a4c", "games.png", true],
    ["Music", "/music/", "#db7be6", "music.png", true],
    ["Worldbuilding", "/nuitai/", "#6fa8ff", "worldbuilding.png", true],
  ];

  const here = location.pathname.replace(/index\.html$/, "");

  function entry([name, link, color, icon, ai, subs]) {
    const img = `<img class="${ai ? "ai" : ""}" src="/icons/${icon}" alt="">`;
    if (!link) {
      return `<div class="shell-item soon" style="--c:${color}"><span>${img}${name}<small>soon</small></span></div>`;
    }
    const open = here.startsWith(link);
    const list = (subs || []).map(([n, l]) =>
      `<li><a href="${l}"${here === l ? ' class="on"' : ""}>${n}</a></li>`).join("");
    return `<div class="shell-item${open ? " open" : ""}" style="--c:${color}">` +
      `<a href="${link}"${here === link ? ' class="on"' : ""}>${img}${name}</a>` +
      (list ? `<ul>${list}</ul>` : "") + `</div>`;
  }

  // GitHub Pages sends the time the site was last published; the browser keeps it here.
  const updated = new Date(document.lastModified).toLocaleDateString("en-US",
    { month: "short", day: "numeric", year: "numeric" });

  const brand = `<a class="shell-brand" href="/">` +
    `<img class="ai" src="/logo/logo-64.png" alt="">Frankie's Projects</a>`;

  document.body.classList.add("shelled");
  document.body.insertAdjacentHTML("afterbegin", `
    <header class="shell-bar">
      <button class="shell-menu-btn" id="shell-menu-btn" type="button">&#9776; Menu</button>
      ${brand}
    </header>
    <div class="shell-shade" id="shell-shade"></div>
    <aside class="shell" id="shell">
      ${brand}
      <p class="shell-tag">IT teacher, hobby programmer, lifelong learner.</p>
      <nav class="shell-menu" aria-label="The site">
        <div class="shell-item${here === "/" ? " open" : ""}" style="--c:#e8ebf1">
          <a href="/"${here === "/" ? ' class="on"' : ""}>Home</a></div>
        ${PROJECTS.map(entry).join("\n")}
      </nav>
      <footer class="shell-foot">
        <button class="shell-btn" id="art-btn" type="button"></button>
        <button class="shell-btn" id="motion-btn" type="button"></button>
        <span class="shell-credits"><a href="/credits/"${here === "/credits/" ? ' class="on"' : ""}>Credits and legal</a> &middot; Updated ${updated}</span>
      </footer>
    </aside>`);

  // The AI art switch: hides every picture marked "ai" (the PixelLab icons and the logo).
  const art = document.getElementById("art-btn");
  function artLabel() { art.textContent = root.dataset.art === "off" ? "AI art: hidden" : "AI art: shown"; }
  art.addEventListener("click", () => {
    const off = root.dataset.art !== "off";
    if (off) root.dataset.art = "off"; else delete root.dataset.art;
    localStorage.setItem("ai-art", off ? "off" : "on");
    artLabel();
  });
  artLabel();
  // The animation button is wired up by sky.js, which owns the clouds.

  // On a phone the sidebar hides behind the Menu button and slides in.
  const body = document.body;
  document.getElementById("shell-menu-btn").addEventListener("click", () => body.classList.toggle("menu-open"));
  document.getElementById("shell-shade").addEventListener("click", () => body.classList.remove("menu-open"));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") body.classList.remove("menu-open"); });
})();
