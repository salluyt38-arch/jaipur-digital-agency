(function () {
  const LEADS_KEY = 'jda_leads_v1';
  const OVERRIDES_KEY = 'jda_overrides_v1';
  const WEBHOOK_KEY = 'jda_webhook_url';

  function readJSON(key, fallback) {
    try {
      const raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch {
      return fallback;
    }
  }

  function writeJSON(key, val) {
    localStorage.setItem(key, JSON.stringify(val));
  }

  function esc(str) {
    return String(str || '').replace(/[&<>"']/g, s => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
    }[s]));
  }

  const cfgEl = document.getElementById('clientDefaultConfig');
  if (!cfgEl) return;
  let cfg;
  try {
    cfg = JSON.parse(cfgEl.textContent);
  } catch {
    return;
  }

  const overrides = readJSON(OVERRIDES_KEY, {});
  const ov = overrides[String(cfg.id)] || null;
  if (ov) {
    if (ov.name) cfg.name = ov.name;
    if (ov.tagline) cfg.tagline = ov.tagline;
    if (ov.phone) cfg.phone = String(ov.phone).replace(/\D/g, '').slice(-10) || cfg.phone;
    if (ov.locality) cfg.locality = ov.locality;
    if (ov.hours) cfg.hours = ov.hours;
    if (Array.isArray(ov.services) && ov.services.length > 0) cfg.services = ov.services;
  }

  // Apply active profile details to DOM (ensures overrides take effect immediately on live site)
  const cleanPhone = String(cfg.phone).replace(/\D/g, '').slice(-10);
  document.querySelectorAll('[data-bind="name"]').forEach(el => { el.textContent = cfg.name; });
  document.querySelectorAll('[data-bind="tagline"]').forEach(el => { el.textContent = cfg.tagline; });
  document.querySelectorAll('[data-bind="locality"]').forEach(el => { el.textContent = cfg.locality; });
  document.querySelectorAll('[data-bind="hours"]').forEach(el => { el.textContent = cfg.hours; });
  document.querySelectorAll('[data-bind="phone"]').forEach(el => { el.textContent = '+91 ' + cleanPhone; });
  document.querySelectorAll('a[data-bind-tel]').forEach(el => {
    el.href = 'tel:+91' + cleanPhone;
    if (el.dataset.bindTel === 'full') el.textContent = '📞 Call +91 ' + cleanPhone;
  });

  const baseWaText = `Hello ${cfg.name}, I viewed your website on Jaipur Digital Agency and want details for ${cfg.category} in ${cfg.locality}.`;
  document.querySelectorAll('a[data-bind-wa]').forEach(el => {
    el.href = `https://wa.me/91${cleanPhone}?text=${encodeURIComponent(baseWaText)}`;
  });

  // Render exact client services & filter tabs
  const offerGrid = document.getElementById('offerGrid');
  const filterTabs = document.getElementById('filterTabs');
  const choiceSelect = document.getElementById('custChoice');

  function renderServices(list) {
    if (!offerGrid || !Array.isArray(list) || !list.length) return;
    offerGrid.innerHTML = list.map(item => {
      const grp = item.group || 'General';
      const title = item.title || 'Custom Service';
      const price = item.price || 'On Enquiry';
      const desc = item.desc || '';
      const qMsg = `Hi ${cfg.name}, please share details & pricing for: ${title}`;
      return `
        <article class="offer-card" data-group="${esc(grp)}">
          <div class="offer-head">
            <h3>${esc(title)}</h3>
            <span class="offer-price">${esc(price)}</span>
          </div>
          <p>${esc(desc)}</p>
          <a href="https://wa.me/91${cleanPhone}?text=${encodeURIComponent(qMsg)}" target="_blank" class="offer-link">Enquire on WhatsApp →</a>
        </article>`;
    }).join('');

    if (filterTabs) {
      const groups = ['All', ...new Set(list.map(s => s.group || 'General'))];
      filterTabs.innerHTML = groups.map((g, idx) =>
        `<button type="button" class="ftab ${idx === 0 ? 'active' : ''}" data-filter="${esc(g)}">${esc(g === 'All' ? 'All Services' : g)}</button>`
      ).join('');
      bindFilterTabs();
    }

    if (choiceSelect) {
      choiceSelect.innerHTML = list.map(s =>
        `<option value="${esc(s.title)}">${esc(s.title)}${s.price ? ' (' + esc(s.price) + ')' : ''}</option>`
      ).join('');
    }
  }

  function bindFilterTabs() {
    document.querySelectorAll('.ftab').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.ftab').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const f = btn.dataset.filter;
        document.querySelectorAll('.offer-card').forEach(card => {
          card.style.display = (f === 'All' || f === 'all' || card.dataset.group === f) ? 'flex' : 'none';
        });
      });
    });
  }

  if (ov && Array.isArray(ov.services) && ov.services.length > 0) {
    renderServices(cfg.services);
    const badgeHost = document.getElementById('customServiceBadge');
    if (badgeHost) badgeHost.style.display = 'inline-block';
  } else {
    bindFilterTabs();
  }

  // Lead Capture Form Handler -> Local Admin CRM + Optional Google Sheet Webhook + WhatsApp
  const form = document.getElementById('waBookingForm');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      const custName = (document.getElementById('custName')?.value || '').trim();
      const custPhone = (document.getElementById('custPhone')?.value || '').trim();
      const interest = (document.getElementById('custChoice')?.value || '').trim();
      const note = (document.getElementById('custNote')?.value || '').trim();

      const lead = {
        id: 'LD-' + Date.now() + '-' + Math.floor(Math.random() * 900 + 100),
        clientId: String(cfg.id),
        clientName: cfg.name,
        category: cfg.category,
        locality: cfg.locality,
        clientPhone: cleanPhone,
        customerName: custName,
        customerPhone: custPhone,
        interest: interest,
        note: note || 'Enquiry submitted from website',
        status: 'New',
        createdAt: new Date().toISOString()
      };

      const leads = readJSON(LEADS_KEY, []);
      leads.unshift(lead);
      writeJSON(LEADS_KEY, leads);

      const webhookUrl = (localStorage.getItem(WEBHOOK_KEY) || '').trim();
      if (webhookUrl) {
        try {
          fetch(webhookUrl, {
            method: 'POST',
            mode: 'no-cors',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(lead)
          }).catch(() => {});
        } catch {}
      }

      const confirmBox = document.getElementById('leadConfirmBox');
      if (confirmBox) {
        confirmBox.style.display = 'block';
      }

      const msg = `Hello ${cfg.name}, New Website Lead!\nName: ${custName}\nPhone: ${custPhone}\nService: ${interest}\nNote: ${note || 'Please call back'}`;
      window.open(`https://wa.me/91${cleanPhone}?text=${encodeURIComponent(msg)}`, '_blank');
      form.reset();
    });
  }

  const calcArea = document.getElementById('calcArea');
  const calcTier = document.getElementById('calcTier');
  const calcResult = document.getElementById('calcResult');
  function updateCalc() {
    if (!calcArea || !calcTier || !calcResult) return;
    const total = Math.max(0, parseFloat(calcArea.value) || 0) * (parseFloat(calcTier.value) || 0);
    calcResult.textContent = '₹' + Math.round(total).toLocaleString('en-IN');
  }
  if (calcArea && calcTier) {
    calcArea.addEventListener('input', updateCalc);
    calcTier.addEventListener('change', updateCalc);
    updateCalc();
  }
})();
