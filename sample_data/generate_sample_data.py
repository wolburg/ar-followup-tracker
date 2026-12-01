"""Genera datos de ejemplo 100% ficticios (nombres, cuentas e importes aleatorios)."""
import random, datetime, pathlib
from openpyxl import Workbook

random.seed(42)
out = pathlib.Path(__file__).parent
today = datetime.date.today()

names = ["Alpha Demo Co", "Beta Sample Ltd", "Gamma Example Inc", "Delta Test Corp",
         "Epsilon Fictional LLC", "Zeta Placeholder SA", "Eta Mock Industries", "Theta Dummy Group"]
companies = {"1001": "10", "1002": "20"}
accounts = [(str(9000001 + i), n) for i, n in enumerate(names)]

# Excel de clientes (Customer, nombre 1, Company Code)
wb = Workbook(); ws = wb.active; ws.title = "CUSTOMER MASTER"
ws.append(["Customer", "nombre 1", "Company Code"])
for cta, n in accounts[:-1]:          # el último queda sin cliente a propósito (demuestra el aviso)
    for cc in companies:
        ws.append([cta, n, cc])
wb.save(out / "sample_customers.xlsx")

# Export tipo FBL5N
wb = Workbook(); ws = wb.active; ws.title = "Sheet1"
ws.append(["Cuenta", "Cliente", "Clave de referencia", "Clase de documento", "Nº documento",
           "Referencia", "Fecha de documento", "Importe en moneda doc.", "Moneda", "Texto"])
doc = 1900000000
for _ in range(120):
    cta, n = random.choice(accounts)
    cc = random.choice(list(companies))
    clase = random.choices(["RV", "DB", "DZ", "RW", "RX", "Z1"], [60, 10, 10, 8, 8, 4])[0]
    imp = round(random.uniform(100, 9000), 2)
    if clase in ("DZ", "RW"): imp = -imp
    if clase == "DB" and random.random() < .4: imp = -imp
    doc += random.randint(1, 50)
    ref = companies[cc] + f"{random.randint(0, 99999999):08d}"
    clave = f"{random.randint(0, 9999999999):010d}{cc}{random.randint(0, 9999):04d}"
    fecha = today - datetime.timedelta(days=random.randint(1, 150))
    ws.append([cta, n, clave, clase, doc, ref, fecha, imp, "USD", f"Demo item {doc}"])
wb.save(out / "sample_sap_export.xlsx")
print("OK")
