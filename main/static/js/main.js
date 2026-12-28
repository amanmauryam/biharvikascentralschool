/* Bihar Vikas Central School - Main JS */
(function () {
  'use strict';

  // Mobile navigation
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.getElementById('main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var expanded = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!expanded));
      nav.classList.toggle('open', !expanded);
    });
    nav.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        toggle.setAttribute('aria-expanded', 'false');
        nav.classList.remove('open');
      });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        toggle.setAttribute('aria-expanded', 'false');
        nav.classList.remove('open');
        toggle.focus();
      }
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 900) {
        toggle.setAttribute('aria-expanded', 'false');
        nav.classList.remove('open');
      }
    });
  }

  // Footer year
  var yearEl = document.getElementById('current-year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  // Generic filter helper
  function setupFilters(containerSelector, itemSelector, attr) {
    var container = document.querySelector(containerSelector);
    if (!container) return;
    var buttons = container.querySelectorAll('.filter-btn[data-filter]');
    var items = document.querySelectorAll(itemSelector);
    if (!buttons.length || !items.length) return;
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var filter = btn.getAttribute('data-filter');
        buttons.forEach(function (b) { b.classList.toggle('active', b === btn); b.setAttribute('aria-pressed', String(b === btn)); });
        items.forEach(function (item) {
          var val = item.getAttribute(attr);
          var show = filter === 'all' || val === filter;
          item.style.display = show ? '' : 'none';
        });
      });
    });
  }

  setupFilters('[data-filter-group="gallery"]', '.gallery-item[data-category]', 'data-category');
  setupFilters('[data-filter-group="notices"]', '.notice-card[data-category]', 'data-category');
  setupFilters('[data-filter-group="blog"]', '.blog-item[data-category]', 'data-category');

  // Lightbox
  var lightbox = document.getElementById('lightbox');
  if (lightbox) {
    var lbImg = document.getElementById('lightbox-img');
    var lbPlaceholder = document.getElementById('lightbox-placeholder');
    var lbTitle = document.getElementById('lightbox-title');
    var lbDesc = document.getElementById('lightbox-desc');
    var lbClose = lightbox.querySelector('.lightbox-close');
    var lastFocus = null;

    function openLightbox(card) {
      lastFocus = card;
      var title = card.getAttribute('data-title') || '';
      var desc = card.getAttribute('data-desc') || '';
      var img = card.getAttribute('data-image') || '';
      var alt = card.getAttribute('data-alt') || title;
      lbTitle.textContent = title;
      lbDesc.textContent = desc;
      if (img) {
        lbImg.src = img;
        lbImg.alt = alt;
        lbImg.style.display = 'block';
        lbPlaceholder.style.display = 'none';
      } else {
        lbImg.removeAttribute('src');
        lbImg.alt = '';
        lbImg.style.display = 'none';
        lbPlaceholder.style.display = 'flex';
        lbPlaceholder.querySelector('span').textContent = title ? title + ' — photo to be provided by the school.' : 'Photo to be provided by the school.';
      }
      lightbox.classList.add('open');
      lightbox.setAttribute('aria-hidden', 'false');
      document.body.style.overflow = 'hidden';
      lbClose.focus();
    }
    function closeLightbox() {
      lightbox.classList.remove('open');
      lightbox.setAttribute('aria-hidden', 'true');
      document.body.style.overflow = '';
      if (lastFocus) lastFocus.focus();
    }

    document.querySelectorAll('.gallery-card[data-lightbox]').forEach(function (card) {
      card.addEventListener('click', function () { openLightbox(card); });
    });
    lbClose.addEventListener('click', closeLightbox);
    lightbox.addEventListener('click', function (e) {
      if (e.target === lightbox) closeLightbox();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && lightbox.classList.contains('open')) closeLightbox();
    });
  }

  // FAQ accordion
  document.querySelectorAll('.faq-q').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var expanded = btn.getAttribute('aria-expanded') === 'true';
      var panel = document.getElementById(btn.getAttribute('aria-controls'));
      btn.setAttribute('aria-expanded', String(!expanded));
      if (panel) panel.hidden = expanded;
    });
  });

  // Notices rendering
  var noticeList = document.getElementById('notice-list');
  var noticePreview = document.getElementById('notice-preview');
  function esc(str) {
    return String(str).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function formatDate(iso) {
    var d = new Date(iso + 'T00:00:00');
    if (isNaN(d.getTime())) return { day: '--', mon: '---', yr: '' };
    var months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
    return { day: String(d.getDate()), mon: months[d.getMonth()], yr: String(d.getFullYear()) };
  }
  function badgeClass(cat) {
    var c = (cat || '').toLowerCase();
    if (c === 'admission') return 'badge admission';
    if (c === 'event') return 'badge event';
    return 'badge';
  }
  function renderNotices(target, limit) {
    if (!target) return;
    var data = (window.SCHOOL_DATA && window.SCHOOL_DATA.notices) ? window.SCHOOL_DATA.notices.slice() : [];
    data.sort(function (a, b) { return (b.date || '').localeCompare(a.date || ''); });
    if (typeof limit === 'number') data = data.slice(0, limit);
    if (!data.length) {
      target.innerHTML = '<div class="empty-state"><p><strong>No notices available at this time.</strong></p><p class="small mt-8">Please check back later or contact the school office for current information.</p></div>';
      return;
    }
    target.innerHTML = data.map(function (n, idx) {
      var dt = formatDate(n.date);
      var cat = esc(n.category || 'General');
      var fullId = 'notice-full-' + idx + '-' + Math.random().toString(36).slice(2, 7);
      var hasLong = (n.description || '').length > 180;
      var shortDesc = hasLong ? esc(n.description.slice(0, 180).trim()) + '...' : esc(n.description || '');
      var full = hasLong ? '<div class="notice-full" id="' + fullId + '" hidden><p>' + esc(n.description) + '</p></div>' +
        '<button type="button" class="notice-toggle" aria-expanded="false" aria-controls="' + fullId + '">Read more</button>' : '';
      return '<article class="notice-card" data-category="' + cat.toLowerCase() + '">' +
        '<div class="notice-date" aria-label="Date: ' + dt.day + ' ' + dt.mon + ' ' + dt.yr + '">' +
          '<span class="day">' + dt.day + '</span><span class="mon">' + dt.mon + '</span><span class="yr">' + dt.yr + '</span>' +
        '</div>' +
        '<div class="notice-body">' +
          '<div class="notice-meta"><span class="' + badgeClass(n.category) + '">' + cat + '</span></div>' +
          '<h3>' + esc(n.title || 'Notice') + '</h3>' +
          '<p class="notice-short">' + shortDesc + '</p>' +
          full +
        '</div></article>';
    }).join('');

    target.querySelectorAll('.notice-toggle').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var expanded = btn.getAttribute('aria-expanded') === 'true';
        var panel = document.getElementById(btn.getAttribute('aria-controls'));
        var shortP = btn.closest('.notice-body').querySelector('.notice-short');
        btn.setAttribute('aria-expanded', String(!expanded));
        if (panel) panel.hidden = expanded;
        if (shortP) shortP.hidden = !expanded;
        btn.textContent = expanded ? 'Read more' : 'Show less';
      });
    });
  }
  renderNotices(noticeList);
  renderNotices(noticePreview, 3);

  // Enquiry/demo form handling
  function showFeedback(el, type, msg) {
    el.className = 'form-feedback show ' + type;
    el.textContent = msg;
  }
  function clearFeedback(el) {
    el.className = 'form-feedback';
    el.textContent = '';
  }
  function setFieldError(input, msg) {
    var err = input.closest('.form-group').querySelector('.field-error');
    if (err) err.textContent = msg || '';
    input.classList.toggle('error', !!msg);
  }
  function validateForm(form) {
    var valid = true;
    form.querySelectorAll('[required]').forEach(function (input) {
      var val = input.value.trim();
      var msg = '';
      if (!val) msg = 'This field is required.';
      else if (input.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val)) msg = 'Please enter a valid email address.';
      else if (input.name === 'phone' && !/^[0-9+\-\s()]{8,20}$/.test(val)) msg = 'Please enter a valid phone number.';
      setFieldError(input, msg);
      if (msg) valid = false;
    });
    return valid;
  }

  document.querySelectorAll('form[data-demo-form]').forEach(function (form) {
    var feedback = form.querySelector('.form-feedback');
    form.querySelectorAll('input,select,textarea').forEach(function (input) {
      input.addEventListener('input', function () { setFieldError(input, ''); if (feedback) clearFeedback(feedback); });
      input.addEventListener('change', function () { setFieldError(input, ''); });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (feedback) clearFeedback(feedback);
      if (!validateForm(form)) {
        if (feedback) showFeedback(feedback, 'error', 'Please correct the highlighted fields and try again.');
        var firstErr = form.querySelector('.error');
        if (firstErr) firstErr.focus();
        return;
      }
      if (feedback) showFeedback(feedback, 'info', 'This demo form does not send your enquiry. Please contact the school directly using the phone number or email shown on this page.');
      form.reset();
    });
  });
})();
