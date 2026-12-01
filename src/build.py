# Genera index.html (archivo unico, sin dependencias) a partir de app.src.html + SheetJS
import pathlib
d = pathlib.Path(__file__).parent
html = (d / "app.src.html").read_text(encoding="utf-8")
lib = (d / "xlsx.full.min.js").read_text(encoding="utf-8").replace("</script", r"<\/script")
(d.parent / "index.html").write_text(html.replace("/*XLSXLIB*/", lib), encoding="utf-8")
print("OK")
