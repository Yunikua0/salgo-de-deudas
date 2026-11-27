# Guía: publicar Salgo de Deudas en la Play Store

Datos que vas a usar en varios pasos:

| Dato | Valor |
|---|---|
| Dirección de la app | `https://yunikua0.github.io/salgo-de-deudas/` |
| ID del paquete | `io.github.yunikua0.salgodedeudas` |
| Política de privacidad | `https://yunikua0.github.io/salgo-de-deudas/privacidad.html` |

---

## Paso 1. Crear el repositorio de verificación (una sola vez)

Google necesita un archivo en `https://yunikua0.github.io/.well-known/assetlinks.json` para confirmar que la app y la página son tuyas. Ese archivo va en un repositorio aparte.

1. Entra a https://github.com/new
2. Nombre del repositorio: **`Yunikua0.github.io`** (exactamente así).
3. Déjalo **público** y **vacío** (sin README).
4. Avísale a Claude para que suba los archivos.

## Paso 2. Cuenta de desarrollador de Google Play

1. Entra a https://play.google.com/console/signup
2. Elige cuenta **personal**.
3. Paga **25 US$** (una sola vez).
4. Verifica tu identidad con tu documento oficial. Google puede tardar unos días.

## Paso 3. Crear el archivo de la app con PWABuilder

1. Entra a https://www.pwabuilder.com
2. Pega la dirección de la app y toca **Start**.
3. Toca **Package For Stores** → **Android** → **Generate Package**.
4. En las opciones:
   - **Package ID:** `io.github.yunikua0.salgodedeudas`
   - **App name:** `Salgo de Deudas`
   - **Launcher name:** `Salgo Deudas`
   - **App version:** `1.0.0` · **Version code:** `1`
   - **Signing key:** *Create new*. Llena tu nombre y país.
5. Descarga el `.zip`.

### ⚠️ Guarda muy bien estos archivos del .zip
- `signing.keystore` y `signing-key-info.txt`: son la **llave** de tu app. Si los pierdes, **nunca podrás actualizar la app**. Guárdalos en Google Drive y en una memoria USB. No los subas a GitHub.
- `assetlinks.json`: pásale su contenido a Claude.
- El archivo `.aab`: es la app que subes a Google.

## Paso 4. Crear la app en Play Console

1. **Crear app** → nombre: `Salgo de Deudas` · idioma: Español (Latinoamérica) · App · Gratis.
2. Ve a **Prueba → Prueba cerrada** → crea una versión y sube el `.aab`.
3. Ve a **Configuración → Integridad de la app → Firma de apps** y copia la **huella del certificado SHA-256** de la *clave de firma de apps*. Pásasela a Claude junto con el `assetlinks.json` del Paso 3: el archivo de verificación necesita las dos.

## Paso 5. Llenar los formularios

Las respuestas para Salgo de Deudas:

**Acceso a la app:** Toda la funcionalidad está disponible sin restricciones (no hay inicio de sesión).

**Anuncios:** No, la app no contiene anuncios.

**Clasificación del contenido:** Categoría *Utilidad, productividad, comunicación u otra*. Responde **No** a todo (violencia, sexo, apuestas, etc.). Los usuarios **no** interactúan entre sí: el buzón solo envía mensajes al desarrollador.

**Público objetivo:** 18 años o más.

**Seguridad de los datos:**
- ¿Recopila o comparte datos? **Sí, recopila** (por el buzón de sugerencias). **No comparte.**
- ¿Datos encriptados en tránsito? **Sí.**
- ¿Los usuarios pueden pedir que se borren sus datos? **Sí** (desde el buzón).
- Datos recopilados:
  - **Información personal → Dirección de correo:** opcional. Propósito: *Comunicaciones del desarrollador*.
  - **Actividad en la app → Otro contenido generado por el usuario** (el mensaje): opcional. Propósito: *Comunicaciones del desarrollador*.
- Las deudas **no cuentan como recopiladas**: nunca salen del teléfono.

**Funciones financieras:** Indica que la app **no ofrece préstamos, créditos, inversiones ni transferencias**. Es una herramienta para organizar deudas personales. Si te pide explicarlo, usa: *"Salgo de Deudas es una calculadora y organizador de deudas personales. No presta dinero, no ofrece créditos ni se conecta con bancos. Los datos se guardan solo en el dispositivo del usuario."*

**Apps gubernamentales / de salud / noticias:** No.

**Ficha de Play Store:** copia los textos de `FICHA.md` y sube las imágenes de esta carpeta.

## Paso 6. Prueba cerrada con 12 personas por 14 días

Las cuentas personales nuevas deben hacer esto antes de publicar para todos.

1. En **Prueba cerrada → Testers**, crea una lista con los correos de Gmail de **al menos 12 personas** con Android.
2. Comparte con ellas el enlace de prueba que te da Play Console. Cada una debe tocarlo, aceptar y **instalar la app**.
3. Deben mantenerla instalada **14 días seguidos**. Pídeles que la abran de vez en cuando.

## Paso 7. Pedir acceso a producción

Después de los 14 días, en el **Panel** aparece **Solicitar acceso a producción**. Responde las preguntas sobre la prueba (qué probaron, qué mejoraste). Google revisa en unos días y luego publicas la versión en **Producción**.

---

## Cómo saber si la verificación funciona
Abre la app instalada. Si arriba aparece una **barra con la dirección de la página**, la verificación del Paso 4 todavía no está lista o le falta una huella. Pásale a Claude las dos huellas y se arregla sin volver a subir la app.

## Actualizar la app en el futuro
Los cambios a la página se ven en la app automáticamente; **no hace falta subir una versión nueva** a la Play Store. Solo se sube otra versión si cambias el nombre, el ícono o el ID del paquete.
