#!/usr/bin/env python3
"""
MedBrain Vault -> Mobile Web Publisher
Reads REAL Obsidian Vault Markdown files (PNT Y5 Y2022B - To 4 & BSNT Ngoai YDS)
and builds a 100% static, mobile-first PWA in ./site/ ready for free hosting (Netlify Drop / GitHub Pages).
"""

import json
import re
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SITE_DIR = BASE_DIR / "docs"


def strip_frontmatter(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2].strip()
    return text.strip()


def read_md(rel_path: str) -> str:
    p = BASE_DIR / rel_path
    if not p.exists():
        return ""
    return strip_frontmatter(p.read_text(encoding="utf-8"))


def collect_folder_mds(rel_folder: str, reverse: bool = False):
    folder = BASE_DIR / rel_folder
    if not folder.exists():
        return []
    files = sorted([f for f in folder.glob("*.md") if f.is_file()], key=lambda x: x.name, reverse=reverse)
    items = []
    for f in files:
        items.append(
            {
                "id": f.stem,
                "title": f.stem,
                "content": strip_frontmatter(f.read_text(encoding="utf-8")),
            }
        )
    return items


def build():
    SITE_DIR.mkdir(parents=True, exist_ok=True)

    payload = {
        "built_at": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "profile": {
            "title": "MedBrain — Y2022B · Tổ 4",
            "subtitle": "PNT Y5 (2026–2027) → BSNT Hệ Ngoại YDS",
        },
        "daily_plans": collect_folder_mds("03_Daily_Plans", reverse=True),
        "lich_thls": read_md("00_Lich_PNT/Lich_Y2022B.md"),
        "lich_thi": read_md("00_Lich_PNT/Lich_Thi_Cuoi_Ky.md"),
        "sm2_tracker": read_md("99_System/Spaced_Repetition_Tracker.md"),
        "notes": collect_folder_mds("05_Notes_Tong_Hop", reverse=False),
        "cases": collect_folder_mds("04_Ca_Lam_Sang_Xem_Mo", reverse=True),
    }

    manifest = {
        "name": "MedBrain Y2022B — Tổ 4",
        "short_name": "MedBrain",
        "description": "Lịch học PNT Y5 (Y2022B - Tổ 4), Lịch thi HK1 và Lộ trình BSNT Hệ Ngoại YDS",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0b1120",
        "theme_color": "#0284c7",
    }
    (SITE_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    # Escape </script> safely when embedding JSON
    json_blob = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")

    html = HTML_TEMPLATE.replace("__VAULT_DATA_JSON__", json_blob)
    (SITE_DIR / "index.html").write_text(html, encoding="utf-8")
    (SITE_DIR / ".nojekyll").write_text("", encoding="utf-8")
    print(
        f"Built docs/index.html successfully! "
        f"({len(payload['daily_plans'])} daily plans, {len(payload['notes'])} notes, {len(payload['cases'])} cases)"
    )


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="vi" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>MedBrain — Y2022B Tổ 4</title>
  <link rel="manifest" href="manifest.json" />
  <meta name="theme-color" content="#0284c7" />
  <style>
    :root {
      --bg: #f8fafc;
      --surface: #ffffff;
      --surface-2: #f1f5f9;
      --border: #e2e8f0;
      --text: #0f172a;
      --muted: #64748b;
      --primary: #0284c7;
      --primary-soft: rgba(2, 132, 199, 0.12);
      --purple: #7c3aed;
      --green: #059669;
      --green-soft: rgba(5, 150, 105, 0.12);
      --amber: #d97706;
      --amber-soft: rgba(217, 119, 6, 0.14);
      --rose: #e11d48;
      --rose-soft: rgba(225, 29, 72, 0.12);
      --radius: 14px;
    }
    [data-theme="dark"] {
      --bg: #0b1120;
      --surface: #111827;
      --surface-2: #1e293b;
      --border: #263248;
      --text: #f1f5f9;
      --muted: #94a3b8;
      --primary: #38bdf8;
      --primary-soft: rgba(56, 189, 248, 0.14);
      --purple: #a78bfa;
      --green: #34d399;
      --green-soft: rgba(52, 211, 153, 0.14);
      --amber: #fbbf24;
      --amber-soft: rgba(251, 191, 36, 0.15);
      --rose: #fb7185;
      --rose-soft: rgba(251, 113, 133, 0.14);
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
      padding-bottom: 84px;
    }
    .topbar {
      position: sticky;
      top: 0;
      z-index: 20;
      background: var(--surface);
      border-bottom: 1px solid var(--border);
      padding: 12px 16px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
    }
    .brand-title { font-weight: 750; font-size: 1.02rem; letter-spacing: -0.01em; }
    .brand-sub { font-size: 0.74rem; color: var(--muted); }
    .container {
      max-width: 820px;
      margin: 0 auto;
      padding: 16px 14px 24px;
    }
    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 16px;
      margin-bottom: 14px;
      box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
    }
    .pill-row {
      display: flex;
      gap: 8px;
      overflow-x: auto;
      padding-bottom: 6px;
      margin-bottom: 12px;
    }
    .pill {
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--muted);
      padding: 7px 13px;
      border-radius: 999px;
      font-size: 0.84rem;
      font-weight: 600;
      white-space: nowrap;
      cursor: pointer;
    }
    .pill.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #fff;
    }
    .btn {
      border: 1px solid var(--border);
      background: var(--surface-2);
      color: var(--text);
      padding: 7px 12px;
      border-radius: 9px;
      font-size: 0.82rem;
      font-weight: 600;
      cursor: pointer;
    }
    .btn-primary { background: var(--primary); color: #fff; border-color: var(--primary); }
    .badge {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 999px;
      font-size: 0.73rem;
      font-weight: 600;
      background: var(--primary-soft);
      color: var(--primary);
    }
    .badge-amber { background: var(--amber-soft); color: var(--amber); }
    .badge-green { background: var(--green-soft); color: var(--green); }
    .badge-rose { background: var(--rose-soft); color: var(--rose); }

    /* Markdown rendering */
    .md h1 { font-size: 1.25rem; margin: 0 0 10px; line-height: 1.3; }
    .md h2 { font-size: 1.03rem; margin: 18px 0 8px; padding-bottom: 4px; border-bottom: 1px solid var(--border); }
    .md h3 { font-size: 0.95rem; margin: 14px 0 6px; }
    .md p { margin: 6px 0; font-size: 0.92rem; }
    .md ul { margin: 6px 0; padding-left: 18px; }
    .md li { margin: 5px 0; font-size: 0.91rem; }
    .md code {
      background: var(--surface-2);
      padding: 1px 5px;
      border-radius: 5px;
      font-size: 0.82rem;
      word-break: break-word;
    }
    .md blockquote {
      margin: 10px 0;
      padding: 10px 12px;
      border-left: 3px solid var(--primary);
      background: var(--primary-soft);
      border-radius: 0 9px 9px 0;
      font-size: 0.88rem;
    }
    .table-wrap { overflow-x: auto; margin: 10px 0; border-radius: 9px; border: 1px solid var(--border); }
    .md table { width: 100%; border-collapse: collapse; font-size: 0.83rem; }
    .md th, .md td { padding: 8px 10px; border-bottom: 1px solid var(--border); text-align: left; vertical-align: top; }
    .md th { background: var(--surface-2); font-weight: 700; white-space: nowrap; }
    .md tr:last-child td { border-bottom: none; }

    /* Interactive Checklist */
    .check-item {
      list-style: none;
      margin-left: -18px;
      display: flex;
      align-items: flex-start;
      gap: 9px;
      padding: 8px 10px;
      border-radius: 9px;
      background: var(--surface-2);
      margin-bottom: 7px;
      cursor: pointer;
    }
    .check-item input { margin-top: 4px; width: 17px; height: 17px; accent-color: var(--green); flex-shrink: 0; }
    .check-item.checked { opacity: 0.62; text-decoration: line-through; background: var(--green-soft); }

    /* Quick Mobile Note Box */
    .quick-box {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .input {
      width: 100%;
      padding: 9px 11px;
      border-radius: 9px;
      border: 1px solid var(--border);
      background: var(--surface-2);
      color: var(--text);
      font-size: 0.9rem;
      font-family: inherit;
    }

    /* Bottom Navigation */
    .bottom-nav {
      position: fixed;
      bottom: 0;
      left: 0;
      right: 0;
      background: var(--surface);
      border-top: 1px solid var(--border);
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      padding: 6px 4px calc(6px + env(safe-area-inset-bottom));
      z-index: 30;
    }
    .nav-btn {
      border: none;
      background: transparent;
      color: var(--muted);
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 3px;
      font-size: 0.72rem;
      font-weight: 600;
      padding: 6px 4px;
      border-radius: 9px;
      cursor: pointer;
    }
    .nav-btn.active { color: var(--primary); background: var(--primary-soft); }
    .nav-btn svg { width: 20px; height: 20px; }
    .updated-foot { text-align: center; font-size: 0.75rem; color: var(--muted); margin-top: 12px; }
  </style>
</head>
<body>
  <header class="topbar">
    <div>
      <div class="brand-title" id="brandTitle">MedBrain — Y2022B · Tổ 4</div>
      <div class="brand-sub" id="brandSub">PNT Y5 (2026–2027) → BSNT Hệ Ngoại YDS</div>
    </div>
    <button class="btn" id="themeBtn">Đêm</button>
  </header>

  <main class="container" id="app"></main>

  <nav class="bottom-nav" aria-label="Điều hướng chính">
    <button class="nav-btn active" data-tab="plans">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg>
      <span>Kế hoạch</span>
    </button>
    <button class="nav-btn" data-tab="thls">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>
      <span>Lịch Tổ 4</span>
    </button>
    <button class="nav-btn" data-tab="exams">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>
      <span>Lịch thi</span>
    </button>
    <button class="nav-btn" data-tab="notes">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/></svg>
      <span>SM-2 &amp; Notes</span>
    </button>
  </nav>

  <script id="vault-data" type="application/json">__VAULT_DATA_JSON__</script>
  <script>
    const DATA = JSON.parse(document.getElementById("vault-data").textContent);
    const app = document.getElementById("app");
    let currentTab = "plans";
    let selectedPlanId = DATA.daily_plans[0]?.id || "";

    function esc(s) {
      return String(s).replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");
    }

    function inlineMd(s) {
      let out = esc(s);
      out = out.replace(/`([^`]+)`/g, "<code>$1</code>");
      out = out.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
      out = out.replace(/\*([^*]+)\*/g, "<em>$1</em>");
      out = out.replace(/\[\[([^\]|]+)\|([^\]]+)\]\]/g, '<span class="badge">$2</span>');
      out = out.replace(/\[\[([^\]]+)\]\]/g, '<span class="badge">$1</span>');
      return out;
    }

    function getChecks() {
      try { return JSON.parse(localStorage.getItem("medbrain_checks") || "{}"); } catch { return {}; }
    }
    function setCheck(key, val) {
      const c = getChecks();
      c[key] = val;
      localStorage.setItem("medbrain_checks", JSON.stringify(c));
    }

    function renderMarkdown(md, scopeKey = "doc") {
      if (!md) return "<p style='color:var(--muted)'>Chưa có nội dung.</p>";
      const lines = md.split(/\r?\n/);
      const checks = getChecks();
      let html = [];
      let inUl = false;
      let inTable = false;
      let tableRows = [];
      let checkIdx = 0;

      const flushUl = () => { if (inUl) { html.push("</ul>"); inUl = false; } };
      const flushTable = () => {
        if (!inTable) return;
        const rows = tableRows.filter(r => !/^\|?\s*[:\-| ]+\|?\s*$/.test(r));
        if (rows.length) {
          let t = '<div class="table-wrap"><table>';
          rows.forEach((row, idx) => {
            const cells = row.replace(/^\||\|$/g, "").split("|").map(c => c.trim());
            const tag = idx === 0 ? "th" : "td";
            t += "<tr>" + cells.map(c => `<${tag}>${inlineMd(c)}</${tag}>`).join("") + "</tr>";
          });
          t += "</table></div>";
          html.push(t);
        }
        tableRows = [];
        inTable = false;
      };

      for (const rawLine of lines) {
        const line = rawLine.trimEnd();
        if (line.trim().startsWith("|")) {
          flushUl();
          inTable = true;
          tableRows.push(line.trim());
          continue;
        } else {
          flushTable();
        }

        if (!line.trim()) { flushUl(); continue; }
        if (line.startsWith("### ")) { flushUl(); html.push(`<h3>${inlineMd(line.slice(4))}</h3>`); continue; }
        if (line.startsWith("## ")) { flushUl(); html.push(`<h2>${inlineMd(line.slice(3))}</h2>`); continue; }
        if (line.startsWith("# ")) { flushUl(); html.push(`<h1>${inlineMd(line.slice(2))}</h1>`); continue; }
        if (line.startsWith("> ")) {
          flushUl();
          const cleaned = line.slice(2).replace(/^\[!(TIP|INFO|NOTE|IMPORTANT|WARNING)\]\s*/i, "");
          html.push(`<blockquote>${inlineMd(cleaned)}</blockquote>`);
          continue;
        }

        const cbMatch = line.match(/^\s*-\s+\[( |x|X)\]\s+(.*)$/);
        if (cbMatch) {
          if (!inUl) { html.push("<ul>"); inUl = true; }
          const key = `${scopeKey}::${checkIdx++}`;
          const checked = key in checks ? checks[key] : cbMatch[1].toLowerCase() === "x";
          html.push(
            `<li class="check-item ${checked ? "checked" : ""}" data-check-key="${esc(key)}">` +
            `<input type="checkbox" ${checked ? "checked" : ""} />` +
            `<span>${inlineMd(cbMatch[2])}</span></li>`
          );
          continue;
        }

        const liMatch = line.match(/^\s*-\s+(.*)$/);
        if (liMatch) {
          if (!inUl) { html.push("<ul>"); inUl = true; }
          html.push(`<li>${inlineMd(liMatch[1])}</li>`);
          continue;
        }

        flushUl();
        html.push(`<p>${inlineMd(line)}</p>`);
      }
      flushUl();
      flushTable();
      return `<div class="md">${html.join("")}</div>`;
    }

    function bindCheckboxes() {
      app.querySelectorAll(".check-item").forEach(li => {
        const cb = li.querySelector("input");
        const key = li.dataset.checkKey;
        li.addEventListener("click", (e) => {
          if (e.target !== cb) cb.checked = !cb.checked;
          li.classList.toggle("checked", cb.checked);
          setCheck(key, cb.checked);
        });
      });
    }

    function getMobileEvents() {
      try { return JSON.parse(localStorage.getItem("medbrain_mobile_events") || "[]"); } catch { return []; }
    }

    function renderPlansTab() {
      const plans = DATA.daily_plans;
      const activePlan = plans.find(p => p.id === selectedPlanId) || plans[0];
      const mobileEvents = getMobileEvents();

      app.innerHTML = `
        <div class="pill-row">
          ${plans.map(p => `<button class="pill ${p.id === activePlan?.id ? "active" : ""}" data-plan="${esc(p.id)}">${esc(p.id)}</button>`).join("")}
        </div>
        <div class="card">
          ${activePlan ? renderMarkdown(activePlan.content, "plan-" + activePlan.id) : "<p>Chưa có kế hoạch ngày.</p>"}
        </div>
        <div class="card">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
            <strong style="font-size:0.95rem;">Ghi chú lịch phát sinh trên điện thoại</strong>
            <span class="badge badge-amber">Lưu cục bộ</span>
          </div>
          <form id="mobileEventForm" class="quick-box">
            <input class="input" id="meText" placeholder="VD: Mai 14h-16h đi xem mổ Ngoại tiêu hóa..." required />
            <div style="display:flex;gap:8px;">
              <button type="submit" class="btn btn-primary" style="flex:1;">+ Lưu nhắc nhanh</button>
              <button type="button" class="btn" id="copySyncBtn">Copy gửi AI Agent</button>
            </div>
          </form>
          ${mobileEvents.length ? `
            <ul style="margin:12px 0 0;padding-left:18px;font-size:0.88rem;">
              ${mobileEvents.map((ev, i) => `
                <li style="margin:6px 0;display:flex;justify-content:space-between;gap:8px;">
                  <span>${esc(ev)}</span>
                  <button class="btn" style="padding:2px 7px;" data-del-me="${i}">&times;</button>
                </li>`).join("")}
            </ul>` : ""}
        </div>
        <div class="updated-foot">Đồng bộ từ Obsidian Vault lúc: ${esc(DATA.built_at)}</div>
      `;

      app.querySelectorAll("[data-plan]").forEach(btn => {
        btn.addEventListener("click", () => { selectedPlanId = btn.dataset.plan; render(); });
      });

      document.getElementById("mobileEventForm").addEventListener("submit", (e) => {
        e.preventDefault();
        const val = document.getElementById("meText").value.trim();
        if (!val) return;
        const list = getMobileEvents();
        list.unshift(val);
        localStorage.setItem("medbrain_mobile_events", JSON.stringify(list));
        render();
      });

      document.getElementById("copySyncBtn").addEventListener("click", async () => {
        const list = getMobileEvents();
        if (!list.length) return alert("Chưa có ghi chú phát sinh nào để copy.");
        const text = "Cập nhật các lịch phát sinh này vào Vault giúp mình:\n- " + list.join("\n- ");
        await navigator.clipboard?.writeText(text);
        alert("Đã copy! Dán cho AI Agent để cập nhật lịch & build lại web.");
      });

      app.querySelectorAll("[data-del-me]").forEach(btn => {
        btn.addEventListener("click", () => {
          const list = getMobileEvents();
          list.splice(Number(btn.dataset.delMe), 1);
          localStorage.setItem("medbrain_mobile_events", JSON.stringify(list));
          render();
        });
      });

      bindCheckboxes();
    }

    function render() {
      document.querySelectorAll(".nav-btn").forEach(b => b.classList.toggle("active", b.dataset.tab === currentTab));
      if (currentTab === "plans") return renderPlansTab();
      if (currentTab === "thls") {
        app.innerHTML = `<div class="card">${renderMarkdown(DATA.lich_thls, "thls")}</div><div class="updated-foot">Cập nhật: ${esc(DATA.built_at)}</div>`;
      } else if (currentTab === "exams") {
        app.innerHTML = `<div class="card">${renderMarkdown(DATA.lich_thi, "exams")}</div><div class="updated-foot">Cập nhật: ${esc(DATA.built_at)}</div>`;
      } else if (currentTab === "notes") {
        const notesHtml = DATA.notes.length
          ? DATA.notes.map(n => `<div class="card">${renderMarkdown(n.content, "note-" + n.id)}</div>`).join("")
          : `<div class="card"><p style="color:var(--muted);margin:0;">Chưa có bài tổng hợp nào trong <code>05_Notes_Tong_Hop/</code>. Khi có transcript bài giảng, nhắn AI Agent tổng hợp sẽ tự hiện ở đây!</p></div>`;
        app.innerHTML = `
          <div class="card">${renderMarkdown(DATA.sm2_tracker, "sm2")}</div>
          <h3 style="margin:14px 4px 8px;font-size:0.95rem;color:var(--muted);">Tài liệu Ôn tập Tổng hợp</h3>
          ${notesHtml}
          <div class="updated-foot">Cập nhật: ${esc(DATA.built_at)}</div>
        `;
      }
      bindCheckboxes();
    }

    document.querySelectorAll(".nav-btn").forEach(btn => {
      btn.addEventListener("click", () => { currentTab = btn.dataset.tab; render(); });
    });

    const themeBtn = document.getElementById("themeBtn");
    const applyTheme = (t) => {
      document.documentElement.dataset.theme = t;
      localStorage.setItem("medbrain_mobile_theme", t);
      themeBtn.textContent = t === "dark" ? "Ngày" : "Đêm";
    };
    applyTheme(localStorage.getItem("medbrain_mobile_theme") || "light");
    themeBtn.addEventListener("click", () => applyTheme(document.documentElement.dataset.theme === "dark" ? "light" : "dark"));

    render();
  </script>
</body>
</html>
"""

if __name__ == "__main__":
    build()
