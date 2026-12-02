"""Build single-file offline copies (packs inlined) into dist/.
   python3 build.py                -> dist/BoxBlast_AllPacks.html (every pack in the manifest)
   python3 build.py gss-u2-population.js GSS_U2_BoxBlast_ReviewGame.html  -> one pack only
"""
import re, sys, pathlib
root = pathlib.Path(__file__).parent
packs = re.findall(r'"([^"]+\.js)"', (root/"packs/manifest.js").read_text(encoding="utf-8").split("];")[0])
if len(sys.argv) > 1: packs = [sys.argv[1]]
name = sys.argv[2] if len(sys.argv) > 2 else "BoxBlast_AllPacks.html"
html = (root/"index.html").read_text(encoding="utf-8")
inline = "\n".join("<script>\n" + (root/"packs"/f).read_text(encoding="utf-8") + "\n</script>" for f in packs)
html = html.replace('<script src="packs/manifest.js"></script>', inline)
import base64
kx = root/"vendor/katex"
kcss = re.sub(r'url\((fonts/[^)]+\.woff2)\)', lambda m: 'url(data:font/woff2;base64,' + base64.b64encode((kx/m.group(1)).read_bytes()).decode() + ')', (kx/"katex.min.css").read_text(encoding="utf-8"))
html = html.replace('<link rel="stylesheet" href="vendor/katex/katex.min.css">', "<style>" + kcss + "</style>")
html = html.replace('<script src="vendor/katex/katex.min.js"></script>', "<script>" + (kx/"katex.min.js").read_text(encoding="utf-8").replace("</script", "<\\/script") + "</script>")
(root/"dist").mkdir(exist_ok=True); (root/"dist"/name).write_text(html, encoding="utf-8"); print("dist/" + name, packs)
