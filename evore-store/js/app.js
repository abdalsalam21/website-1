/* ÉVORE — shared data and logic for every page. */

/* ===== EDIT YOUR CONTACT DETAILS HERE ===== */
const SITE = {
  phone: '+7 (000) 000-00-00',
  whatsapp: '70000000000',          // digits only, with country code
  email: 'info@example.com',
  address: 'Москва, ул. Примерная, 1',
  hours: 'Ежедневно 11:00–21:00',
  freeShipping: 15000,             // free delivery from this amount (₽)
  shippingPrice: 590,
  returnDays: 14,                  // return period in days
};
/* ========================================== */

const COL = {
  black: ['Чёрный', '#151515'], white: ['Белый', '#F4F3EF'], ivory: ['Слоновая кость', '#ECE6DA'],
  navy: ['Тёмно-синий', '#1F2A44'], brown: ['Коричневый', '#5A3B2A'], beige: ['Бежевый', '#CBB598'],
  charcoal: ['Графит', '#3A3A3C'], grey: ['Серый меланж', '#A9A9A6'], olive: ['Оливковый', '#5B5E3C'],
  indigo: ['Индиго', '#2E3D5C'], sand: ['Песочный', '#CDBA9A'], tobacco: ['Табачный', '#7A5A36'],
};
const TOP = ['XS', 'S', 'M', 'L', 'XL'];
const BOTTOM = ['28', '30', '32', '34', '36'];

const PRODUCTS = [
  { id: 'p08', name: 'Шерстяное пальто «Ателье»', cat: 'Пальто', group: 'Верхняя одежда', price: 49900, badge: 'Новинка', rating: 4.9, reviews: 58, sizes: TOP,
    colors: { black: 'evore-overcoat-black', ivory: 'evore-overcoat-ivory', brown: 'evore-overcoat-brown', beige: 'evore-overcoat-beige', navy: 'evore-overcoat-navy' },
    desc: 'Пальто прямого кроя из плотной итальянской шерсти с добавлением кашемира. Мягкие плечи, потайная застёжка, два прорезных кармана и шёлковая подкладка. Длина ниже колена.',
    care: '80% шерсть, 20% кашемир; подкладка — 100% шёлк. Только сухая чистка. Хранить на широких плечиках.' },
  { id: 'p06', name: 'Кожаная косуха', cat: 'Кожаные куртки', group: 'Верхняя одежда', price: 64900, badge: 'Новинка', rating: 4.9, reviews: 87, sizes: TOP,
    colors: { black: 'evore-p06-black' },
    desc: 'Классическая косуха из мягкой кожи ягнёнка с асимметричной молнией, металлической фурнитурой и стёганой подкладкой.',
    care: '100% кожа ягнёнка; подкладка — вискоза. Профессиональная чистка кожи.' },
  { id: 'p05', name: 'Куртка-бомбер', cat: 'Куртки', group: 'Верхняя одежда', price: 24900, badge: 'Новинка', rating: 4.7, reviews: 64, sizes: TOP,
    colors: { olive: 'evore-p05-olive' },
    desc: 'Лёгкий бомбер из плотного нейлона с трикотажными манжетами и воротником. Утеплитель — тонкий синтепон, подходит для межсезонья.',
    care: '100% полиамид. Деликатная стирка при 30 °C.' },
  { id: 'p07', name: 'Джинсовая куртка', cat: 'Джинсовые куртки', group: 'Деним', price: 17900, rating: 4.6, reviews: 120, sizes: TOP,
    colors: { indigo: 'evore-p07-indigo' },
    desc: 'Куртка из жёсткого селвидж-денима с нагрудными карманами. Со временем садится по фигуре и приобретает индивидуальные потёртости.',
    care: '100% хлопок. Стирка при 30 °C наизнанку.' },
  { id: 'p15', name: 'Шерстяной костюм-двойка', cat: 'Костюмы', group: 'Костюмы', price: 84900, rating: 4.9, reviews: 45, sizes: TOP,
    colors: { navy: 'evore-p15-navy' },
    desc: 'Однобортный пиджак и брюки из тонкой шерсти super 120s. Мягкая конструкция плеча и полуподкладка для комфорта весь день.',
    care: '100% шерсть. Только сухая чистка.' },
  { id: 'p11', name: 'Шерстяные брюки со складками', cat: 'Классические брюки', group: 'Брюки', price: 19900, rating: 4.8, reviews: 66, sizes: BOTTOM,
    colors: { charcoal: 'evore-p11-charcoal' },
    desc: 'Брюки со стрелками и двумя складками у пояса. Свободная посадка в бёдрах и прямой силуэт к низу.',
    care: '98% шерсть, 2% эластан. Сухая чистка.' },
  { id: 'p09', name: 'Прямые джинсы из селвиджа', cat: 'Джинсы', group: 'Деним', price: 15900, badge: 'Хит продаж', rating: 4.7, reviews: 509, sizes: BOTTOM,
    colors: { indigo: 'evore-p09-indigo' },
    desc: 'Прямые джинсы из японского селвидж-денима плотностью 14 oz. Классическая средняя посадка.',
    care: '100% хлопок. Первая стирка — не раньше чем через месяц носки.' },
  { id: 'p10', name: 'Брюки-карго', cat: 'Брюки-карго', group: 'Брюки', price: 13900, rating: 4.5, reviews: 77, sizes: BOTTOM,
    colors: { olive: 'evore-p10-olive' },
    desc: 'Брюки-карго из плотного хлопкового твила с объёмными боковыми карманами и регулируемым низом.',
    care: '100% хлопок. Стирка при 40 °C.' },
  { id: 'p12', name: 'Льняные шорты', cat: 'Шорты', group: 'Брюки', price: 6900, was: 8900, badge: 'Скидка', rating: 4.4, reviews: 41, sizes: BOTTOM,
    colors: { sand: 'evore-p12-sand' },
    desc: 'Шорты из стираного льна на поясе с кулиской. Длина до колена.',
    care: '100% лён. Стирка при 30 °C.' },
  { id: 'p13', name: 'Оксфордская рубашка', cat: 'Рубашки', group: 'Рубашки', price: 10900, badge: 'Хит продаж', rating: 4.8, reviews: 264, sizes: TOP,
    colors: { white: 'evore-p13-white' },
    desc: 'Рубашка из хлопкового оксфорда с воротником на пуговицах. Подходит и под пиджак, и на каждый день.',
    care: '100% хлопок. Стирка при 40 °C.' },
  { id: 'p14', name: 'Вельветовая рубашка-куртка', cat: 'Рубашки', group: 'Рубашки', price: 14900, badge: 'Новинка', rating: 4.6, reviews: 38, sizes: TOP,
    colors: { tobacco: 'evore-p14-tobacco' },
    desc: 'Рубашка-куртка из мягкого вельвета в мелкий рубчик с двумя нагрудными карманами.',
    care: '100% хлопок. Стирка при 30 °C наизнанку.' },
  { id: 'p02', name: 'Поло из трикотажа пике', cat: 'Поло', group: 'База', price: 8900, rating: 4.7, reviews: 140, sizes: TOP,
    colors: { navy: 'evore-p02-navy' },
    desc: 'Поло из мерсеризованного хлопкового пике с трикотажным воротником.',
    care: '100% хлопок. Стирка при 30 °C.' },
  { id: 'p01', name: 'Базовая хлопковая футболка', cat: 'Футболки', group: 'База', price: 4500, badge: 'Хит продаж', rating: 4.8, reviews: 312, sizes: TOP,
    colors: { white: 'evore-p01-white' },
    desc: 'Футболка из плотного органического хлопка 220 г/м² с аккуратной горловиной, которая не растягивается.',
    care: '100% органический хлопок. Стирка при 30 °C.' },
  { id: 'p03', name: 'Плотное худи', cat: 'Худи', group: 'Трикотаж', price: 11900, badge: 'Хит продаж', rating: 4.9, reviews: 421, sizes: TOP,
    colors: { charcoal: 'evore-p03-charcoal' },
    desc: 'Худи из плотного футера с начёсом, карманом-кенгуру и двойным капюшоном.',
    care: '100% хлопок. Стирка при 30 °C наизнанку.' },
  { id: 'p04', name: 'Свитшот с круглым вырезом', cat: 'Свитшоты', group: 'Трикотаж', price: 9500, rating: 4.6, reviews: 98, sizes: TOP,
    colors: { grey: 'evore-p04-grey' },
    desc: 'Свитшот из петельного футера свободного кроя с рибаной на манжетах и поясе.',
    care: '100% хлопок. Стирка при 30 °C.' },
];
const byId = id => PRODUCTS.find(p => p.id === id);
const keys = p => Object.keys(p.colors);
const imgOf = (p, c) => 'img/' + (p.colors[c] || p.colors[keys(p)[0]]) + '.jpg';
const rub = n => n.toLocaleString('ru-RU') + ' ₽';
const esc = s => String(s).replace(/[&<>"']/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]));
const plural = (n, a, b, c) => (n % 10 === 1 && n % 100 !== 11) ? a : (n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20)) ? b : c;

/* ===== storage (cart & wishlist live in this browser) ===== */
const store = {
  get(k, d) { try { const v = localStorage.getItem('evore_' + k); return v ? JSON.parse(v) : d; } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem('evore_' + k, JSON.stringify(v)); } catch (e) { /* private mode */ } },
};
const Cart = {
  items() { return store.get('cart', []).filter(i => byId(i.id)); },
  save(items) { store.set('cart', items); updateCounts(); },
  add(id, color, size, qty = 1) {
    const items = this.items(); const f = items.find(i => i.id === id && i.color === color && i.size === size);
    if (f) f.qty = Math.min(9, f.qty + qty); else items.push({ id, color, size, qty });
    this.save(items);
  },
  count() { return this.items().reduce((a, i) => a + i.qty, 0); },
  subtotal() { return this.items().reduce((a, i) => a + byId(i.id).price * i.qty, 0); },
};
const Wish = {
  ids() { return store.get('wish', []).filter(byId); },
  has(id) { return this.ids().includes(id); },
  toggle(id) { const w = this.ids(); const i = w.indexOf(id); if (i >= 0) w.splice(i, 1); else w.push(id); store.set('wish', w); updateCounts(); return i < 0; },
};

/* ===== icons ===== */
const I = {
  search: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>',
  heart: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/></svg>',
  user: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>',
  bag: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l-1 13H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
  menu: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
  chat: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1.5-4A8 8 0 1 1 9 19.5L4 20z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5"/></svg>',
};

/* ===== header & footer ===== */
function renderChrome(active) {
  const links = [['shop.html?sort=new', 'Новинки', 'new'], ['shop.html', 'Каталог', 'shop'], ['shop.html?group=' + encodeURIComponent('Верхняя одежда'), 'Верхняя одежда', 'outer'], ['about.html', 'О бренде', 'about']];
  const nav = links.map(([h, t, k]) => `<a class="nl${k === active ? ' on' : ''}" href="${h}"${k === active ? ' aria-current="page"' : ''}>${t}</a>`).join('');
  const h = document.getElementById('site-header');
  h.innerHTML = `<div class="ann">Бесплатная доставка от ${rub(SITE.freeShipping)} · Примерка перед оплатой</div>
  <div class="site-header"><div class="hd">
    <nav class="nav" aria-label="Основное меню">${nav}</nav>
    <button class="ib burger" id="burger" aria-label="Меню" aria-expanded="false">${I.menu}</button>
    <a class="logo" href="index.html" aria-label="ÉVORE — на главную">ÉVORE</a>
    <div class="icons">
      <button class="ib" id="searchBtn" aria-label="Поиск" aria-expanded="false">${I.search}</button>
      <a class="ib" href="cart.html#wishlist" aria-label="Избранное">${I.heart}<span class="cnt dark" data-count="wish"></span></a>
      <a class="ib hide-m" href="about.html#contact" aria-label="Связаться с нами">${I.user}</a>
      <a class="ib" href="cart.html" aria-label="Корзина">${I.bag}<span class="cnt" data-count="cart"></span></a>
    </div></div>
    <div class="search-bar" id="searchBar"><form action="shop.html" role="search"><label class="sr" for="q">Поиск</label><input id="q" name="q" type="search" placeholder="Поиск: пальто, джинсы, кашемир…"><button class="btn btn-d" type="submit">Найти</button></form></div>
    <nav class="mnav" id="mnav" aria-label="Мобильное меню">${links.map(([h, t]) => `<a href="${h}">${t}</a>`).join('')}<a href="cart.html">Корзина</a><a href="about.html#contact">Контакты</a></nav>
  </div>`;
  const tog = (btn, el) => { btn.addEventListener('click', () => { const o = el.classList.toggle('open'); btn.setAttribute('aria-expanded', o); if (o) { const i = el.querySelector('input'); if (i) i.focus(); } }); };
  tog(document.getElementById('burger'), document.getElementById('mnav'));
  tog(document.getElementById('searchBtn'), document.getElementById('searchBar'));

  const f = document.getElementById('site-footer');
  f.innerHTML = `<footer class="site-footer"><div class="fcols">
    <div><span class="logo" style="color:var(--bg);font-size:26px">ÉVORE</span><p style="line-height:1.7">Одежда вне сезонов и трендов.</p></div>
    <nav aria-label="Каталог"><b>Каталог</b><a href="shop.html?sort=new">Новинки</a><a href="shop.html?group=${encodeURIComponent('Верхняя одежда')}">Верхняя одежда</a><a href="shop.html?group=${encodeURIComponent('Деним')}">Деним</a><a href="shop.html?sale=1">Распродажа</a></nav>
    <nav aria-label="Покупателям"><b>Покупателям</b><a href="about.html#faq">Доставка и оплата</a><a href="about.html#faq">Возврат</a><a href="product.html?id=p08#size">Таблица размеров</a><a href="cart.html">Корзина</a></nav>
    <div><b>Контакты</b><a href="tel:${SITE.phone.replace(/[^+\d]/g, '')}">${esc(SITE.phone)}</a><a href="mailto:${esc(SITE.email)}">${esc(SITE.email)}</a><a href="https://wa.me/${SITE.whatsapp}" target="_blank" rel="noopener">WhatsApp</a><span>${esc(SITE.address)}</span></div>
  </div><div class="fbot"><span>© ${new Date().getFullYear()} ÉVORE. Все права защищены.</span><span>Цены указаны в рублях</span></div></footer>
  <a class="wa" href="https://wa.me/${SITE.whatsapp}" target="_blank" rel="noopener" aria-label="Написать в WhatsApp">${I.chat}</a>
  <div class="toast" id="toast" role="status" aria-live="polite"></div>`;
  updateCounts();
}
function updateCounts() {
  document.querySelectorAll('[data-count="cart"]').forEach(e => { const n = Cart.count(); e.textContent = n || ''; });
  document.querySelectorAll('[data-count="wish"]').forEach(e => { const n = Wish.ids().length; e.textContent = n || ''; });
}
let toastT;
function toast(html) {
  const t = document.getElementById('toast'); if (!t) return;
  t.innerHTML = html; t.classList.add('show'); clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('show'), 3200);
}

/* ===== product card ===== */
function cardHTML(p, i = 0) {
  const k = keys(p); const c = k[0];
  const tag = p.badge ? `<span class="tag${p.badge === 'Скидка' ? ' sale' : ''}">${p.badge}</span>` : '';
  const sw = k.map((key, j) => `<button class="sw${j === 0 ? ' on' : ''}" data-color="${key}" style="background:${COL[key][1]}" aria-label="${COL[key][0]}" aria-pressed="${j === 0}"></button>`).join('');
  return `<article class="card" data-id="${p.id}" style="animation-delay:${(i % 8) * 0.05}s">
    <div style="position:relative">
      <a class="ph" href="product.html?id=${p.id}&c=${c}" aria-label="${esc(p.name)}">${tag}<img src="${imgOf(p, c)}" alt="${esc(p.name)}, ${COL[c][0].toLowerCase()}" loading="lazy" width="747" height="1023"></a>
      <button class="wish${Wish.has(p.id) ? ' on' : ''}" data-wish aria-label="В избранное" aria-pressed="${Wish.has(p.id)}">${I.heart}</button>
      <button class="quick" data-quick>Быстро в корзину</button>
    </div>
    <div class="meta"><div><p class="cat">${p.cat}</p><a class="nm" href="product.html?id=${p.id}&c=${c}">${esc(p.name)}</a><p class="rt">★ ${p.rating} · ${p.reviews} ${plural(p.reviews, 'отзыв', 'отзыва', 'отзывов')}</p></div>
    <div><p class="price${p.was ? ' sale' : ''}">${rub(p.price)}</p>${p.was ? `<p class="was">${rub(p.was)}</p>` : ''}</div></div>
    <div class="sws">${sw}<small data-cname>${COL[c][0]}</small></div>
  </article>`;
}
/* one delegated handler for every card on the page */
document.addEventListener('click', e => {
  const card = e.target.closest('.card'); if (!card) return;
  const p = byId(card.dataset.id); if (!p) return;
  const sw = e.target.closest('.sw');
  if (sw && card.contains(sw)) {
    const c = sw.dataset.color; const img = card.querySelector('.ph img');
    img.classList.remove('fade-in'); void img.offsetWidth; img.src = imgOf(p, c); img.alt = p.name + ', ' + COL[c][0].toLowerCase(); img.classList.add('fade-in');
    card.querySelectorAll('.sw').forEach(s => { s.classList.toggle('on', s === sw); s.setAttribute('aria-pressed', s === sw); });
    card.querySelector('[data-cname]').textContent = COL[c][0];
    card.querySelectorAll('a[href*="product.html"]').forEach(a => a.href = `product.html?id=${p.id}&c=${c}`);
    card.dataset.color = c;
  }
  if (e.target.closest('[data-wish]')) {
    const b = e.target.closest('[data-wish]'); const on = Wish.toggle(p.id);
    b.classList.toggle('on', on); b.setAttribute('aria-pressed', on);
    toast(on ? `«${esc(p.name)}» в избранном <a href="cart.html#wishlist">Открыть</a>` : 'Удалено из избранного');
  }
  if (e.target.closest('[data-quick]')) {
    const c = card.dataset.color || keys(p)[0]; const size = p.sizes[Math.floor(p.sizes.length / 2)];
    Cart.add(p.id, c, size);
    toast(`Добавлено: ${esc(p.name)}, ${size} <a href="cart.html">В корзину →</a>`);
  }
});
