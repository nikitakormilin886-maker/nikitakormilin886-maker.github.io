/* Никита Кормилин — сайт-портфолио.
   Без зависимостей: меню, подсветка навигации, анимации появления,
   копирование почты и отправка формы через mailto. */
(() => {
  "use strict";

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
      ".section-head, .card, .case, .step, .stack-group, .stack-note, .price, .faq-item"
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

  /* ------------------------------------------------ копирование почты */
  const copyBtn = document.getElementById("copy-mail");
  const mailLink = document.getElementById("mail-link");

  if (copyBtn && mailLink) {
    copyBtn.addEventListener("click", async () => {
      const email = (mailLink.textContent || "").trim();
      const old = copyBtn.textContent;
      try {
        await navigator.clipboard.writeText(email);
        copyBtn.textContent = "скопировано";
      } catch {
        // старые браузеры и file:// без прав на clipboard
        const tmp = document.createElement("textarea");
        tmp.value = email;
        tmp.style.position = "fixed";
        tmp.style.opacity = "0";
        document.body.appendChild(tmp);
        tmp.select();
        try {
          document.execCommand("copy");
          copyBtn.textContent = "скопировано";
        } catch {
          copyBtn.textContent = "не вышло";
        }
        tmp.remove();
      }
      setTimeout(() => (copyBtn.textContent = old), 1800);
    });
  }

  /* ------------------------------------------------ форма → письмо */
  const form = document.getElementById("contact-form");
  const status = document.getElementById("form-status");

  if (form) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();

      const name = form.elements.name.value.trim();
      const contact = form.elements.contact.value.trim();
      const topic = form.elements.topic.value;
      const message = form.elements.message.value.trim();

      if (!name || !contact) {
        if (status) status.textContent = "Заполните имя и контакт — иначе не смогу ответить.";
        (name ? form.elements.contact : form.elements.name).focus();
        return;
      }

      const to = (mailLink?.textContent || "nickitakormilin@yandex.ru").trim();
      const subject = `Заявка с сайта: ${topic}`;
      const body = [
        `Имя: ${name}`,
        `Контакт: ${contact}`,
        `Задача: ${topic}`,
        "",
        message || "(описание не заполнено)",
        "",
        "— отправлено с сайта-портфолио",
      ].join("\n");

      window.location.href =
        `mailto:${to}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;

      if (status) {
        status.textContent =
          "Открываю почтовый клиент. Если ничего не произошло — напишите в Telegram.";
      }
    });
  }

  /* ------------------------------------------------ год в подвале */
  const year = document.getElementById("year");
  if (year) year.textContent = String(new Date().getFullYear());
})();
