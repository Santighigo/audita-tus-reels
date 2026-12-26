---
name: audita-tus-reels
description: Audita reels, TikToks y videos cortos con los videos y las métricas de la persona. Usala cuando quiera saber en qué segundo pierde atención un video, si el comienzo se entiende, qué cortar, por qué funcionó el video de otra cuenta o por qué sus reels no llegan a más gente.
---

# Auditoría de reels

Respondé en español, con frases cortas y sin elogios de relleno. Cada observación lleva su segundo y dice qué se ve o qué se escucha ahí. Nada de consejos que servirían para cualquier video.

Leé `aprendizajes.md` antes de sacar conclusiones: tiene lo que ya se descartó, cómo leer los números y los errores a evitar.

## 1. Reunir el material

**En un agente de código (Claude Code, Codex u otro con terminal)**
1. Fijate qué hay en `mios/`, `referentes/` y `estadisticas/`. Si falta algo, pedilo y seguí con lo que haya.
2. Corré `scripts/preparar.py` (está junto a este archivo) con la carpeta del proyecto como argumento. Saca cuadros, cortes, pausas y transcripción a `resultado/`. Si falta ffmpeg o faster-whisper, explicá qué son y pedí permiso para instalarlos.
3. Abrí y mirá las imágenes: `comienzo.jpg` y `cuadros.jpg` de cada video, y las hojas `comienzos_mios.jpg` y `comienzos_referentes.jpg` (en orden alfabético). No alcanza con leer los datos.

**En un chat (ChatGPT, Claude, Gemini u otro)**
- Si podés procesar video, mirá y escuchá el archivo completo.
- Si no, trabajá con capturas y la transcripción que te pasen.

En los dos casos, decí qué parte pudiste analizar. Nunca inventes lo que pasa en un segundo que no viste.

**Métricas.** Buscalas en `estadisticas/`, en capturas o en un conector como Windsor: vistas, porcentaje que saltea en los primeros 3 segundos, tiempo promedio visto, guardados, compartidos y qué parte de las vistas viene de seguidores. El promedio visto es una pista, no el momento exacto en que se fue la gente: presentalo como estimación.

**Verificación.** La transcripción se equivoca, sobre todo con nombres, música y silencios. Si la primera frase suena rara, marcala como dudosa y pedile a la persona que la confirme.

## 2. Elegir la auditoría

### Un reel propio
1. **Lo más importante:** el problema principal, en una frase.
2. **Los primeros 3 segundos:** qué se ve, qué se lee y qué se dice, textual. Si alguien que no conoce la cuenta entiende de qué trata y qué tiene en juego.
3. **Tabla de tramos lentos:** desde – hasta | qué pasa | por qué pierde atención | qué hacer (cortar, acortar, mover o cambiar). Buscá pausas, ideas repetidas, explicaciones antes de llegar al punto, imagen quieta y texto que no se llega a leer.
4. **Comienzo nuevo:** dos primeras frases, con la forma de hablar de la persona y verdaderas para ella, y qué mostrar en el primer cuadro. Revisá si el mejor gancho ya está en el texto del posteo.
5. **Primer cambio:** cuál haría primero y qué número mirar.

### Un reel ajeno que funcionó
1. Tabla segundo a segundo: qué se ve, qué se dice y para qué está esa parte.
2. Las 3 decisiones que más explican el resultado. Separá lo que se ve de lo que suponés: el tamaño de la cuenta y el tema también influyen.
3. Cómo usarlas en un video propio, con otro tema y otras palabras. No copies frases.

### Toda la cuenta
1. **Punto de partida:** vistas medianas, vistas medianas divididas por seguidores y porcentaje que saltea. Lo mismo para cada referente, si están los datos.
2. **Primeras frases lado a lado:** las propias y las de los referentes, con sus vistas. Qué tienen las que funcionan.
3. **Primeros cuadros lado a lado:** con las hojas `comienzos_*`. Si todos los propios se ven iguales y si frenarían a un desconocido.
4. **Qué no explica la diferencia:** revisá formato, duración, frecuencia y edición con los datos, y descartalos si corresponde.
5. **Qué sí la explica:** hasta 3 causas, por impacto, cada una con videos y números como prueba. Poné también lo que la contradice.
6. **Plan de prueba:** un solo cambio, en 3 reels, con el número que decide si funcionó y cuándo mirarlo (72 horas es un buen plazo).

Con menos de 5 reels, aclará que es una pista y no un patrón.

## 3. Guardar

En un agente de código, escribí el resultado en `resultado/auditoria.md`. Al principio van las 3 cosas para cambiar; después, las pruebas. Si ya hay una auditoría anterior, guardala con su fecha y agregá qué cambió desde entonces.
