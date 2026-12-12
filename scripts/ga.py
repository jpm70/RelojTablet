"""Lee Google Analytics 4 y escribe out/ga.json con cifras agregadas.

Credenciales: JSON de una cuenta de servicio en GA_CREDENTIALS (con rol Lector en la propiedad).
Propiedad: GA_PROPERTY. No se publican páginas ni ciudades, solo totales y reparto por sitio.
"""
import datetime
import json
import os

from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import (
    DateRange, Dimension, Metric, OrderBy, RunRealtimeReportRequest, RunReportRequest,
)

info = json.loads(os.environ["GA_CREDENTIALS"])
prop = "properties/%s" % os.environ["GA_PROPERTY"]
client = BetaAnalyticsDataClient.from_service_account_info(info)

rt = client.run_realtime_report(RunRealtimeReportRequest(
    property=prop, metrics=[Metric(name="activeUsers")]))
activos = int(rt.rows[0].metric_values[0].value) if rt.rows else 0

rep = client.run_report(RunReportRequest(
    property=prop,
    date_ranges=[
        DateRange(start_date="today", end_date="today", name="hoy"),
        DateRange(start_date="6daysAgo", end_date="today", name="dias7"),
        DateRange(start_date="27daysAgo", end_date="today", name="dias28"),
    ],
    metrics=[Metric(name="activeUsers"), Metric(name="sessions"), Metric(name="screenPageViews")],
))
periodos = {}
for row in rep.rows:
    nombre = row.dimension_values[0].value
    u, s, v = [int(m.value) for m in row.metric_values]
    periodos[nombre] = {"usuarios": u, "sesiones": s, "vistas": v}
vacio = {"usuarios": 0, "sesiones": 0, "vistas": 0}

hosts = client.run_report(RunReportRequest(
    property=prop,
    dimensions=[Dimension(name="hostName")],
    metrics=[Metric(name="sessions")],
    date_ranges=[DateRange(start_date="6daysAgo", end_date="today")],
    order_bys=[OrderBy(metric=OrderBy.MetricOrderBy(metric_name="sessions"), desc=True)],
    limit=5,
))
sitios = []
for row in hosts.rows:
    h = row.dimension_values[0].value
    if h.startswith("www."):
        h = h[4:]
    sitios.append({"sitio": h, "sesiones": int(row.metric_values[0].value)})

GRUPOS = {
    "Organic Search": "Buscadores", "Direct": "Directo", "Organic Social": "Redes",
    "Paid Social": "Redes", "Referral": "Enlaces", "Email": "Correo",
}
orig = client.run_report(RunReportRequest(
    property=prop,
    dimensions=[Dimension(name="sessionDefaultChannelGroup")],
    metrics=[Metric(name="sessions")],
    date_ranges=[DateRange(start_date="6daysAgo", end_date="today")],
))
reparto = {}
for row in orig.rows:
    n = GRUPOS.get(row.dimension_values[0].value, "Otros")
    reparto[n] = reparto.get(n, 0) + int(row.metric_values[0].value)
origen = [{"origen": k, "sesiones": v} for k, v in sorted(reparto.items(), key=lambda kv: -kv[1])]

fu = client.run_report(RunReportRequest(
    property=prop,
    dimensions=[Dimension(name="sessionSource")],
    metrics=[Metric(name="sessions")],
    date_ranges=[DateRange(start_date="6daysAgo", end_date="today")],
    order_bys=[OrderBy(metric=OrderBy.MetricOrderBy(metric_name="sessions"), desc=True)],
    limit=8,
))
fuentes = []
for row in fu.rows:
    f = row.dimension_values[0].value
    if f in ("(direct)", "(not set)", ""):
        continue
    if f in ("lnkd.in", "linkedin.com", "linkedin", "com.linkedin.android"):
        f = "linkedin"
    fuentes.append({"fuente": f, "sesiones": int(row.metric_values[0].value)})
agr = {}
for x in fuentes:
    agr[x["fuente"]] = agr.get(x["fuente"], 0) + x["sesiones"]
fuentes = [{"fuente": k, "sesiones": v} for k, v in sorted(agr.items(), key=lambda kv: -kv[1])][:5]

out = {
    "fuentes": fuentes,
    "origen": origen,
    "activos": activos,
    "hoy": periodos.get("hoy", vacio),
    "dias7": periodos.get("dias7", vacio),
    "dias28": periodos.get("dias28", vacio),
    "sitios": sitios,
    "actualizado": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}
os.makedirs("out", exist_ok=True)
json.dump(out, open("out/ga.json", "w"), ensure_ascii=False)
print("ga.json: activos", activos, "· 7 días", out["dias7"])
