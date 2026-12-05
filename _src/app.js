// Tool filter + search (tools page) and copy buttons (quickstart). No network calls.
(function () {
  var grid = document.getElementById("tools");
  if (grid) {
    var cards = Array.prototype.slice.call(grid.children);
    var chips = Array.prototype.slice.call(document.querySelectorAll(".chip"));
    var q = document.getElementById("q");
    var count = document.getElementById("count");
    var empty = document.getElementById("empty");
    var filter = "all";
    function apply() {
      var term = (q.value || "").trim().toLowerCase();
      var shown = 0;
      cards.forEach(function (c) {
        var okF = filter === "all" || (filter === "write" ? c.dataset.mode === "write" : c.dataset.c === filter);
        var okQ = !term || term.split(/\s+/).every(function (w) { return c.dataset.text.indexOf(w) > -1; });
        var on = okF && okQ;
        c.hidden = !on;
        if (on) shown++;
      });
      count.textContent = shown + (shown === 1 ? " tool" : " tools");
      empty.hidden = shown !== 0;
    }
    chips.forEach(function (b) {
      b.addEventListener("click", function () {
        filter = b.dataset.f;
        chips.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        apply();
      });
    });
    q.addEventListener("input", apply);
    var h = (location.hash || "").slice(1).toLowerCase();
    chips.forEach(function (b) { if (b.dataset.f === h) b.click(); });
  }
  document.querySelectorAll("[data-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var code = btn.parentNode.querySelector("code").textContent;
      function done(ok) {
        btn.textContent = ok ? "Copied" : "Press Ctrl+C";
        setTimeout(function () { btn.textContent = "Copy"; }, 1600);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(code).then(function () { done(true); }, function () { done(false); });
      } else done(false);
    });
  });
})();
