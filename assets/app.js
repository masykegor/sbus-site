(function () {
  var RU = document.documentElement.lang === 'ru';
  var T = RU ? { consent: 'Подтвердите согласие на обработку данных.', tel: 'Укажите, пожалуйста, номер телефона.', fail: 'Не удалось отправить. Позвоните нам или напишите в мессенджер.', net: 'Ошибка сети. Позвоните нам или напишите в мессенджер.', ty: '/ru/thank-you/' } : { consent: 'Підтвердіть згоду на обробку даних.', tel: 'Вкажіть, будь ласка, номер телефону.', fail: 'Не вдалося надіслати. Зателефонуйте нам або напишіть у месенджер.', net: 'Помилка мережі. Зателефонуйте нам або напишіть у месенджер.', ty: '/thank-you/' };
  var KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'fbclid'];
  var q = new URLSearchParams(location.search);
  KEYS.forEach(function (k) {
    var v = q.get(k);
    if (v) { try { sessionStorage.setItem(k, v); } catch (e) {} }
  });

  // Prefill the order form from the home search (?from=..&to=..&date=..&seats=..)
  ['from', 'to', 'date', 'seats'].forEach(function (k) {
    var v = q.get(k);
    var el = document.querySelector('form.lead [name="' + k + '"]');
    if (!v || !el) return;
    if (el.tagName === 'SELECT') {
      for (var i = 0; i < el.options.length; i++) {
        if (el.options[i].text === v) { el.selectedIndex = i; break; }
      }
    } else { el.value = v; }
  });

  document.querySelectorAll('form.lead').forEach(function (form) {
    var msg = form.querySelector('.lead-msg');
    var btn = form.querySelector('button[type="submit"]');
    function show(text, ok) {
      if (!msg) return;
      msg.textContent = text;
      msg.className = 'lead-msg' + (ok ? ' ok' : '');
      msg.hidden = false;
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var data = {};
      new FormData(form).forEach(function (v, k) { data[k] = String(v); });
      var consent = form.querySelector('[name="consent"]');
      if (consent && !consent.checked) { show(T.consent, false); return; }
      if (!data.tel || data.tel.replace(/\D/g, '').length < 7) { show(T.tel, false); return; }
      data.page = location.pathname;
      data.lang = RU ? 'ru' : 'uk';
      KEYS.forEach(function (k) {
        var v = '';
        try { v = sessionStorage.getItem(k) || ''; } catch (e2) {}
        if (v) data[k] = v;
      });
      if (btn) btn.disabled = true;
      fetch('/api/lead', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok && j.ok }; }); })
        .then(function (res) {
          if (res.ok) { location.href = T.ty; return; }
          show(T.fail, false);
          if (btn) btn.disabled = false;
        })
        .catch(function () {
          show(T.net, false);
          if (btn) btn.disabled = false;
        });
    });
  });
})();
