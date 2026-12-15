# Сайт-портфолио: NIL

Одностраничный сайт для продвижения услуг: разработка сайтов, Telegram- и MAX-ботов,
игр, десктопных и веб-приложений.

Без сборщика и зависимостей: три файла, открывается двойным щелчком. Готов к GitHub Pages,
Netlify, Cloudflare Pages или обычному хостингу на VPS.

**Живой сайт:** https://nikitakormilin886-maker.github.io/

## Что внутри

```
dev-site/
├─ index.html            вся страница: тексты, секции, SEO-разметка
├─ assets/
│  ├─ styles.css         дизайн, адаптив, анимации
│  ├─ app.js             меню, подсветка навигации, форма, копирование почты
│  ├─ favicon.svg        иконка сайта
│  ├─ og-cover.svg       исходник картинки для превью
│  ├─ og-cover.png       превью 1200×630 для Telegram и соцсетей
│  ├─ promo-banner.png   рекламный баннер 1200×630 для постов и анонсов
│  └─ story-banner.png   вертикальный баннер 1080×1920 для сторис
├─ tools/
│  ├─ brand.py           палитра, шрифты, свечение, иконки для баннеров
│  ├─ make_og_cover.py   пересборка og-cover.png
│  ├─ make_promo_banner.py пересборка promo-banner.png
│  └─ make_story_banner.py пересборка story-banner.png
└─ README.md
```

Секции: первый экран → услуги (6 карточек в две колонки: сайты, боты, игры на Unity/Unreal, десктоп на C#/Python) → кейсы (2 проекта) →
процесс (4 шага) → стек → цены → вопросы → контакты с формой → подвал.

Превью для мессенджеров — `assets/og-cover.png` (1200×630, PNG). Если правите
композицию, обновите `og-cover.svg` и пересоберите PNG: `python tools/make_og_cover.py`
(нужен Pillow).

Рекламный баннер — `assets/promo-banner.png` (1200×630): пять направлений — сайты,
боты, игры, веб-приложения, десктоп. Пересборка: `python tools/make_promo_banner.py`.

Баннер для сторис — `assets/story-banner.png` (1080×1920). Контент держится в
безопасной зоне: сверху и снизу остаются поля под интерфейс Telegram.
Пересборка: `python tools/make_story_banner.py`.

## Запуск локально

```powershell
cd dev-site
python -m http.server 8080
```

Открой http://localhost:8080. Можно и просто открыть `index.html` — всё работает,
кроме копирования почты в некоторых браузерах (там есть запасной вариант).

## Контакты и адрес

Контакты уже проставлены в `index.html` (секция `#contact`):

| Что | Значение |
|---|---|
| Telegram | `@Nikitka21` → `t.me/Nikitka21` |
| MAX | профиль `max.ru/u/f9LH…OFT8` |
| Email | `nickitakormilin@yandex.ru` |
| GitHub | `github.com/nikitakormilin886-maker` |
| Адрес сайта | `https://nikitakormilin886-maker.github.io/` |

Если меняете логин в Telegram/MAX или покупаете домен — обновите ссылки и текст в секции
`#contact`, а также `canonical`, `og:url`, `og:image` и JSON-LD в `<head>`.

Цены и сроки лежат в секции `#pricing` и на первом экране — держите их в согласии с тем,
что говорите голосом.

Важно: в тексте кейсов указаны только реальные проекты («Прайс-хаб» и мини-приложение
заказов). Если добавляете чужие работы — согласуйте публикацию и не приписывайте
себе чужой код.

## Форма заявки

Сейчас форма **не отправляет данные на сервер**: она собирает письмо и открывает
почтовый клиент через `mailto:`. Это честно и не требует бэкенда, но на телефоне
без настроенной почты может не сработать — поэтому рядом всегда есть Telegram и MAX.

Варианты, если нужна настоящая отправка:

1. **Formspree / Getform** — вставьте их `action` в `<form>` и уберите `preventDefault`
   из `app.js`. Бесплатного лимита хватает для портфолио.
2. **Свой бот** — форма шлёт `fetch` на ваш FastAPI-эндпоинт, тот пересылает заявку
   в Telegram/MAX. Логично, если хотите показать, что умеете и бэкенд.
3. **Netlify Forms** — если деплоите на Netlify: добавьте `data-netlify="true"`.

## Публикация

**GitHub Pages**

```powershell
git init
git add .
git commit -m "Сайт-портфолио"
git branch -M main
git remote add origin https://github.com/nikitakormilin886-maker/nikitakormilin886-maker.github.io.git
git push -u origin main
```

Репозиторий `nikitakormilin886-maker.github.io` открывается по адресу
`https://nikitakormilin886-maker.github.io`. GitHub Pages уже включён: ветка `main`, корень.
Для обычного репозитория включите Pages в Settings → Pages → Deploy from branch.

### Свой домен

Домен покупается отдельно (reg.ru, Timeweb, Namecheap). Для этого сайта подойдёт
короткий `.dev` или `.ru`; `.dev` работает только по HTTPS — GitHub Pages его выдаёт сам.

1. В панели регистратора откройте DNS-записи домена и добавьте:

   | Тип | Имя | Значение |
   |---|---|---|
   | A | `@` | `185.199.108.153` |
   | A | `@` | `185.199.109.153` |
   | A | `@` | `185.199.110.153` |
   | A | `@` | `185.199.111.153` |
   | AAAA | `@` | `2606:50c0:8000::153` |
   | AAAA | `@` | `2606:50c0:8000::154` |
   | AAAA | `@` | `2606:50c0:8000::155` |
   | AAAA | `@` | `2606:50c0:8000::156` |
   | CNAME | `www` | `nikitakormilin886-maker.github.io` |

2. В GitHub: Settings → Pages → Custom domain → вписать домен → Save.
   GitHub сам создаст в репозитории файл `CNAME` — коммитить его вручную не нужно.

3. Дождаться проверки DNS (обычно 10–60 минут, иногда до 24 часов) и включить
   **Enforce HTTPS**. Сертификат Let's Encrypt выпускается автоматически.

4. После переключения обновить в `index.html` адрес в `<link rel="canonical">`,
   `og:url`, `og:image` и JSON-LD, а также ссылку на живой сайт в этом README.

**Netlify** — перетащите папку `dev-site` на app.netlify.com/drop. Домен и HTTPS
подключаются в панели.

**VPS** — положите файлы в `/var/www/site`, добавьте конфиг nginx:

```nginx
server {
    listen 80;
    server_name example.com;
    root /var/www/site;
    index index.html;
    location / { try_files $uri $uri/ /index.html; }
}
```

HTTPS — через `certbot --nginx`.

## Как менять дизайн

Все цвета и радиусы — в `:root` в начале `assets/styles.css`:

```css
--bg: #0a0b0d;        /* фон */
--accent: #c9f26b;    /* акцент (кнопки, ссылки) */
--radius: 18px;
```

Поменяли `--accent` — перекрасился весь сайт, включая свечения и кнопки.
Шрифты системные (Segoe UI), поэтому сайт не зависит от Google Fonts и грузится
мгновенно. Если нужен свой шрифт — подключите его в `index.html` и замените `--font`.

## Чек-лист перед отправкой клиентам

- [ ] Контакты Telegram / MAX / GitHub открываются
- [ ] Проверены ссылки Telegram / MAX / GitHub
- [ ] Указан реальный домен в canonical и OG-тегах
- [ ] Цены и сроки совпадают с тем, что говорите голосом
- [ ] Открыли сайт на телефоне: меню, форма, кнопки
- [ ] Прогнали Lighthouse (в Chrome DevTools) — цели: 90+ по всем пунктам
- [ ] Добавили сайт в описание профиля Telegram/MAX и в резюме

## Мелочи, которые уже сделаны

- Адаптив от 360 px, мобильное меню с закрытием по Esc и клику по ссылке
- Появление блоков при скролле, отключается при `prefers-reduced-motion`
- Подсветка активного раздела в меню
- Копирование почты в буфер с запасным вариантом
- SEO: title, description, Open Graph, JSON-LD `ProfessionalService`
- Доступность: skip-ссылка, `aria`-атрибуты, видимый фокус, семантические теги
- Никаких внешних библиотек и трекеров — только HTML, CSS, JS
