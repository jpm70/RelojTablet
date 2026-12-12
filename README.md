# RelojTablet

Reloj de sobremesa con el tiempo de Alicante, pensado para tablets Android antiguas (probado en una Galaxy Tab 3 7.0 con Android 4.4 y Chrome 36).

- Una sola página (`index.html`), sin dependencias, en JavaScript antiguo (ES5).
- A la izquierda, hora con segundos y fecha. **Toca la hora** para abrir un **pomodoro** (Trabajo 25 / Descanso 5, con aviso sonoro).
- A la derecha, siete paneles que rotan cada 15 segundos (o al tocarlos):
  1. Tiempo: temperatura, sensación, humedad, viento, mínima/máxima, lluvia, UV, sol y próximas 12 horas.
  2. Calidad del aire y polen.
  3. Estado del mar: temperatura del agua y oleaje.
  4. Fase lunar (calculada en la propia página).
  5. Consejo de ciberseguridad del día.
  6. Tráfico de Alicante: incidencias y velocidad en detectores de la DGT (datos de [alicante-traffic-live](https://github.com/jpm70/alicante-traffic-live)).
  7. Cámaras de tráfico en directo del Ayuntamiento de Alicante (10 cámaras que se van alternando).
- Los datos vienen de [Open-Meteo](https://open-meteo.com/) y se piden directamente desde la página.
- Modo noche automático (23:00–07:00) y diseño horizontal o vertical.

## En la tele (mando)

También funciona con el mando de una TV (probado en una LG con webOS 4.5, como app [Reloj de GhostHome](https://github.com/jpm70/GhostHome)) o con el teclado:
- Reloj: **◀ ▶** cambian de panel y **OK** abre el pomodoro.
- Pomodoro: **◀ ▶** eligen botón, **OK** lo pulsa y **Atrás** vuelve al reloj.

## Android antiguo

Un Android 4.4 no confía en los certificados actuales de Let's Encrypt. Para que cargue por HTTPS hay que instalar en la tablet los certificados raíz oficiales *ISRG Root X1* e *ISRG Root X2* (desde <https://letsencrypt.org/certificates/>); para las cámaras, además, la raíz *USERTrust RSA Certification Authority* (Sectigo), y mantener la fecha y hora correctas.

## Cambiar de ciudad

Edita `LUGAR`, `LAT` y `LON` en `index.html`.
