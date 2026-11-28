/* Fiş türleri sayfası: kod numarası ya da ada göre satırları süzer. */
(function () {
  function norm(s) {
    return (s || "").toLocaleLowerCase("tr").normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/ı/g, "i");
  }

  function init(box) {
    const input = box.querySelector("input");
    const none = box.querySelector(".codefilter-none");
    const root = box.closest(".md-content__inner") || document;
    const tables = Array.from(root.querySelectorAll("table"));

    // Her tabloyu, önündeki başlık ve açıklama paragrafıyla birlikte bir bölüm say.
    const sections = tables.map(tbl => {
      const wrap = tbl.closest(".codes, .chain") || tbl.closest(".md-typeset__scrollwrap") || tbl;
      const extras = [];
      let el = wrap.previousElementSibling;
      while (el && !/^H[1-3]$/.test(el.tagName) && !el.classList.contains("codefilter")) { extras.push(el); el = el.previousElementSibling; }
      if (el && /^H[23]$/.test(el.tagName)) extras.push(el);
      const rows = Array.from(tbl.tBodies[0] ? tbl.tBodies[0].rows : []).map(tr => ({
        tr, codes: Array.from(tr.cells).map(td => td.textContent.trim().split(" ")[0]).filter(x => /^\d+$/.test(x)), text: norm(tr.textContent)
      }));
      return { wrap, extras, rows };
    });
    const h2s = Array.from(root.querySelectorAll("h2"));

    function apply() {
      const q = norm(input.value.trim());
      const isNum = /^\d+$/.test(q);
      let total = 0;
      sections.forEach(s => {
        let shown = 0;
        s.rows.forEach(r => {
          const hit = !q || (isNum ? r.codes.includes(q) : r.text.includes(q));
          r.tr.classList.toggle("is-hidden", !hit);
          if (hit) shown++;
        });
        total += shown;
        const hide = q && shown === 0;
        s.wrap.classList.toggle("is-hidden", hide);
        s.extras.forEach(e => e.classList.toggle("is-hidden", hide));
      });
      // İçinde görünür tablo kalmayan modül başlıklarını gizle
      h2s.forEach(h => {
        let el = h.nextElementSibling, any = false;
        while (el && el.tagName !== "H2") {
          if ((el.matches("table, .md-typeset__scrollwrap, .codes, .chain")) && !el.classList.contains("is-hidden")) { any = true; break; }
          el = el.nextElementSibling;
        }
        h.classList.toggle("is-hidden", !!q && !any);
      });
      none.hidden = !(q && total === 0);
    }

    input.addEventListener("input", apply);
    const p = new URLSearchParams(location.search).get("q");
    if (p) { input.value = p; apply(); }
  }

  function boot() { document.querySelectorAll(".codefilter").forEach(init); }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(boot);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
