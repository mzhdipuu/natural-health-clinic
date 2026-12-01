/* Natural Health Clinic Hawke's Bay — site scripts (vanilla JS, no dependencies) */
(function () {
  "use strict";
  document.documentElement.classList.remove("no-js");

  /* ------------------------------------------------------------------
     CONFIGURATION — edit these values, nothing else needs to change.
     ------------------------------------------------------------------ */
  var CONFIG = {
    // Form service endpoint (e.g. Formspree: "https://formspree.io/f/xxxxxxx").
    // Leave empty and the form opens the visitor's email app with the
    // message pre-filled instead (no data is sent anywhere by the site).
    formEndpoint: "",
    clinicEmail: "thenaturalclinic@hotmail.co.nz",

    // Optional Google Maps Embed API key (browser key, restricted by HTTP
    // referrer to your domain in Google Cloud Console). When set, an embedded
    // Street View panorama tab is shown on the map. Without a key, the
    // "Street View" button opens Google Maps' own street-level view instead.
    mapsEmbedKey: "",
    lat: -39.4904386,
    lng: 176.9132373
  };

  /* ---------- Mobile navigation ---------- */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  var backdrop = document.querySelector(".nav-backdrop");
  function setNav(open) {
    if (!toggle || !nav) return;
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    nav.classList.toggle("is-open", open);
    if (backdrop) backdrop.classList.toggle("is-open", open);
    document.body.style.overflow = open ? "hidden" : "";
    if (open) { var first = nav.querySelector("a"); if (first) first.focus(); }
  }
  if (toggle) {
    toggle.addEventListener("click", function () {
      setNav(toggle.getAttribute("aria-expanded") !== "true");
    });
    if (backdrop) backdrop.addEventListener("click", function () { setNav(false); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") { setNav(false); toggle.focus(); }
    });
    nav.querySelectorAll("a").forEach(function (a) { a.addEventListener("click", function () { setNav(false); }); });
    window.addEventListener("resize", function () { if (window.innerWidth > 1060) setNav(false); });
  }

  /* ---------- Header shadow on scroll ---------- */
  var header = document.querySelector(".site-header");
  function onScroll() { if (header) header.classList.toggle("is-scrolled", window.scrollY > 10); }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Reveal on scroll ---------- */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-visible"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* ---------- Image fallback (externally hosted images) ---------- */
  document.querySelectorAll("img[data-fallback]").forEach(function (img) {
    function fail() {
      var fb = img.getAttribute("data-fallback");
      if (fb && img.src !== fb && !img.dataset.triedFallback) { img.dataset.triedFallback = "1"; img.src = fb; return; }
      if (img.parentElement) img.parentElement.classList.add("img-missing");
    }
    img.addEventListener("error", fail);
    if (img.complete && img.naturalWidth === 0 && img.src) fail();
  });

  /* ---------- Footer year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* ---------- Opening hours: highlight today + open/closed (NZ time) ---------- */
  var HOURS = { 1: [10, 17], 2: [11, 17], 3: [10, 17], 4: [11, 17] }; // Mon–Thu; Fri–Sun closed
  function nzNow() {
    try {
      var parts = new Intl.DateTimeFormat("en-NZ", {
        timeZone: "Pacific/Auckland", weekday: "short", hour: "numeric", minute: "numeric", hour12: false
      }).formatToParts(new Date());
      var map = {}; parts.forEach(function (p) { map[p.type] = p.value; });
      var days = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
      return { day: days[map.weekday], mins: (parseInt(map.hour, 10) % 24) * 60 + parseInt(map.minute, 10) };
    } catch (e) { var d = new Date(); return { day: d.getDay(), mins: d.getHours() * 60 + d.getMinutes() }; }
  }
  var now = nzNow();
  document.querySelectorAll(".hours tr[data-day]").forEach(function (tr) {
    if (Number(tr.getAttribute("data-day")) === now.day) tr.classList.add("is-today");
  });
  document.querySelectorAll("[data-open-status]").forEach(function (el) {
    var h = HOURS[now.day];
    var open = h && now.mins >= h[0] * 60 && now.mins < h[1] * 60;
    el.textContent = open ? "Open now (NZ time) · closes 5:00pm" : "Currently closed (NZ time) · leave a message anytime";
    el.classList.toggle("is-closed", !open);
    el.hidden = false;
  });

  /* ---------- Map / Street View tabs ---------- */
  var mapFrame = document.getElementById("map-frame");
  var svTab = document.getElementById("tab-streetview");
  if (mapFrame && svTab) {
    var mapSrc = mapFrame.getAttribute("src");
    if (CONFIG.mapsEmbedKey) {
      svTab.hidden = false;
      var tabs = document.querySelectorAll(".map-tabs [role=tab]");
      tabs.forEach(function (t) {
        t.addEventListener("click", function () {
          tabs.forEach(function (x) { x.setAttribute("aria-selected", "false"); });
          t.setAttribute("aria-selected", "true");
          if (t.id === "tab-streetview") {
            mapFrame.src = "https://www.google.com/maps/embed/v1/streetview?key=" + encodeURIComponent(CONFIG.mapsEmbedKey) +
              "&location=" + CONFIG.lat + "," + CONFIG.lng + "&heading=0&pitch=0&fov=80";
            mapFrame.title = "Google Street View near Natural Health Clinic Hawke's Bay";
          } else {
            mapFrame.src = mapSrc;
            mapFrame.title = "Google Map showing Natural Health Clinic Hawke's Bay, 1 Milton Road, Napier";
          }
        });
      });
    }
  }

  /* ---------- Contact form ---------- */
  var form = document.getElementById("contact-form");
  if (form) {
    var status = document.getElementById("form-status");
    var rules = {
      name: function (v) { return v.trim().length >= 2 || "Please enter your name."; },
      email: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) || "Please enter a valid email address."; },
      phone: function (v) { return !v.trim() || /^[0-9 +()-]{7,20}$/.test(v.trim()) || "Please enter a valid phone number, or leave it blank."; },
      message: function (v) { return v.trim().length >= 10 || "Please add a short message (at least 10 characters)."; },
      consent: function (_, el) { return el.checked || "Please confirm you're happy for us to contact you."; }
    };
    function check(el) {
      var rule = rules[el.name]; if (!rule) return true;
      var res = rule(el.value, el);
      var field = el.closest(".field") || el.closest(".checkbox");
      var err = document.getElementById(el.getAttribute("aria-describedby")) || (field && field.querySelector(".error"));
      var ok = res === true;
      if (field) field.classList.toggle("has-error", !ok);
      el.setAttribute("aria-invalid", String(!ok));
      if (err) err.textContent = ok ? "" : res;
      return ok;
    }
    form.querySelectorAll("input, textarea, select").forEach(function (el) {
      el.addEventListener("blur", function () { if (el.value || el.type === "checkbox") check(el); });
      el.addEventListener("input", function () { if (el.getAttribute("aria-invalid") === "true") check(el); });
      el.addEventListener("change", function () { if (el.type === "checkbox") check(el); });
    });
    function show(type, msg) {
      status.className = "form-status is-visible " + type;
      status.textContent = msg;
      status.focus();
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (form.querySelector(".hp input") && form.querySelector(".hp input").value) return; // spam trap
      var firstBad = null;
      form.querySelectorAll("input, textarea, select").forEach(function (el) { if (!check(el) && !firstBad) firstBad = el; });
      if (firstBad) { firstBad.focus(); show("error", "Please check the highlighted fields."); return; }

      var data = new FormData(form);
      if (CONFIG.formEndpoint) {
        var btn = form.querySelector("button[type=submit]");
        btn.disabled = true; btn.textContent = "Sending…";
        fetch(CONFIG.formEndpoint, { method: "POST", body: data, headers: { Accept: "application/json" } })
          .then(function (r) {
            if (!r.ok) throw new Error();
            form.reset();
            show("success", "Thank you — your message has been sent. The clinic will reply as soon as possible.");
          })
          .catch(function () {
            show("error", "Sorry, the message couldn't be sent. Please call +64 210 423 258 or email " + CONFIG.clinicEmail + ".");
          })
          .finally(function () { btn.disabled = false; btn.textContent = "Send message"; });
      } else {
        // No backend configured: hand the message to the visitor's own email app.
        var subject = "Website enquiry: " + (data.get("topic") || "General enquiry");
        var body = "Name: " + data.get("name") + "\nEmail: " + data.get("email") +
          (data.get("phone") ? "\nPhone: " + data.get("phone") : "") +
          "\nPreferred contact: " + (data.get("contact_pref") || "Email") +
          "\n\n" + data.get("message");
        window.location.href = "mailto:" + CONFIG.clinicEmail + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
        show("success", "Your email app should now open with your message ready to send. If nothing happens, please email " + CONFIG.clinicEmail + " or call +64 210 423 258.");
      }
    });
  }
})();
