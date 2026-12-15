/* NIL — сайт-портфолио.
   Без зависимостей: меню, подсветка навигации, анимации появления, год в подвале. */
(() => {
  "use strict";

  /* ------------------------------------------------ всегда с начала страницы */
  // Браузер по умолчанию восстанавливает позицию скролла при перезагрузке
  // и возврате назад, а при адресе с #якорем прыгает к секции. Отключаем
  // восстановление и сами ставим страницу на верх при каждом открытии.
  if ("scrollRestoration" in history) history.scrollRestoration = "manual";

  const toTop = () => window.scrollTo({ top: 0, left: 0, behavior: "instant" });

  const startAtTop = () => {
    try {
      // убираем якорь из адреса, чтобы браузер не прокручивал к секции
      if (location.hash) history.replaceState(null, "", location.pathname + location.search);
    } catch {
      // file:// не даёт менять историю — достаточно прокрутки вверх
    }
    toTop();
    // прыжок к якорю браузер делает после load — гасим его повторной прокруткой
    requestAnimationFrame(toTop);
    setTimeout(toTop, 60);
    setTimeout(toTop, 240);
  };

  startAtTop();
  window.addEventListener("load", startAtTop);
  window.addEventListener("pageshow", (e) => {
    if (e.persisted) startAtTop(); // возврат из bfcache (кнопка «назад»)
  });

  /* ------------------------------------------------ логотип → наверх */
  // Якорь #top указывает на липкую шапку, и браузер прокручивает к ней
  // некорректно. Поэтому клик по логотипу ведём наверх сами.
  const brand = document.querySelector(".brand");
  if (brand) {
    brand.addEventListener("click", (e) => {
      e.preventDefault();
      const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
      window.scrollTo({ top: 0, left: 0, behavior: reduce ? "instant" : "smooth" });
    });
  }

  /* ------------------------------------------------ мобильное меню */
  const burger = document.getElementById("burger");
  const nav = document.getElementById("nav");

  const closeNav = () => {
    if (!burger || !nav) return;
    burger.setAttribute("aria-expanded", "false");
    burger.setAttribute("aria-label", "Открыть меню");
    nav.classList.remove("is-open");
  };

  if (burger && nav) {
    burger.addEventListener("click", () => {
      const open = burger.getAttribute("aria-expanded") === "true";
      burger.setAttribute("aria-expanded", String(!open));
      burger.setAttribute("aria-label", open ? "Открыть меню" : "Закрыть меню");
      nav.classList.toggle("is-open", !open);
    });

    nav.addEventListener("click", (e) => {
      if (e.target.closest("a")) closeNav();
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") closeNav();
    });

    window.addEventListener("resize", () => {
      if (window.innerWidth > 860) closeNav();
    });
  }

  /* ------------------------------------------------ шапка при скролле */
  const header = document.querySelector(".site-header");
  const onScroll = () => {
    if (header) header.classList.toggle("is-scrolled", window.scrollY > 8);
  };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* ------------------------------------------------ активный пункт меню */
  const sections = [...document.querySelectorAll("main section[id]")];
  const navLinks = [...document.querySelectorAll(".nav a")];

  if ("IntersectionObserver" in window && sections.length) {
    const spy = new IntersectionObserver(
      (entries) => {
        const visible = entries.filter((entry) => entry.isIntersecting);
        if (!visible.length) return;
        const id = visible[visible.length - 1].target.id;
        navLinks.forEach((link) => {
          link.classList.toggle("is-active", link.getAttribute("href") === "#" + id);
        });
      },
      { rootMargin: "-45% 0px -50% 0px", threshold: 0 }
    );
    sections.forEach((section) => spy.observe(section));
  }

  /* ------------------------------------------------ появление блоков */
  const revealTargets = [
    ...document.querySelectorAll(
      ".section-head, .card, .stack-group, .stack-note, .price, .faq-item"
    ),
  ];

  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry, i) => {
          if (!entry.isIntersecting) return;
          const el = entry.target;
          const delay = Math.min(i * 60, 240);
          el.style.transitionDelay = delay + "ms";
          el.classList.add("is-visible");
          io.unobserve(el);
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
    );

    revealTargets.forEach((el) => {
      el.classList.add("reveal");
      io.observe(el);
    });
  }

  /* ------------------------------------------------ год в подвале */
  const year = document.getElementById("year");
  if (year) year.textContent = String(new Date().getFullYear());
})();
