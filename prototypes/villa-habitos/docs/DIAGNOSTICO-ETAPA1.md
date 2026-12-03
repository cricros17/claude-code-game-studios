# Villa Hábitos — Etapa 1: diagnóstico (v32, 2026-12-03)

Sin cambios al juego. Datos medidos en Chrome headless, en este equipo y sin GPU. "Por código" = lo leí en el código pero no lo reproduje.

## Resumen de una página

**Visión (palabras de Cris):** "Parto de la nada (una choza, sin gente) y, con mis hábitos y aventuras condicionadas por ellos, llego a un pueblo muy desarrollado. El corazón: mis hábitos lo hicieron posible. Sin historia fija, largo pero alcanzable, con muchísimo contenido y un mundo vivo. Juego mínimo 5 minutos al día y a veces 30. Quiero por igual pueblo, un mundo que florece o se seca y minijuegos. Se usa en iPad y iPhone, y es mi central para organizarme."

**Ciclo principal hoy:** cumples un hábito en la vida real → lo marcas en su estación → ganas XP, monedas y el material de su pilar → la zona florece y suben las necesidades de la choza → construyes en lotes → los lotes producen monedas por hora mientras el barrio esté despierto (con un hábito hoy o ayer) → la era del pueblo sube.

**Qué existe:** 9 estaciones en 5 pilares; hábitos diarios, N por semana y de cantidad semanal; plan del domingo; 74 lotes con 6 niveles de edificio; monte con hacha; vitalidad por zona; 4 eras; dragón; pesca (12 peces); mascota; misiones diarias; 29 logros; Gaceta; diario; respaldo; sincronización v3.

**Qué falta:** progreso de 4 a 6 meses (hoy todo se completa en ~30 días); en qué gastar las monedas a largo plazo; próximo desbloqueo siempre visible; vecinos con memoria y amistad; zonas Bosque y Playa (anunciadas como "pronto"); huerto; resumen al volver; íconos dibujados (hoy son emojis).

**Conservar:** mascota, pesca, misiones, logros, Gaceta, revisión semanal, el progreso y la sincronización.

**Evitar:** desorden, lentitud, bugs, sensación de poco cuidado, copiar personajes, arte o nombres de otros juegos, premiar cosas que no dependan de los hábitos por encima de ellos.

**Fuera por ahora:** dónde vive el juego (artifact o PWA), autos y tráfico, la intro cinemática conversada antes (queda para la etapa 6, "primer minuto").

## 1. Errores y lentitud

| Punto | Estado | Dato |
|---|---|---|
| Errores al abrir y en todos los menús | cumple | qa.py: 0 errores en 13 menús y 10 estaciones |
| 404 al abrir en equipo nuevo | roto (leve) | falta `favicon.ico`; sin efecto en el juego |
| Fluidez en celular | cumple (headless) | qa.py 60 fps; escena del bosque iPhone@3: 43 fps (v29: 45) |
| Fluidez en iPad horizontal | no comprobado en equipo real | headless sin GPU: 14 fps (v29: 14,5). El 94–97 % del tiempo es rasterizado, no JS. Hay que medirlo en el iPad real |
| Batería | falta | redibuja todo a 60 fps aunque nada se mueva (62 cuadros/s en reposo); no baja el ritmo en reposo |
| Memoria | cumple | 8 MB de JS. Suelo: hasta 14 bloques de 768×768 (~33 MB de imagen) más la capa de texto (~8 MB en iPhone) |
| Tamaño y carga | cumple | index.html 387 KB + catalog.json 116 KB; carga en 0,42 s local |

## 2. Guardado

| Punto | Estado | Dato |
|---|---|---|
| Partida dañada en el equipo | roto | JSON cortado → el juego parte de cero (27 hábitos por defecto, onboarding otra vez) sin avisar. El texto dañado se pierde con el siguiente guardado. Comprobado |
| Restaurar respaldo mal pegado | roto | pegar `{}` reinicia la partida sin pedir confirmación ni permitir deshacer (onb 1→0). Comprobado |
| Restaurar un respaldo antiguo | roto (por código) | si el respaldo tiene un `epoch` menor que la nube, `mergeStates` se queda con la nube y deshace la restauración en silencio |
| Conflicto entre iPhone e iPad | roto (por código) | se unen los registros de hábitos, pero monedas, materiales, lotes, peces, misiones, cofre y decoración se toman enteros del equipo más reciente. Lo que ganaste en el otro equipo se pierde, aunque el hábito queda marcado. Un hábito desmarcado en un equipo vuelve a aparecer (la unión no sabe borrar) |
| Valores fuera de rango | cumple a medias | `migrate` limita monedas, XP, carnada, energía y campos de hábito. No revisa `need`, `amt`, `drg`, `decor`, `hats` ni `fish.caught` |
| Sync en vivo | cumple | tsync.py `errs [] []` |

## 3. Equilibrio (simulación de 180 días con las fórmulas del código)

Supuestos: 8 hábitos al día en 5 áreas, dificultad media, 80 % cumplidos, recolectar 2 veces al día, construir lo mejor que alcance.

| Día | Edificios | Niveles de las 5 áreas | Era | Monedas guardadas | Monedas/día de edificios | Monedas/día de hábitos |
|---|---|---|---|---|---|---|
| 7 | 28 | 3,3,3,3,2 | villa | 518 | 322 | ~64 |
| 14 | 40 | 4,4,4,3,3 | villa | 3 264 | 624 | ~64 |
| 30 | **45 (todo)** | 5,5,5,4,4 | **ciudad** | 15 948 | 1 035 | ~64 |
| 60 | 45 | 5,5,5,5,5 (máximo) | ciudad | ~56 000 | 1 122 | ~64 |
| 180 | 45 | máximo | ciudad | **~212 000** | 1 122 | ~64 |

- **Los edificios pagan el 88 % de las monedas** (186 k de 212 k a los 6 meses). Choca con "Evitar": premia algo que no depende de los hábitos más que los hábitos. Un hábito da 10 monedas; un edificio nivel 6 da 50 cada 8 h.
- **Tramo muerto:** desde el día ~30 ya no queda nada que construir, y desde el día ~60 ninguna estación sube de nivel (el XP máximo, 800, se alcanza en 30–40 días). La meta de 4–6 meses no se cumple.
- **Compras inútiles:** en 6 meses se gastan 9 460 de 212 000 monedas. Lo más caro de la tienda cuesta 500.
- **Truco de deshacer:** marcar y desmarcar un hábito en su vez 66 da +33 monedas por ciclo, con fuegos artificiales cada vez (comprobado: 30 → 63 → 96 → 129). La mascota también gana XP sin límite.
- **Misiones ≈ hábitos:** ~78 monedas al día cada una. Sirven, porque dependen de los hábitos.

## 4. Pantalla

En iPhone hay 15 cosas tocables a la vez (avatar, monedas, menú, minimapa, "Hoy", 6 materiales, 4 botones abajo) más la pista "Toca un edificio…", que no se quita sola. Además se abren solas: título → Gaceta (todos los días) → plan (domingo y lunes) → ofertas ("Novedades", "Partir desde cero") → mascota. Compiten por ser "lo siguiente": globo amarillo, puntos rojos en 3 botones, cofre, misiones listas y la Gaceta. No hay una sola acción siguiente clara.
