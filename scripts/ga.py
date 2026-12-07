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

out = {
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
