// The sidebar on every page, modeled on Nuitai's site (Frankie, 12/11): the logo and name at
// the top, a menu of the projects with this page's entry lit in its color, and at the foot the
// AI art and animation switches, the credits link and the date the site was last updated.
// Each page loads this file first thing in <body>, so the sidebar is there before the page draws.

(function () {
  // Read the visitor's choices before anything is drawn, so hidden pictures never flash in.
  const root = document.documentElement;
  if (localStorage.getItem("ai-art") === "off") root.dataset.art = "off";

  // The menu: each project by its kind, as the old front page cards labeled them (Frankie, 12/11).
  // Pointing at an entry shows the project's name and its description beside it.
  // link: null means "coming soon": shown faded, not clickable. ai: the icon was made with AI.
  const PROJECTS = [
    { name: "Ants", link: "/ant-sim/", color: "#ff6f66", icon: "ants.png", ai: false,
      title: "AmpS", about: "A love letter to SimAnt and a kid friendly Wiki with facts about ants." },
    { name: "Automation", link: "/automation/", color: "#3cc3d4", icon: "automation.png", ai: true,
      title: "Automating with AI", about: "A journal of how I use AI to automate my work, my hobbies and my life.",
      subs: [{ name: "AI for Not-Computer People", link: "/automation/guides/ai-for-not-computer-people/",
        about: "A friendly guide to handing your boring chores to an AI helper." },
        { name: "Thinking Out Loud About AI", link: "/automation/thinking-out-loud/",
        about: "My developing view on the debate around AI: education, the environment, jobs, art and more." }] },
    { name: "Education", link: "/education/", color: "#6cc870", icon: "education.png", ai: true,
      title: "For Teachers", about: "Guides, tutorials, classroom games and ideas.",
      subs: [{ name: "AI for Not-Computer Teachers", link: "/education/ai-for-not-computer-teachers/",
        about: "A friendly guide for teachers to handing paperwork to an AI helper, safely." }] },
    { name: "Games", link: "/arcade-cabinet/", color: "#ff8a4c", icon: "games.png", ai: true,
      title: "Game Corner", about: "Games made in Python with Pygame. Play them right in your browser." },
    { name: "Music", link: "/music/", color: "#db7be6", icon: "music.png", ai: true,
      title: "Music", about: "Songs and soundtracks I've made." },
    { name: "Worldbuilding", link: "/nuitai/", color: "#6fa8ff", icon: "worldbuilding.png", ai: true,
      title: "Nuitai", about: "A tropical seafaring adventure where movement is magic." },
  ];

  const here = location.pathname.replace(/index\.html$/, "");

  // The words the hover box shows, kept on the entry itself.
  function words(title, about) {
    return ` data-title="${title}" data-about="${about.replace(/"/g, "&quot;")}"`;
  }

  function entry(p) {
    const img = `<img class="${p.ai ? "ai" : ""}" src="/icons/${p.icon}" alt="">`;
    const tip = words(p.title, p.about);
    if (!p.link) {
      return `<div class="shell-item soon" style="--c:${p.color}"><span${tip}>${img}${p.name}<small>soon</small></span></div>`;
    }
    const open = here.startsWith(p.link);
    const list = (p.subs || []).map((s) =>
      `<li><a href="${s.link}"${here.startsWith(s.link) ? ' class="on"' : ""}${words(s.name, s.about)}>${s.name}</a></li>`).join("");
    return `<div class="shell-item${open ? " open" : ""}" style="--c:${p.color}">` +
      `<a href="${p.link}"${here === p.link ? ' class="on"' : ""}${tip}>${img}${p.name}</a>` +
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

  // The hover box: one box, moved beside whichever entry the mouse (or keyboard) is on.
  const tip = document.createElement("div");
  tip.className = "shell-tip";
  tip.setAttribute("role", "tooltip");
  document.body.append(tip);
  function showTip(el) {
    const box = el.getBoundingClientRect();
    tip.innerHTML = `<b>${el.dataset.title}</b>${el.dataset.about}`;
    tip.style.top = box.top + "px";
    tip.style.left = document.getElementById("shell").getBoundingClientRect().right + 10 + "px";
    tip.style.borderColor = getComputedStyle(el.closest(".shell-item")).getPropertyValue("--c");
    tip.classList.add("on");
  }
  document.querySelectorAll(".shell [data-about]").forEach((el) => {
    el.addEventListener("mouseenter", () => showTip(el));
    el.addEventListener("focus", () => showTip(el));
    el.addEventListener("mouseleave", () => tip.classList.remove("on"));
    el.addEventListener("blur", () => tip.classList.remove("on"));
  });

  // On a phone the sidebar hides behind the Menu button and slides in.
  const body = document.body;
  document.getElementById("shell-menu-btn").addEventListener("click", () => body.classList.toggle("menu-open"));
  document.getElementById("shell-shade").addEventListener("click", () => body.classList.remove("menu-open"));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") body.classList.remove("menu-open"); });
})();
