#!/usr/bin/env python3
"""
Deterministic builder for Myntgutta Norge v1 platform.
Reads src/app.template.html + real base64 coin cutouts from index.html and outputs:
  1. Standalone Web + PWA: <repo>/prototype.html
  2. Optional Antigravity Artifact (via --artifact or MYNTGUTTA_ARTIFACT_PATH)
Also validates JS syntax with `node --check` and enforces generative_ui CSS rules on the artifact.
"""

import argparse
import json
import os
import re
import subprocess
import tempfile

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE_PATH = os.path.join(REPO_DIR, "src", "app.template.html")
INDEX_PATH = os.path.join(REPO_DIR, "index.html")
STANDALONE_PATH = os.path.join(REPO_DIR, "prototype.html")
DEFAULT_ARTIFACT_PATH = os.environ.get("MYNTGUTTA_ARTIFACT_PATH", "").strip()

ARTIFACT_HEAD = '<script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>'

STANDALONE_HEAD = """<link rel="manifest" href="./manifest.json" />
  <link rel="icon" type="image/svg+xml" href="./icon.svg" />
  <link rel="apple-touch-icon" href="./icon.svg" />
  <meta name="theme-color" content="#165370" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-title" content="Myntgutta" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet" />
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    :root, html[data-theme="light"] {
      --background: #F5F4F0;
      --content: #F5F4F0;
      --card: #FAF9F6;
      --elevated: #FFFFFF;
      --sidebar: #ECEAE3;
      --coin-stage: #E4E2DC;
      --coin-proof-ring: #2B3038;
      --border: #D5D2CA;
      --card-border: #D5D2CA;
      --border-strong: #7B808A;
      --foreground: #181B20;
      --muted-foreground: #505662;
      --placeholder: #6B717D;
      --primary: #165370;
      --primary-foreground: #FFFFFF;
      --secondary: #E9E7E0;
      --secondary-foreground: #181B20;
      --accent: #E9E7E0;
      --link: #165370;
      --success: #19613E;
      --success-bg: #E6F2EC;
      --warning: #854C00;
      --warning-bg: #FDF2E0;
      --error: #A8241D;
      --error-bg: #FCEAE9;
      --info: #1A527A;
      --info-bg: #E6F0F8;
    }
    html[data-tier="junior"], html[data-theme="light"][data-tier="junior"] {
      --primary: #964B00;
      --primary-foreground: #FFFFFF;
      --link: #964B00;
    }
    @media (prefers-color-scheme: dark) {
      html:not([data-theme="light"]) {
        --background: #171A1F;
        --content: #171A1F;
        --card: #21252C;
        --elevated: #2A2F38;
        --sidebar: #1B1F25;
        --coin-stage: #2A2F38;
        --coin-proof-ring: #171A1F;
        --border: #343A45;
        --card-border: #343A45;
        --border-strong: #737D8F;
        --foreground: #F0EFEA;
        --muted-foreground: #A8B0BE;
        --placeholder: #8A93A2;
        --primary: #67BFE3;
        --primary-foreground: #10171D;
        --secondary: #2A2F38;
        --secondary-foreground: #F0EFEA;
        --accent: #2A2F38;
        --link: #67BFE3;
        --success: #6DD19C;
        --success-bg: #182E24;
        --warning: #F5B85C;
        --warning-bg: #302517;
        --error: #F28B82;
        --error-bg: #331D1E;
        --info: #7CC4F2;
        --info-bg: #1A2936;
      }
      html:not([data-theme="light"])[data-tier="junior"] {
        --primary: #F0A854;
        --primary-foreground: #10171D;
        --link: #F0A854;
      }
    }
    html[data-theme="dark"] {
      --background: #171A1F;
      --content: #171A1F;
      --card: #21252C;
      --elevated: #2A2F38;
      --sidebar: #1B1F25;
      --coin-stage: #2A2F38;
      --coin-proof-ring: #171A1F;
      --border: #343A45;
      --card-border: #343A45;
      --border-strong: #737D8F;
      --foreground: #F0EFEA;
      --muted-foreground: #A8B0BE;
      --placeholder: #8A93A2;
      --primary: #67BFE3;
      --primary-foreground: #10171D;
      --secondary: #2A2F38;
      --secondary-foreground: #F0EFEA;
      --accent: #2A2F38;
      --link: #67BFE3;
      --success: #6DD19C;
      --success-bg: #182E24;
      --warning: #F5B85C;
      --warning-bg: #302517;
      --error: #F28B82;
      --error-bg: #331D1E;
      --info: #7CC4F2;
      --info-bg: #1A2936;
    }
    html[data-theme="dark"][data-tier="junior"] {
      --primary: #F0A854;
      --primary-foreground: #10171D;
      --link: #F0A854;
    }
    @font-face {
      font-family: "Inter Local";
      font-style: normal;
      font-weight: 100 900;
      font-display: swap;
      src: url("./fonts/InterVariable.woff2") format("woff2");
    }
    body {
      font-family: "Inter Local", "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-optical-sizing: auto;
      font-feature-settings: "cv05" 1, "cv02" 1, "cv03" 1, "cv04" 1;
      text-rendering: optimizeLegibility;
      -webkit-font-smoothing: antialiased;
      -moz-osx-font-smoothing: grayscale;
    }
    h1, h2, h3, .font-display {
      font-family: "Plus Jakarta Sans", "Inter Local", "Inter", -apple-system, BlinkMacSystemFont, sans-serif;
      text-wrap: balance;
      letter-spacing: -0.02em;
    }
    h1 { letter-spacing: -0.025em; line-height: 1.18; }
    h2 { letter-spacing: -0.022em; line-height: 1.22; }
    h3 { letter-spacing: -0.015em; line-height: 1.28; }
    .tabular-nums {
      font-variant-numeric: tabular-nums;
      font-feature-settings: "tnum" 1, "cv05" 1;
    }
    .font-mono {
      font-family: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
      font-feature-settings: "tnum" 1, "zero" 1;
      font-variant-numeric: tabular-nums;
      letter-spacing: 0.015em;
    }
  </style>"""

STANDALONE_PWA_REG = """if (typeof navigator !== 'undefined' && 'serviceWorker' in navigator && window.location && /^https?:/.test(window.location.protocol)) {
    navigator.serviceWorker.register('./sw.js').catch(() => {});
  }"""


def extract_assets() -> str:
    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()
    m = re.search(r"const ASSETS = (\{.*?\});", html)
    if not m:
        raise RuntimeError("Kunne ikke finne const ASSETS i index.html")
    raw_json = m.group(1)
    parsed = json.loads(raw_json)
    if len(parsed) < 32:
        raise RuntimeError(f"Forventet >= 32 myntbilder i ASSETS, fant {len(parsed)}")
    return raw_json


def check_js_syntax(html: str, label: str) -> None:
    scripts = re.findall(r"<script(?:\s[^>]*)?>([\s\S]*?)</script>", html)
    inline_scripts = [s for s in scripts if s.strip()]
    if not inline_scripts:
        raise RuntimeError(f"Fant ingen inline <script> i {label}")
    code = inline_scripts[-1]
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tmp:
        tmp.write(code)
        tmp_path = tmp.name
    try:
        res = subprocess.run(["node", "--check", tmp_path], capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"JS syntax error i {label}:\n{res.stderr}")
    finally:
        os.unlink(tmp_path)


def check_artifact_policy(html: str) -> None:
    forbidden = [
        ":root",
        "cdn.tailwindcss.com",
        "bg-slate-",
        "bg-gray-",
        "text-white",
        "bg-white",
        "text-black",
        "bg-purple-",
        "var(--vscode-",
        "var(--app-",
        "animate-pulse",
    ]
    hits = [tok for tok in forbidden if tok in html]
    if hits:
        raise RuntimeError(f"Forbudte generative_ui-tokens funnet i artefaktet: {hits}")


def check_placeholders(html: str, label: str) -> None:
    for ph in ("<!--__HEAD_THEME_AND_PWA__-->", "/*__ASSETS_INJECT__*/", "/*__PWA_REGISTER__*/"):
        if ph in html:
            raise RuntimeError(f"Uerstattet plassholder {ph} funnet i {label}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Myntgutta prototype.html")
    parser.add_argument(
        "--artifact",
        default=DEFAULT_ARTIFACT_PATH,
        help="Optional output path for the Antigravity artifact HTML",
    )
    args = parser.parse_args()
    artifact_path = (args.artifact or "").strip()

    with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
        tpl = f.read()

    assets_json = extract_assets()

    standalone_html = (
        tpl.replace("<!--__HEAD_THEME_AND_PWA__-->", STANDALONE_HEAD)
        .replace("/*__ASSETS_INJECT__*/{}", assets_json)
        .replace("/*__PWA_REGISTER__*/", STANDALONE_PWA_REG)
    )
    artifact_html = (
        tpl.replace("<!--__HEAD_THEME_AND_PWA__-->", ARTIFACT_HEAD)
        .replace("/*__ASSETS_INJECT__*/{}", assets_json)
        .replace("/*__PWA_REGISTER__*/", "")
    )

    check_placeholders(standalone_html, "prototype.html")
    check_placeholders(artifact_html, "myntgutta_v1_prototype.html")
    check_artifact_policy(artifact_html)
    check_js_syntax(standalone_html, "prototype.html")
    check_js_syntax(artifact_html, "myntgutta_v1_prototype.html")

    with open(STANDALONE_PATH, "w", encoding="utf-8") as f:
        f.write(standalone_html)

    if artifact_path:
        parent_dir = os.path.dirname(os.path.abspath(artifact_path))
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)
        with open(artifact_path, "w", encoding="utf-8") as f:
            f.write(artifact_html)
        print(
            f"Bygg OK: prototype.html ({len(standalone_html):,} B) og "
            f"{artifact_path} ({len(artifact_html):,} B)"
        )
    else:
        print(f"Bygg OK: prototype.html ({len(standalone_html):,} B)")


if __name__ == "__main__":
    main()
