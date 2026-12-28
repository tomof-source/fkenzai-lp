// このLPの計測。会社サイト（f-kenzai.com）で開いたときだけ動き、確認用のページや手元では何も送らない。
// 会社のタグマネージャーが、電話（js_gtm_tel_click）とLINE（js_gtm_line_click）のタップをGA4「公式」へ記録する。
// LPごとの数は、GA4の tel_click・line_click をページのURL（/lp/◯◯/）で分けて見る。
(function () {
  if (location.hostname !== 'f-kenzai.com') return;
  function add(src) { var s = document.createElement('script'); s.async = true; s.src = src; document.head.appendChild(s); }
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
  add('https://www.googletagmanager.com/gtm.js?id=GTM-KSK62JN');
})();
