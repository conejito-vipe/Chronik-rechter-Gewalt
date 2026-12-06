/* Export für Diagramme und Tabellen: CSV, XLSX, PDF.
 * Exportiert immer den gerade sichtbaren Teil (Filter, Auswahl, Gebiet).
 * Bibliotheken für XLSX und PDF werden erst beim ersten Klick von cdnjs geladen. */
(function () {
  "use strict";
  var LIBS = {
    xlsx: "https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js",
    jspdf: "https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js",
    autotable: "https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js"
  };
  var PDF_ROW_LIMIT = 800;
  var loading = {};
  var SITE = "https://conejito-chronik.pages.dev/";

  function en() { return document.documentElement.getAttribute("lang") === "en"; }
  function t(de, enText) { return en() ? enText : de; }

  function loadScript(url) {
    if (loading[url]) return loading[url];
    loading[url] = new Promise(function (resolve, reject) {
      var s = document.createElement("script");
      s.src = url; s.async = true;
      s.onload = function () { resolve(); };
      s.onerror = function () { delete loading[url]; reject(new Error("Bibliothek nicht ladbar: " + url)); };
      document.head.appendChild(s);
    });
    return loading[url];
  }

  function today() {
    var d = new Date();
    return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
  }

  function download(name, blob) {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = name;
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
  }

  function cellText(td) {
    var links = td.querySelectorAll("a[href]");
    var txt = td.textContent.replace(/\s+/g, " ").trim();
    if (!links.length) return txt;
    var hrefs = [];
    links.forEach(function (a) { hrefs.push(a.getAttribute("href")); });
    return (txt && txt !== hrefs[0] ? txt + " " : "") + hrefs.join(" | ");
  }

  function readTable(table) {
    if (!table) return { headers: [], rows: [] };
    var headers = [];
    table.querySelectorAll("thead th").forEach(function (th) { headers.push(th.textContent.replace(/\s+/g, " ").trim()); });
    var rows = [];
    table.querySelectorAll("tbody tr").forEach(function (tr) {
      var r = [];
      tr.querySelectorAll("td,th").forEach(function (td) { r.push(cellText(td)); });
      if (r.length) rows.push(r);
    });
    return { headers: headers, rows: rows };
  }

  function chartRows(chart) {
    if (!chart || !chart.data) return null;
    var ds = chart.data.datasets || [];
    var isXY = ds.length && ds[0].data && ds[0].data.length && typeof ds[0].data[0] === "object" && ds[0].data[0] !== null && "x" in ds[0].data[0];
    if (isXY) {
      var headers = [t("Reihe", "Series"), "x", "y", t("Bezeichnung", "Label")];
      var rows = [];
      ds.forEach(function (d) {
        (d.data || []).forEach(function (p) { rows.push([d.label || "", p.x, p.y, p.label || ""]); });
      });
      return { headers: headers, rows: rows };
    }
    var labels = chart.data.labels || [];
    var headers2 = [t("Kategorie", "Category")].concat(ds.map(function (d) { return d.label || ""; }));
    var rows2 = labels.map(function (lab, i) {
      return [String(lab)].concat(ds.map(function (d) {
        var v = d.data ? d.data[i] : null;
        return v == null ? "" : v;
      }));
    });
    return { headers: headers2, rows: rows2 };
  }

  function csvField(v) {
    var s = v == null ? "" : String(v);
    return /[";\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
  }

  function toCSV(headers, rows) {
    var lines = [headers.map(csvField).join(";")];
    rows.forEach(function (r) { lines.push(r.map(csvField).join(";")); });
    return "﻿" + lines.join("\r\n");
  }

  function fileBase(name) { return "chronik-rechter-gewalt_" + name + "_" + today(); }

  function exportCSV(name, data) {
    download(fileBase(name) + ".csv", new Blob([toCSV(data.headers, data.rows)], { type: "text/csv;charset=utf-8" }));
  }

  function exportXLSX(name, data) {
    return loadScript(LIBS.xlsx).then(function () {
      var aoa = [data.headers].concat(data.rows);
      var ws = window.XLSX.utils.aoa_to_sheet(aoa);
      var wb = window.XLSX.utils.book_new();
      window.XLSX.utils.book_append_sheet(wb, ws, "Daten");
      window.XLSX.writeFile(wb, fileBase(name) + ".xlsx");
    });
  }

  function exportPDF(name, data, chart, title) {
    // Reihenfolge wichtig: das autoTable-Plugin hängt sich nur an jsPDF, wenn jsPDF schon geladen ist.
    return loadScript(LIBS.jspdf).then(function () { return loadScript(LIBS.autotable); }).then(function () {
      var jsPDF = window.jspdf.jsPDF;
      var doc = new jsPDF({ orientation: "landscape", unit: "mm", format: "a4" });
      var y = 12;
      doc.setFont("helvetica", "bold"); doc.setFontSize(13);
      doc.text(title || name, 10, y); y += 7;
      doc.setFont("helvetica", "normal"); doc.setFontSize(8);
      doc.text(t("Stand: ", "As of: ") + today() + " · " + SITE, 10, y); y += 6;
      if (chart && chart.canvas) {
        var img = chart.toBase64Image("image/png", 1);
        var w = 270, h = w * chart.canvas.height / chart.canvas.width;
        if (h > 110) { h = 110; w = h * chart.canvas.width / chart.canvas.height; }
        doc.addImage(img, "PNG", 10, y, w, h);
        y += h + 6;
      }
      var body = data.rows.slice(0, PDF_ROW_LIMIT);
      var note = data.rows.length > PDF_ROW_LIMIT
        ? t("PDF gekürzt auf die ersten " + PDF_ROW_LIMIT + " von " + data.rows.length + " Zeilen. Vollständig als CSV oder XLSX.",
            "PDF limited to the first " + PDF_ROW_LIMIT + " of " + data.rows.length + " rows. Complete data as CSV or XLSX.")
        : "";
      if (data.headers.length) {
        var tOpts = {
          head: [data.headers], body: body, startY: y, margin: { left: 10, right: 10 },
          styles: { fontSize: 7, cellPadding: 1.5, overflow: "linebreak" },
          headStyles: { fillColor: [138, 28, 28] }, alternateRowStyles: { fillColor: [246, 244, 240] }
        };
        if (typeof doc.autoTable === "function") doc.autoTable(tOpts);
        else if (typeof window.autoTable === "function") window.autoTable(doc, tOpts);
        else throw new Error(t("PDF-Tabellenmodul nicht geladen. Bitte Seite neu laden.", "PDF table module not loaded. Please reload the page."));
      }
      if (note) {
        var yy = (doc.lastAutoTable && doc.lastAutoTable.finalY || y) + 6;
        doc.setFontSize(8); doc.text(note, 10, yy);
      }
      doc.save(fileBase(name) + ".pdf");
    });
  }

  function run(fmt, name, getData, title) {
    var data, chart = null;
    try {
      var res = getData();
      if (!res) return;
      data = res.data || res;
      chart = res.chart || null;
    } catch (e) { alert(t("Export nicht möglich: ", "Export not possible: ") + e.message); return; }
    if (!data || !data.headers || !data.headers.length) { alert(t("Keine Daten zum Exportieren.", "No data to export.")); return; }
    if (fmt === "csv") exportCSV(name, data);
    else if (fmt === "xlsx") exportXLSX(name, data).catch(function (e) { alert(e.message); });
    else exportPDF(name, data, chart, title).catch(function (e) { alert(e.message); });
  }

  var FORMATS = [
    { id: "csv", label: "CSV", color: "#2e7d32", de: "Als CSV herunterladen (Excel, Trennzeichen Semikolon)", en: "Download as CSV (semicolon separated)" },
    { id: "xlsx", label: "XLSX", color: "#1b5e20", de: "Als Excel-Datei (XLSX) herunterladen", en: "Download as Excel file (XLSX)" },
    { id: "pdf", label: "PDF", color: "#b71c1c", de: "Als PDF herunterladen", en: "Download as PDF" }
  ];
  var DOC_ICON = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><path fill="currentColor" d="M6 2h8l6 6v14H6z" opacity=".15"/><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" d="M6 2h8l6 6v14H6z"/><path fill="none" stroke="currentColor" stroke-width="1.6" d="M14 2v6h6"/><path fill="currentColor" d="M9 15h6v1.6H9zM9 18h6v1.6H9z"/></svg>';

  function buildBar(name, getData, title) {
    var bar = document.createElement("div");
    bar.className = "exportbar";
    bar.setAttribute("role", "group");
    bar.setAttribute("aria-label", t("Herunterladen", "Download"));
    var lbl = document.createElement("span");
    lbl.className = "exportbar-lbl";
    lbl.textContent = t("Herunterladen:", "Download:");
    bar.appendChild(lbl);
    FORMATS.forEach(function (f) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "xbtn xbtn-" + f.id;
      b.style.setProperty("--fmt", f.color);
      b.setAttribute("aria-label", t(f.de, f.en) + " (" + name + ")");
      b.setAttribute("title", t(f.de, f.en));
      b.innerHTML = DOC_ICON + "<span>" + f.label + "</span>";
      b.addEventListener("click", function () { run(f.id, name, getData, title); });
      bar.appendChild(b);
    });
    return bar;
  }

  // Quellen aller Fälle: Hauptquellen und Zusatzquellen (für den Export vollständig)
  function allUrls(c) {
    var main = (c.urls || "").split(/\s*[;|]\s*|\s+(?=https?:\/\/)/).filter(function (u) { return /^https?:\/\//.test(u); });
    var extra = (c.quellen_extra || []).map(function (s) { return s.url; });
    return { main: main, extra: extra, all: main.concat(extra) };
  }

  function casesData() {
    var list = (window.CRG && window.CRG.list) || [];
    var headers = [t("Datum", "Date"), t("Bundesland", "State"), t("Gemeinde", "Municipality"), t("Ort", "Place"),
      t("Kategorie", "Category"), t("Beschreibung", "Description"), t("Quelle", "Source"), t("Weitere Quellen", "Further sources")];
    var rows = list.map(function (c) {
      var u = allUrls(c);
      var weitere = u.main.slice(1).concat(c.quellen_extra || []).map(function (x) {
        return typeof x === "string" ? x : (x.titel ? x.titel + " " : "") + x.url;
      });
      return [c.date, c.state, c.gemeinde, c.ort, c.kategorie, c.beschreibung, c.quelle || "", (u.main[0] || "") + (weitere.length ? " | " + weitere.join(" | ") : "")];
    });
    return { headers: headers, rows: rows };
  }

  function toData() {
    var list = (window.CRG && window.CRG.toList) || [];
    var headers = [t("Datum", "Date"), t("Ort", "Place"), t("Bundesland", "State"), t("Name", "Name"), t("Alter", "Age"), t("Status", "Status"), t("Quelle", "Source")];
    var rows = list.map(function (x) { return [x.datum, x.ort, x.land, x.name, x.alter || "", x.status || "", x.url || ""]; });
    return { headers: headers, rows: rows };
  }

  function chartOf(id) { return function () { var c = window[id]; if (!c) throw new Error(t("Diagramm nicht sichtbar.", "Chart not visible.")); return { data: chartRows(c), chart: c }; }; }
  function tableOf(id) { return function () { var el = document.getElementById(id); var tb = el && el.closest("table"); return { data: readTable(tb) }; }; }

  var SPECS = {
    "stat": { name: "gemeinden-vergleich", title: t("Gemeinden und Städte im Vergleich", "Municipalities compared"), get: tableOf("stat-body") },
    "karte": { name: "faelle-karte", title: t("Fälle (Kartenauswahl)", "Cases (map selection)"), get: function () { return { data: casesData() }; } },
    "cases": { name: "einzelfaelle", title: t("Einzelfälle", "Individual cases"), get: function () { return { data: casesData() }; } },
    "to": { name: "todesopfer", title: t("Todesopfer rechter Gewalt", "Fatalities of right-wing violence"), get: function () { return { data: toData() }; } },
    "aw-chart": { name: "zeitverlauf", title: t("Zeitliche Entwicklung", "Development over time"), get: chartOf("__awChart") },
    "aw-nat": { name: "rangliste-rate", title: t("Rangliste nach Rate", "Ranking by rate"), get: tableOf("aw-nat-body") },
    "aw-abs": { name: "top-faelle", title: t("Meiste Fälle absolut", "Most cases in absolute terms"), get: tableOf("aw-abs-body") },
    "aw-wahl": { name: "wahlergebnisse", title: t("Wahlergebnisse", "Election results"), get: chartOf("__awWahl") },
    "aw-zus": { name: "zusammenhaenge-wahl", title: t("Zusammenhänge mit Wahlergebnissen", "Correlations with election results"), get: tableOf("aw-zus-body") },
    "aw-scatter": { name: "wahlkreise-streudiagramm", title: t("Wahlkreise: Streudiagramm", "Constituencies: scatter plot"), get: chartOf("__awScatter") },
    "aw-corr": { name: "zusammenhaenge", title: t("Zusammenhänge", "Correlations"), get: function () {
      var items = [];
      document.querySelectorAll("#aw-corr li").forEach(function (li) { items.push([li.textContent.replace(/\s+/g, " ").trim()]); });
      return { data: { headers: [t("Zusammenhang", "Correlation")], rows: items } };
    } }
  };

  function attach(root) {
    (root || document).querySelectorAll("[data-export]").forEach(function (node) {
      if (node.dataset.exportReady) return;
      var key = node.getAttribute("data-export");
      var spec = SPECS[key];
      if (!spec) return;
      node.dataset.exportReady = "1";
      node.appendChild(buildBar(spec.name, spec.get, spec.title));
    });
  }

  // Öffentliche Schnittstelle für die Auswertungs-Ansichten
  window.CRG = window.CRG || {};
  window.CRG.exportBar = function (container, name, getData, title) {
    if (!container) return;
    container.appendChild(buildBar(name, getData, title));
  };
  window.CRG.exportCSV = exportCSV;
  window.CRG.exportXLSX = exportXLSX;
  window.CRG.exportPDF = exportPDF;

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", function () { attach(); });
  else attach();
  // Sprachwechsel: Beschriftung der Buttons neu setzen
  new MutationObserver(function () {
    document.querySelectorAll(".exportbar").forEach(function (bar) {
      var lbl = bar.querySelector(".exportbar-lbl");
      if (lbl) lbl.textContent = t("Herunterladen:", "Download:");
    });
  }).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
})();
