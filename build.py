#!/usr/bin/env python3
import os

base = os.path.dirname(os.path.abspath(__file__))

# Read CSS from gen.py's css variable - just inline it here
css = open(os.path.join(base, "gen.py")).read()  # won't use this

# Actually let's just read the JS
with open(os.path.join(base, "app.js"), "r") as f:
    js = f.read()

css = r"""*{margin:0;padding:0;box-sizing:border-box}
body{background:#1a1a2e;color:#e0e0e0;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;min-height:100vh;padding:20px}
h1{text-align:center;font-size:1.8rem;margin-bottom:8px;background:linear-gradient(135deg,#00d2ff,#7b2ff7);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.sub{text-align:center;color:#888;font-size:.9rem;margin-bottom:24px}
.wrap{max-width:1100px;margin:0 auto}
.toolbar{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:16px}
.btn{padding:8px 16px;border:none;border-radius:6px;cursor:pointer;font-size:.85rem;transition:all .2s;font-weight:500}
.bp{background:#7b2ff7;color:#fff}.bp:hover{background:#6a1fe0}
.bd{background:#e74c3c;color:#fff}.bd:hover{background:#c0392b}
.bs{background:#2d2d44;color:#e0e0e0;border:1px solid #444}.bs:hover{background:#3d3d54}
.bc{background:linear-gradient(135deg,#00d2ff,#7b2ff7);color:#fff;font-size:.9rem;padding:10px 24px}
.bc:hover{opacity:.9}.bc.ok{background:#00b894!important;background-image:none!important}
.tw{overflow-x:auto;margin-bottom:24px;border-radius:8px;border:1px solid #2d2d44}
table{border-collapse:collapse;width:100%;min-width:400px}
th,td{border:1px solid #2d2d44;padding:0}
th{background:#16213e}td{background:#1a1a2e}
.as{display:flex;justify-content:center;gap:2px;padding:4px}
.ab{width:28px;height:24px;border:1px solid #444;background:transparent;color:#aaa;cursor:pointer;border-radius:3px;font-size:.7rem;display:flex;align-items:center;justify-content:center}
.ab.on{background:#7b2ff7;color:#fff;border-color:#7b2ff7}
.ci{width:100%;min-width:80px;padding:8px 10px;background:transparent;border:none;color:#e0e0e0;font-size:.9rem;outline:none}
.ci:focus{background:#16213e}
th .ci{font-weight:600;text-align:center}
.ra{width:36px;background:#16213e;text-align:center;vertical-align:middle}
.rx{background:none;border:none;color:#e74c3c;cursor:pointer;font-size:1.1rem;opacity:.5;transition:opacity .2s}
.rx:hover{opacity:1}
.ps{margin-top:16px}
.pl{font-size:.9rem;color:#888;margin-bottom:8px;display:flex;justify-content:space-between;align-items:center}
.pb{background:#0f0f23;border:1px solid #2d2d44;border-radius:8px;padding:16px;font-family:'SF Mono','Fira Code',monospace;font-size:.85rem;line-height:1.6;overflow-x:auto;white-space:pre}
.ca{width:100%;min-height:80px;background:#0f0f23;border:1px solid #2d2d44;border-radius:8px;padding:12px;color:#e0e0e0;font-family:monospace;font-size:.85rem;resize:vertical;margin-bottom:10px}
.cs{margin-bottom:20px;padding:16px;background:#16213e;border-radius:8px;border:1px solid #2d2d44}
.cs summary{cursor:pointer;color:#00d2ff;font-size:.9rem}
.fw{margin-top:10px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:10px}
.ss{padding:6px 10px;background:#0f0f23;border:1px solid #444;border-radius:4px;color:#e0e0e0;font-size:.85rem}
.rt{margin-top:16px;overflow-x:auto}
.rt table{border-collapse:collapse;width:auto;min-width:auto}
.rt th,.rt td{border:1px solid #444;padding:8px 14px;font-size:.85rem}
.rt th{background:#7b2ff7;color:#fff}.rt td{background:#16213e}
footer{text-align:center;color:#555;font-size:.75rem;margin-top:40px;padding:20px 0}"""

body = """<div class="wrap">
<h1>&#x1F4CA; AI Markdown Table Generator</h1>
<p class="sub">Create beautiful Markdown tables visually</p>
<details class="cs"><summary>&#x1F4C2; Import CSV</summary>
<div class="fw">
<label>Separator: <select id="sep" class="ss"><option value=",">Comma</option><option value="&#9;">Tab</option><option value=";">Semicolon</option></select></label>
<label class="btn bs" style="cursor:pointer">Upload CSV<input type="file" id="csvF" accept=".csv,.tsv,.txt" style="display:none"></label>
</div>
<textarea id="csvT" class="ca" placeholder="Paste CSV here..."></textarea>
<button class="btn bp" onclick="impCSV()">Import</button>
</details>
<div class="toolbar">
<button class="btn bp" onclick="addR()">+ Row</button>
<button class="btn bp" onclick="addC()">+ Column</button>
<button class="btn bd" onclick="delR()">&#x2212; Row</button>
<button class="btn bd" onclick="delC()">&#x2212; Column</button>
<button class="btn bs" onclick="reset()">Reset</button>
</div>
<div class="tw"><table id="tbl"></table></div>
<div class="ps"><div class="pl"><span>Markdown Output</span><button class="btn bc" id="cpB" onclick="cpMD()">&#x1F4CB; Copy</button></div><div class="pb" id="mdO"></div></div>
<div class="ps"><div class="pl"><span>Rendered Preview</span></div><div class="rt" id="prev"></div></div>
</div>
<footer>AI Markdown Table Generator</footer>"""

monetize = '<script src="https://alwingulla.com/88/tag.min.js" data-zone="130747" async data-cfasync="false"></script>'

html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AI Markdown Table Generator</title>
<style>
{css}
</style>
</head>
<body>
{body}
<script>
{js}
</script>
{monetize}
</body>
</html>"""

out = os.path.join(base, "index.html")
with open(out, "w") as f:
    f.write(html)

print(f"Written {os.path.getsize(out)} bytes to index.html")
