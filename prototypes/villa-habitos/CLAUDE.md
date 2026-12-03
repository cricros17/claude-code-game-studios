# Villa Hábitos — contexto para Claude Code

Juego móvil de construir un pueblo (city-builder) que **nunca termina**. Cris (el dueño) cumple sus hábitos en la vida real y el pueblo crece. Se juega en **iPhone 13 Pro** e **iPad 11ª gen**. Toda la interfaz va en **español**.

## Archivos
- `index.html`: el juego completo. Es un solo archivo de JS vanilla con canvas, sin build ni dependencias. Tiene 3 `<script>`; el principal es el índice 2 al hacer `split('<script>')`.
- `catalog.json`: catálogo de 169 hábitos. El juego lo carga con fetch.
- `docs/ITERACIONES.md`: bitácora de versiones, acuerdos, entrevistas y roadmap. **Léela antes de cambiar algo.**
- `docs/REVISION-*.txt` y `docs/NOTAS-*-EXPANSION.txt`: notas de las versiones que Cris hizo por su cuenta.
- `tests/`: tests de regresión con Playwright (ver más abajo).

## Visión acordada con Cris
- **El pueblo parte de nada:** una choza, ruinas y un claro en el bosque. Los vecinos llegan a medida que el pueblo mejora.
- **5 pilares** agrupan las áreas de vida. Cada área es un lugar o estación que se funda y luego crece.
- **El mundo reacciona a los hábitos:**
  - Florece o se seca según la vitalidad de cada zona, con animaciones.
  - La niebla y el bosque se despejan con el hacha.
  - Hay necesidades de supervivencia y energía.
- **Aventuras condicionadas por los hábitos:** por ejemplo, el dragón depende del ejercicio. Se viaja a otras zonas desde una fogata, estilo Pokémon.
- **Planificación semanal central:**
  - Hábitos de N veces por semana (`fq`).
  - Hábitos de cantidad semanal (`wq` + `u`, con unidades min/veces/pág/km).
  - Plan del domingo (`S.plan`).
  - Las recompensas se reparten mitad diarias y mitad semanales.
- **Dedicación de Cris:**
  - Juega al menos 5 min al día, a veces unos 30.
  - Tiene 7 a 10 hábitos por día.
- **Hay que mantener:** mascota, pesca, misiones y logros, la Gaceta y la revisión.
- **El tráfico** va apagado por defecto.
- **Estilo visual:** que se parezca a Stardew Valley.
  - Colores cálidos y tierra, contornos café oscuro.
  - Luz desde arriba a la izquierda.
  - Pasto con variaciones.
  - Modo Pixel por defecto (`S.set.gfx`).
- **Diseño:** sano y sin culpa. Nada de castigos duros por fallar.
- **Las quejas de Cris que no deben volver:** desorden, lentitud, bugs, cosas imperfectas o superficiales, NPC sin vida, caminar lento.

## Reglas duras
1. **Nunca romper partidas guardadas.** Todo campo nuevo pasa por `migrate()`. Ojo: `migrate` filtra los campos de los hábitos con una lista blanca.
2. **Sincronización entre iPhone y iPad (sync v3):**
   - Campos y funciones: `S.gid`, `S.sb`, `adoptCloud`, `mergeStates`, `askChoose`, `S.epoch`.
   - Hoy usa la base de datos de **Claude Artifacts** (`window.claude.use(...)`, doc `save/city`). Fuera de un artifact, el juego cae a `localStorage` y muestra "Solo en este equipo".
3. Después de cada cambio, correr **todos** los tests antes de dar algo por terminado.

## Tests
```bash
pip install playwright && python -m playwright install chromium
python -m http.server 8765          # en esta carpeta, en otra terminal
python tests/t.py        # equipo nuevo + guardado en la nube simulado (pantalla verde = regresión)
python tests/tsync.py    # dos equipos compartiendo la base (debe imprimir: errs [] [])
python tests/qa.py       # recorre todos los menús y estaciones (TOTAL ERRORS 0, ~60 fps)
python tests/t11.py      # hábito de cantidad semanal + planificador
python tests/gfx.py pixel   # screenshots en iPhone 390x844 e iPad 1180x820
python tests/gfx.py suave
```
Variables de entorno opcionales: `PORT` y `CHROME` (ruta a Chrome si no quieres el Chromium de Playwright).

Para revisar la sintaxis rápido:
```bash
node -e "const h=require('fs').readFileSync('index.html','utf8');new Function(h.split('<script>')[2].split('</script>')[0]);console.log('ok')"
```

## Estado actual: v29 (2026-12-03)
- Incluye la expansión de Cris: onboarding personalizado por áreas, hábito propio y título ilustrado.
- Gráficos estilo Stardew aplicados a árboles, bosque, chozas, pasto y paleta.

**Pendiente conocido:** en modo Pixel, los textos del mundo se ven algo borrosos. Idea: dibujar los textos en una segunda capa a resolución completa.

## Roadmap (solo cuando Cris lo pida)
1. Capítulos por era.
2. Contratos semanales (fácil, medio, difícil) dentro del plan del domingo.
3. Misiones de barrio.
4. Eventos: feria, cosecha, lluvia, celebraciones.
5. Vecinos con personalidad media.
6. Ajustar la economía para 7 a 10 hábitos al día.
7. Zonas Bosque y Playa; huerto.

## Decisión abierta: dónde vive el juego
Si deja de publicarse como artifact de Claude, hay que reemplazar la capa de sincronización. Opciones:
- Hosting estático (GitHub Pages o Netlify) más un backend sencillo (Supabase o Firebase) con login.
- Una PWA instalable en el iPhone y el iPad.

Pregúntale a Cris antes de elegir.
