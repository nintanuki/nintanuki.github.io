// The Copy buttons on the two "AI for Not-Computer ..." guides.
// Each button copies the prompt text in the box it sits in.
document.querySelectorAll(".copy").forEach(function (btn) {
  btn.addEventListener("click", function () {
    var text = btn.parentElement.querySelector(".ptext").textContent;

    function done(ok) {
      btn.textContent = ok ? "Copied!" : "Select and copy";
      setTimeout(function () { btn.textContent = "Copy"; }, 1800);
    }

    // Older browsers and some school filters block the clipboard: fall back to a hidden text box.
    function fallback() {
      try {
        var ta = document.createElement("textarea");
        ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
        document.body.appendChild(ta); ta.select();
        var ok = document.execCommand("copy");
        document.body.removeChild(ta);
        done(ok);
      } catch (e) { done(false); }
    }

    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () { done(true); }, fallback);
    } else {
      fallback();
    }
  });
});
