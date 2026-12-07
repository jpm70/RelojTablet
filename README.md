# RelojTablet

Reloj de sobremesa con el tiempo de Alicante, pensado para tablets Android antiguas (probado en una Galaxy Tab 3 7.0 con Android 4.4 y Chrome 36).

- Una sola página (`index.html`), sin dependencias, en JavaScript antiguo (ES5).
- Hora con segundos, fecha, temperatura, sensación, humedad, viento, mínima/máxima, lluvia, UV, sol y previsión de las próximas 12 horas.
- Los datos vienen de [Open-Meteo](https://open-meteo.com/) y se piden directamente desde la página cada 5 minutos.
- Modo noche automático (23:00–07:00) y diseño horizontal o vertical.

## Android antiguo

Un Android 4.4 no confía en los certificados actuales de Let's Encrypt. Para que cargue por HTTPS hay que instalar en la tablet los certificados raíz oficiales *ISRG Root X1* e *ISRG Root X2* (desde <https://letsencrypt.org/certificates/>), y mantener la fecha y hora correctas.

## Cambiar de ciudad

Edita `LUGAR`, `LAT` y `LON` en `index.html`.
