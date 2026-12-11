/* Space Brief: motion layer. The page is complete without this file. */
(function () {
  "use strict";

  document.documentElement.classList.add("js");
  var nav = document.querySelector(".nav");
  function onScroll() { nav.classList.toggle("is-solid", window.scrollY > 40); }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  if (!window.gsap || !window.ScrollTrigger) return;
  var gsap = window.gsap, ST = window.ScrollTrigger;
  gsap.registerPlugin(ST);

  /* Split headings into words. The full text stays readable to assistive tech in a hidden copy;
     the animated words are hidden from it. Inline markup (em) is preserved. */
  function splitWords(el) {
    if (el.dataset.splitDone) return [];
    var full = el.textContent.replace(/\s+/g, " ").trim();
    var visual = document.createElement("span");
    visual.setAttribute("aria-hidden", "true");
    while (el.firstChild) visual.appendChild(el.firstChild);
    var words = [];
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (child) {
        if (child.nodeType === 3) {
          var frag = document.createDocumentFragment();
          child.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(" ")); return; }
            var w = document.createElement("span"); w.className = "w";
            var i = document.createElement("span"); i.textContent = part;
            w.appendChild(i); frag.appendChild(w); words.push(i);
          });
          node.replaceChild(frag, child);
        } else if (child.nodeType === 1) { walk(child); }
      });
    })(visual);
    var sr = document.createElement("span"); sr.className = "sr"; sr.textContent = full;
    el.appendChild(sr); el.appendChild(visual);
    el.dataset.splitDone = "1";
    return words;
  }

  var lenis = null;
  var mm = gsap.matchMedia();

  mm.add("(prefers-reduced-motion: no-preference)", function () {
    /* One smooth-scroll engine: Lenis, driven by the GSAP ticker. */
    if (window.Lenis) {
      lenis = new window.Lenis({ autoRaf: false, anchors: true, lerp: 0.11 });
      lenis.on("scroll", ST.update);
      var tick = function (time) { lenis.raf(time * 1000); };
      gsap.ticker.add(tick);
      gsap.ticker.lagSmoothing(0);
    }

    /* Hero intro: the picture settles, the words rise, the rest follows. */
    var heroWords = splitWords(document.querySelector(".hero__t"));
    var intro = gsap.timeline({ defaults: { ease: "expo.out" } });
    intro.from(".hero__img", { scale: 1.16, duration: 2.6, ease: "power3.out" }, 0)
         .from(".hero__veil", { opacity: 0.4, duration: 2 }, 0)
         .from(heroWords, { yPercent: 115, duration: 1.3, stagger: 0.055 }, 0.25)
         .from("[data-intro]", { y: 18, opacity: 0, duration: 1.1, stagger: 0.09 }, 0.7)
         .from(".nav", { opacity: 0, y: -10, duration: 1 }, 0.4);

    /* Leaving the hero: the picture drifts slower than the page. */
    gsap.to(".hero__img", { yPercent: 14, ease: "none",
      scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: true } });
    gsap.to(".hero__in", { yPercent: -12, opacity: 0.2, ease: "none",
      scrollTrigger: { trigger: ".hero", start: "40% top", end: "bottom top", scrub: true } });

    /* Section headings, word by word, once. */
    document.querySelectorAll("[data-split]:not(.hero__t)").forEach(function (h) {
      var words = splitWords(h);
      gsap.from(words, { yPercent: 115, duration: 1.1, ease: "expo.out", stagger: 0.04,
        scrollTrigger: { trigger: h, start: "top 86%", once: true } });
    });

    /* Index rows enter in sequence. */
    gsap.from(".file", { y: 26, opacity: 0, duration: 0.9, ease: "power3.out", stagger: 0.08,
      scrollTrigger: { trigger: ".files__list", start: "top 85%", once: true } });

    /* Each dossier: the picture opens like a shutter, then drifts inside its frame. */
    document.querySelectorAll(".dos").forEach(function (d) {
      var frame = d.querySelector(".dos__frame"), img = d.querySelector(".dos__img");
      gsap.fromTo(frame, { clipPath: "inset(18% 12% 18% 12%)" },
        { clipPath: "inset(0% 0% 0% 0%)", duration: 1.5, ease: "expo.out",
          scrollTrigger: { trigger: d, start: "top 78%", once: true } });
      gsap.fromTo(img, { yPercent: 0 }, { yPercent: -15, ease: "none",
        scrollTrigger: { trigger: d, start: "top bottom", end: "bottom top", scrub: true } });
      gsap.from(d.querySelectorAll(".dos__meta, .dos__lede, .dos__k, .ref, .dos__note"),
        { y: 16, opacity: 0, duration: 0.8, ease: "power2.out", stagger: 0.035,
          scrollTrigger: { trigger: d.querySelector(".dos__body"), start: "top 80%", once: true } });
    });

    gsap.from(".rule", { y: 30, opacity: 0, duration: 1, ease: "power3.out", stagger: 0.12,
      scrollTrigger: { trigger: ".rules", start: "top 82%", once: true } });
    gsap.from(".fol__list li", { y: 30, opacity: 0, duration: 1, ease: "power3.out", stagger: 0.08,
      scrollTrigger: { trigger: ".fol__list", start: "top 85%", once: true } });

    return function () {
      if (lenis) { gsap.ticker.remove(tick); lenis.destroy(); lenis = null; }
    };
  });

  /* Pointer preview over the index: fine pointers only, purely additive. */
  mm.add("(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)", function () {
    var peek = document.querySelector(".peek"), pimg = peek && peek.querySelector(".peek__img");
    var list = document.querySelector(".files__list");
    if (!peek || !list) return;
    gsap.set(peek, { xPercent: -50, yPercent: -50, autoAlpha: 0, scale: 0.9 });
    var xTo = gsap.quickTo(peek, "x", { duration: 0.6, ease: "power3" });
    var yTo = gsap.quickTo(peek, "y", { duration: 0.6, ease: "power3" });
    var shown = false;
    function show(src) {
      if (pimg.getAttribute("src") !== src) pimg.setAttribute("src", src);
      if (!shown) { shown = true; gsap.to(peek, { autoAlpha: 1, scale: 1, duration: 0.45, ease: "power3.out", overwrite: "auto" }); }
    }
    function hide() {
      if (!shown) return; shown = false;
      gsap.to(peek, { autoAlpha: 0, scale: 0.9, duration: 0.3, ease: "power2.in", overwrite: "auto" });
    }
    function move(e) { xTo(e.clientX + 170); yTo(e.clientY); }
    function over(e) { var a = e.target.closest(".file__a"); if (a) show(a.dataset.preview); }
    function vis() { if (document.hidden) hide(); }
    list.addEventListener("pointermove", move);
    list.addEventListener("pointerover", over);
    list.addEventListener("pointerleave", hide);
    list.addEventListener("focusin", hide);
    window.addEventListener("blur", hide);
    document.addEventListener("visibilitychange", vis);
    return function () {
      list.removeEventListener("pointermove", move);
      list.removeEventListener("pointerover", over);
      list.removeEventListener("pointerleave", hide);
      list.removeEventListener("focusin", hide);
      window.removeEventListener("blur", hide);
      document.removeEventListener("visibilitychange", vis);
    };
  });

  /* Measurements change once fonts and lazy pictures arrive. */
  var refresh = function () { ST.refresh(); };
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(refresh);
  document.querySelectorAll("img[loading=lazy]").forEach(function (img) {
    if (!img.complete) img.addEventListener("load", refresh, { once: true });
  });
  window.addEventListener("pagehide", function (e) { if (!e.persisted) mm.revert(); });
})();
