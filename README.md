# Salgo de Deudas

Planificador gratuito para salir de deudas y ahorrar, pensado para Latinoamérica.

- Eliges tu país y la página usa tu moneda, los nombres de tasas de tu banco y ejemplos de tiendas que conoces.
- Agregas tus deudas con un formulario o escribiéndolas con tus palabras ("Compré un celular en 15,000 y pago 3,000 al mes").
- Registras cada pago (mensual, quincenal o abono extra) y ves tu historial.
- Compara los métodos Avalancha y Bola de nieve, y te dice en qué fecha quedas libre.
- Metas de ahorro con depósitos, retiros, historial y fecha estimada para llegar.
- Pantalla de inicio "¿Qué quieres hacer?" con recordatorios de pago.
- ¿Cuánto me sobra al mes? (presupuesto), ¿Cuánto me cuesta de verdad? (compras a plazos),
  san o tanda, lo que me deben, ¿me conviene un préstamo para pagar mis tarjetas?,
  fondo de emergencia y copia de seguridad de los datos.
- Preguntas frecuentes con buscador (botón "Ayuda" arriba).
- Deudas en dólares o euros, con tipo de cambio que se actualiza solo.
- Sin registro: los datos se guardan solo en el navegador de cada persona.
- Se puede instalar como app y funciona sin internet.
- Buzón de sugerencias que llega por correo (Web3Forms).

## Archivos

| Archivo | Para qué es |
|---|---|
| `src/salgo.html` | La fuente. Es la versión que se publica en Claude como Artifact. |
| `index.html` | La página completa que sirve GitHub Pages. Se genera con `build.py`. |
| `build.py` | Convierte `src/salgo.html` en `index.html` y genera `sw.js`. |
| `src/sw.js` | Fuente del modo sin internet. `build.py` le pone la versión. |
| `manifest.webmanifest`, `icons/` | Lo que hace que la página se pueda instalar como app. |
| `privacidad.html` | Política de privacidad (la pide la Play Store). |
| `play-store/` | Ícono, imágenes, textos de la ficha y `GUIA.md` para publicar en Google Play. |

Después de cambiar `src/salgo.html`, ejecuta:

```bash
python3 build.py
```

## Publicar en GitHub Pages

1. En el repositorio, entra a **Settings → Pages**.
2. En **Source** elige **Deploy from a branch**, rama `main`, carpeta `/ (root)`.
3. Guarda. En uno o dos minutos la página queda en `https://<tu-usuario>.github.io/<nombre-del-repo>/`.

## Tipo de cambio

Se consulta a [ExchangeRate-API](https://www.exchangerate-api.com/) (`open.er-api.com`, gratis y sin clave) y se guarda en el navegador por 6 horas. Si no hay conexión, la página usa un valor aproximado que la persona puede cambiar.

No es asesoría financiera.
