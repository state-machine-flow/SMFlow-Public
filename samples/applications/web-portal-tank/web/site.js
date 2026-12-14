/* Live updates and client-side trend sparkline for the tank portal.
   Served as /static/site.js and loaded automatically by every portal page. */

(function () {
  var HISTORY_MAX = 60;
  var POLL_MS = 2000;
  var STORAGE_KEY = "smf-tank-samples";
  var samples = loadSamples();

  function loadSamples() {
    try {
      var raw = sessionStorage.getItem(STORAGE_KEY);
      var parsed = raw ? JSON.parse(raw) : [];
      return Array.isArray(parsed) ? parsed.slice(-HISTORY_MAX) : [];
    } catch (e) {
      return [];
    }
  }

  function saveSamples() {
    try {
      sessionStorage.setItem(STORAGE_KEY, JSON.stringify(samples));
    } catch (e) { /* ignore storage errors */ }
  }

  function updateVars(data) {
    for (var name in data) {
      if (!Object.prototype.hasOwnProperty.call(data, name)) continue;
      var el = document.getElementById("smf-var-" + name);
      if (!el) continue;
      var valEl = el.querySelector(".smf-value");
      if (!valEl) continue;

      var val = data[name];
      if (el.getAttribute("data-type") === "bool") {
        var state = val ? "true" : "false";
        el.setAttribute("data-state", state);
        valEl.textContent = state;
      } else if (val === null) {
        valEl.textContent = "nan";
      } else if (typeof val === "number") {
        valEl.textContent = val.toFixed(2);
      }
    }

    if (typeof data.TankLevel === "number") {
      samples.push(data.TankLevel);
      if (samples.length > HISTORY_MAX) samples.shift();
      saveSamples();
      renderSparkline();
    }
  }

  function ensureSparklineContainer() {
    var entry = document.getElementById("smf-var-TankLevel");
    if (!entry) return null;
    var container = document.getElementById("smf-tank-sparkline");
    if (!container) {
      container = document.createElement("div");
      container.id = "smf-tank-sparkline";
      container.style.cssText = "margin-top:0.5rem;color:#5a6b7d;font-size:0.8rem;";
      entry.parentNode.appendChild(container);
    }
    return container;
  }

  function renderSparkline() {
    var container = ensureSparklineContainer();
    if (!container || samples.length === 0) return;

    var w = 320;
    var h = 48;
    var min = Math.min.apply(null, samples);
    var max = Math.max.apply(null, samples);
    var span = max - min;
    var yMid = h / 2;

    var pts = (samples.length === 1 ? [samples[0], samples[0]] : samples).map(function (v, i, arr) {
      var x = (i / (arr.length - 1)) * w;
      var y = span === 0 ? yMid : h - 4 - ((v - min) / span) * (h - 8);
      return x.toFixed(1) + "," + y.toFixed(1);
    }).join(" ");

    container.innerHTML =
      '<svg width="100%" viewBox="0 0 ' + w + " " + h + '" style="display:block;overflow:visible">' +
      '<polyline fill="none" stroke="#1d4e89" stroke-width="2" points="' + pts + '"/>' +
      "</svg>" +
      "<span>Recent TankLevel (" + samples.length + " samples, min " + min.toFixed(2) + " V, max " + max.toFixed(2) + " V)</span>";
  }

  function poll() {
    fetch("/api/vars", { cache: "no-store" })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (data) { if (data) updateVars(data); })
      .catch(function () { /* ignore transient offline errors */ });
  }

  renderSparkline();
  poll();
  setInterval(poll, POLL_MS);
})();
