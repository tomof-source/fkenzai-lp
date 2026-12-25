// このLPの計測。会社サイト（f-kenzai.com）で開いたときだけ動き、確認用のページや手元では何も送らない。
// 会社のタグマネージャーが、電話（js_gtm_tel_click）とLINE（js_gtm_line_click）のタップをGA4「公式」へ記録する。
// LPごとの数は、GA4の tel_click・line_click をページのURL（/lp/◯◯/）で分けて見る。
(function () {
  if (location.hostname !== 'f-kenzai.com') return;
  function add(src) { var s = document.createElement('script'); s.async = true; s.src = src; document.head.appendChild(s); }
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
  add('https://www.googletagmanager.com/gtm.js?id=GTM-KSK62JN');
  // いまの /shade/ と同じ広告・解析のタグ（Yahoo!広告、ミエルカ）。Google広告はタグマネージャーの中にある
  window.yjDataLayer = window.yjDataLayer || [];
  window.ytag = function () { window.yjDataLayer.push(arguments); };
  window.ytag({ type: 'ycl_cookie', config: { ycl_use_non_cookie_storage: true } });
  add('https://s.yimg.jp/images/listing/tool/cv/ytag.js');
  window.__fid = window.__fid || [];
  window.__fid.push([761064826]);
  window.__fjsld = 1;
  add('https://hm.mieru-ca.com/service/js/mieruca-hm.js?v=' + Date.now());
})();
