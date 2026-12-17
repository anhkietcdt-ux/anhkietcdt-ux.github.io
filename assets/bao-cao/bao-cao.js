/* Báo cáo công việc hằng ngày → PDF. Mọi dữ liệu chỉ nằm trong trình duyệt của người dùng. */
(function () {
  "use strict";
  var KEY = "dailyReport.v1", HKEY = "dailyReport.history.v1", BASE = document.currentScript.src.replace(/bao-cao\.js.*$/, "");
  var STATUS = ["Xong", "Đang làm", "Chưa xong", "Chờ phản hồi", "Hủy"];
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var form = $("#br-form"), rowsEl = $("#br-rows"), msg = $("#br-msg");

  function load(k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
  function store(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function today() { var d = new Date(); d.setMinutes(d.getMinutes() - d.getTimezoneOffset()); return d.toISOString().slice(0, 10); }
  function vnDate(iso) { var p = (iso || "").split("-"); return p.length === 3 ? p[2] + "/" + p[1] + "/" + p[0] : iso; }
  function say(t, bad) { msg.textContent = t; msg.className = "br-msg" + (bad ? " bad" : ""); }

  function rowHtml(r, i) {
    var opts = STATUS.map(function (s) { return '<option value="' + s + '">'; }).join("");
    return '<div class="br-row" data-i="' + i + '">' +
      '<div class="br-row-top"><span class="br-no">' + (i + 1) + '</span>' +
      '<input class="br-time" aria-label="Khung giờ" placeholder="8:00 - 18:30" value="' + esc(r.time) + '">' +
      '<input class="br-status" aria-label="Trạng thái" list="br-status-list" placeholder="Trạng thái" value="' + esc(r.status) + '">' +
      '<button type="button" class="br-del" aria-label="Xóa dòng ' + (i + 1) + '">✕</button></div>' +
      '<textarea class="br-task" rows="2" aria-label="Nội dung công việc" placeholder="Nội dung công việc">' + esc(r.task) + '</textarea>' +
      (i === 0 ? '<datalist id="br-status-list">' + opts + '</datalist>' : "") + '</div>';
  }
  function esc(s) { return String(s || "").replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  function read() {
    return {
      name: $("#br-name").value.trim(),
      date: $("#br-date").value || today(),
      rows: Array.prototype.map.call(rowsEl.querySelectorAll(".br-row"), function (el) {
        return { time: $(".br-time", el).value.trim(), task: $(".br-task", el).value.trim(), status: $(".br-status", el).value.trim() };
      })
    };
  }
  function fill(d) {
    $("#br-name").value = d.name || "";
    $("#br-date").value = d.date || today();
    var rows = d.rows && d.rows.length ? d.rows : [{ time: "8:00 - 18:30", task: "", status: "Xong" }];
    rowsEl.innerHTML = rows.map(rowHtml).join("");
    autosize();
  }
  function autosize() { rowsEl.querySelectorAll("textarea").forEach(function (t) { t.style.height = "auto"; t.style.height = t.scrollHeight + 2 + "px"; }); }
  function save() { store(KEY, read()); }

  rowsEl.addEventListener("input", function (ev) { if (ev.target.tagName === "TEXTAREA") autosize(); save(); });
  form.addEventListener("input", save);
  rowsEl.addEventListener("click", function (ev) {
    if (!ev.target.classList.contains("br-del")) return;
    var d = read(); d.rows.splice(+ev.target.closest(".br-row").dataset.i, 1); fill(d); save();
  });
  $("#br-add").addEventListener("click", function () {
    var d = read(), last = d.rows[d.rows.length - 1];
    d.rows.push({ time: "", task: "", status: last ? last.status : "Xong" }); fill(d); save();
    var t = rowsEl.querySelectorAll(".br-time"); t[t.length - 1].focus();
  });
  $("#br-new").addEventListener("click", function () {
    if (!confirmNew()) return;
    var d = read(); fill({ name: d.name, date: today(), rows: [] }); save(); say("Đã tạo báo cáo mới cho hôm nay.");
  });
  function confirmNew() {
    var b = $("#br-new");
    if (b.dataset.armed) { delete b.dataset.armed; b.textContent = "Báo cáo mới"; return true; }
    b.dataset.armed = "1"; b.textContent = "Bấm lần nữa để xóa nội dung";
    setTimeout(function () { delete b.dataset.armed; b.textContent = "Báo cáo mới"; }, 4000);
    return false;
  }

  /* ---------- PDF ---------- */
  var fontData = null, fontsP = null;
  function b64(buf) { var s = "", a = new Uint8Array(buf), n = 0x8000; for (var i = 0; i < a.length; i += n) s += String.fromCharCode.apply(null, a.subarray(i, i + n)); return btoa(s); }
  function fonts() {
    if (fontData) return Promise.resolve(fontData);
    if (!fontsP) fontsP = Promise.all(["carlito-regular.ttf", "carlito-bold.ttf"].map(function (f) {
      return fetch(BASE + f).then(function (r) { if (!r.ok) throw new Error("font"); return r.arrayBuffer(); }).then(b64);
    })).then(function (f) { fontData = f; return f; }, function (e) { fontsP = null; throw e; });
    return fontsP;
  }
  function makePdf(d) {
    var f = fontData, J = window.jspdf.jsPDF, doc = new J({ unit: "mm", format: "a4" });
    doc.addFileToVFS("Carlito-Regular.ttf", f[0]); doc.addFont("Carlito-Regular.ttf", "Carlito", "normal");
    doc.addFileToVFS("Carlito-Bold.ttf", f[1]); doc.addFont("Carlito-Bold.ttf", "Carlito", "bold");
    var M = 15, W = 210 - 2 * M, cw = [W * 25 / 99.1, W * 49.1 / 99.1, W * 25 / 99.1];
    doc.setProperties({ title: "Báo cáo công việc hằng ngày " + vnDate(d.date), author: d.name });
    doc.setFont("Carlito", "bold"); doc.setFontSize(14);
    doc.text("BÁO CÁO CÔNG VIỆC HÀNG NGÀY", 105, 22, { align: "center" });
    doc.setFont("Carlito", "normal"); doc.setFontSize(11);
    doc.text("Nhân viên:", M + 2, 32); doc.text(d.name || "", M + cw[0] + 2, 32);
    doc.text("Ngày:", M + 2, 39); doc.text(vnDate(d.date), M + cw[0] + 2, 39);
    var body = d.rows.filter(function (r) { return r.time || r.task || r.status; }).map(function (r) { return [r.time, r.task, r.status]; });
    doc.autoTable({
      startY: 44, margin: { left: M, right: M },
      head: [["Khung giờ", "Nội dung công việc", "Trạng thái"]], body: body,
      styles: { font: "Carlito", fontSize: 11, cellPadding: 2, lineColor: [191, 191, 191], lineWidth: 0.2, textColor: [0, 0, 0], valign: "top" },
      headStyles: { font: "Carlito", fontStyle: "bold", fillColor: [79, 129, 189], textColor: 255, halign: "center", valign: "middle" },
      columnStyles: { 0: { cellWidth: cw[0] }, 1: { cellWidth: cw[1] }, 2: { cellWidth: cw[2] } },
      theme: "grid"
    });
    return doc;
  }
  function fileName(d) { return "Daily_Report_" + d.date + ".pdf"; }
  function check(d) {
    if (!d.name) { say("Điền tên nhân viên trước nhé.", true); $("#br-name").focus(); return false; }
    if (!d.rows.some(function (r) { return r.task; })) { say("Chưa có nội dung công việc nào.", true); return false; }
    if (!fontData || !window.jspdf) { say("Đang tải font, chờ vài giây rồi bấm lại.", true); fonts().then(function () { say("Đã sẵn sàng, bấm lại nhé."); }, function () { say("Không tải được font. Kiểm tra mạng rồi tải lại trang.", true); }); return false; }
    return true;
  }
  function remember(d) {
    var h = load(HKEY, []).filter(function (x) { return x.date !== d.date; });
    h.unshift(d); store(HKEY, h.slice(0, 30)); history();
  }

  $("#br-pdf").addEventListener("click", function () {
    var d = read(); if (!check(d)) return;
    try { makePdf(d).save(fileName(d)); remember(d); say("Đã tạo " + fileName(d) + "."); }
    catch (e) { say("Không tạo được PDF: " + e.message, true); }
  });
  var share = $("#br-share");
  if (navigator.canShare && window.File && navigator.canShare({ files: [new File(["x"], "x.pdf", { type: "application/pdf" })] })) {
    share.hidden = false;
    share.addEventListener("click", function () {
      var d = read(); if (!check(d)) return;
      var file;
      try { file = new File([makePdf(d).output("blob")], fileName(d), { type: "application/pdf" }); }
      catch (e) { say("Không tạo được PDF: " + e.message, true); return; }
      remember(d);
      navigator.share({ files: [file], title: fileName(d) }).then(function () { say("Đã gửi " + fileName(d) + "."); },
        function (e) { if (e && e.name === "AbortError") say(""); else say("Không chia sẻ được. Dùng nút Tải PDF.", true); });
    });
  }

  /* ---------- lịch sử ---------- */
  function history() {
    var h = load(HKEY, []), box = $("#br-history"), sel = $("#br-hist-sel");
    box.hidden = !h.length;
    sel.innerHTML = '<option value="">Chọn ngày…</option>' + h.map(function (x, i) { return '<option value="' + i + '">' + vnDate(x.date) + " · " + x.rows.length + " dòng</option>"; }).join("");
  }
  $("#br-hist-sel").addEventListener("change", function () {
    var h = load(HKEY, []), x = h[+this.value]; if (!x) return;
    fill(JSON.parse(JSON.stringify(x))); save(); say("Đã mở báo cáo ngày " + vnDate(x.date) + ". Sửa rồi xuất lại nếu cần."); this.value = "";
  });

  var draft = load(KEY, { name: "", date: today(), rows: [] });
  fill(draft);
  history();
  if (draft.date && draft.date < today() && draft.rows && draft.rows.some(function (r) { return r.task; }))
    say("Đang mở bản nháp ngày " + vnDate(draft.date) + ". Bấm “Báo cáo mới” để làm báo cáo hôm nay.");
  fonts().catch(function () {});
})();
