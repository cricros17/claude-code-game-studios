# Villa Hábitos — bitácora de iteraciones

Artefacto: slug 01cfeb1d-dc5f-4c12-820b-0493f75a28fb — https://claude.ai/artifact/1DynMqDB8JdpXxcP7sq1op
Archivos publicados: index.html + catalog.json (publish_files, mode patch). db declarado: rules [{path:"save",read:"owner",write:"owner"}] — al republicar NO hace falta redeclarar.
Fuente local: /home/claude/villa/index.html, /home/claude/villa/catalog.json
Pruebas: /home/claude/tools/test.py, shots.py, t2.py (servir con `python3 -m http.server 8765` desde /home/claude/villa).
Investigación: /home/claude/research_notes/Hábitos con evidencia científica/*.md (principios de diseño en productividad_formacion_habitos.md, sección "Design principles for the game").
Estado guardado: localStorage 'villa-habitos-v1' + db doc 'save/city' {savedAt,state}. Mantener compatibilidad con migrate() siempre (nunca romper partidas).

## Objetivos de cada iteración
1. Más adictivo (bucles de recompensa sanos, sin culpa ni castigos)
2. Más entretenido
3. Más práctico
4. (opcional) Más bonito
5. (opcional) Mejor jugabilidad

## Reglas
- No cambiar el juego por completo: sumar sobre lo que hay.
- Probar en Chrome headless (390x780) antes de publicar; revisar capturas.
- Publicar con publish_files (slug + base_version del último resultado), label "vN".
- Al final: anotar aquí qué se hizo y agendar la siguiente con send_later (60 min).
- Nada de dosis de suplementos. Nada de patrones oscuros (rachas que castigan, culpa).


## ⚠️ NUEVA DIRECCIÓN (pedida por Cris, 2026-12-02 14:59 hora Chile) — manda sobre el backlog anterior
Cris quiere que las iteraciones se enfoquen en un MUNDO MÁS RICO Y DENSO: pasar de pueblo tipo Stardew a una CIUDAD con estilo Stardew (pixel/cozy, contornos), pero jugable. Además seguir investigando y usar "guiones" (historia, personajes, diálogos) para el juego.
Fuentes nuevas (las escriben agentes de investigación en background):
- /home/claude/research_notes/Ciudad cozy y guiones/inspiraciones_ciudad.md  (mecánicas de city-builders y juegos cozy, densidad visual, cómo mantenerlo jugable)
- /home/claude/research_notes/Ciudad cozy y guiones/biblia_narrativa.md       (personajes, diálogos, capítulos de historia, festividades chilenas, misiones con guion)
Léelos al empezar cada iteración si existen.
(inspiraciones_ciudad.md ya está listo: usar su sección C (mapa 96x72, distritos, 26 edificios de relleno) y D (6 iteraciones) junto con la hoja de ruta de abajo; sección B tiene reglas de rendimiento: suelo en bloques 16x16 a 1x, máx ~40 peatones y 16 autos.)

## 🗓️ ENTREVISTA 2 (3 dic 00:15) — sobre la v2 que hizo Cris (villa-habitos-revisado.html = nueva base)
- Base: la v2 de Cris (paleta cálida, economía moderada, misiones que escalan). Su lista de pendientes está en /home/claude/upload_v2/REVISION-VILLA-HABITOS-V2.txt.
- Progresión: TODAS (capítulos por etapa, contratos semanales, misiones de barrio, eventos del pueblo).
- Estilo: PULIR el actual (redondeado), no pasar a pixel art.
- Vecinos: personalidad MEDIA (nombre, frases propias, que reaccionen a cómo va el pueblo).
- Ritmo real de Cris: 7 a 10 hábitos al día → calibrar economía con eso.
- CLAVE: planificación SEMANAL ("no puedo ir todos los días al gimnasio, ni estudiar 5 h diarias, ni ir al psicólogo diario"): hábitos por CANTIDAD semanal (ej. 10 h de estudio), plan el DOMINGO, premios MITAD diarios / MITAD semanal.
- Cris pidió QUITAR las tareas programadas (borradas el 3 dic 00:22). Ya no hay iteraciones automáticas: solo se trabaja cuando él lo pide.

## 🤝 ACUERDO CON CRIS (entrevista 2 dic 22:00 + mensaje largo 22:20) — MANDA SOBRE TODO
- Corazón del juego: LAS TRES COSAS POR IGUAL: (1) pueblo que crece desde una choza, (2) mundo vivo que florece/se seca con los hábitos, (3) aventuras/minijuegos CONDICIONADOS por los hábitos (ej. dragón ↔ fuerza).
- Partir ABSOLUTAMENTE de nada: una choza, sin gente. El objetivo/corazón: "yo, con mis hábitos, hice que esto sucediera".
- Desarrollo LARGO pero CONSEGUIBLE: pueblo muy desarrollado en ~4-6 meses jugando constante (no 3 años). MUCHO contenido.
- Tiempo: mínimo ~5 min al día (marcar, construir, recolectar); a veces hasta ~30 min explorando/jugando (aventuras).
- Mantener: mascota y pesca, misiones y logros, gaceta y revisión semanal. Autos/tráfico: apagados por defecto (Ajustes). Vecinos SÍ, pero llegan con el desarrollo y deben sentirse VIVOS.
- Lo que más le molesta: desorden, lentitud, bugs ("caleta de bugs"), espacio imperfecto, "no está hecho con cariño", superficial; caminar lento; NPCs con poca vida. => Cada iteración debe dejar algo PULIDO y con cariño, no solo agregar.

### Hoja de ruta del ACUERDO (cada 2 h; una pieza grande y pulida por vez)
- [HECHO v18] Partir de nada: solo Tu Casa (choza); cada lugar se FUNDA al cumplir el primer hábito de su área (llega su encargado con banner y noticia); terrenos libres con letrero; vecinos llegan según lugares fundados + edificios (popTarget); vecinos conversan entre ellos (CHAT); caminar más rápido (200); autos opcionales y apagados; oferta única "Partir desde cero" (conserva hábitos/historial/ajustes; S.epoch evita que una unión de equipos deshaga el reinicio); arreglado choque de nombres dust() que rompía el polvo al subir de nivel.
- [HECHO v19] PUEBLO PERDIDO (Cris 22:57: "literalmente en ruinas y súper chico; el espacio crece después; nada de micro; la gente llega cuando mejora"): monte espeso (niebla de bosque) cubre todo lo no descubierto; al inicio solo un claro con tu choza; cada lugar fundado abre un claro + camino desde tu casa; plaza/lago/muelle se abren en la era pueblo; calles en la era villa; todo en la era ciudad. Ruinas en lotes y lugares sin fundar. Sin paraderos/bancas/kioscos en el caserío. Arreglado: encargados sin fundar se podían tocar y mostraban globos ("Tomás"); lago con cuadrados de agua y la tablita roja; río sin orillas (ahora orillas de arena, espuma y corriente animada).
- [HECHO v19.1] Auditoría como jugador (Cris 23:22: "menú poco intuitivo, qué es el dinero, para qué sirve, cómo se desbloquea, que todo esté uniformado"): menú en 3 secciones (Tu progreso / Tu pueblo / Tú) + tarjeta "Cómo funciona tu pueblo"; sin duplicados (Misiones y Logros viven en Objetivos); "Tu ciudad" muestra solo lugares fundados y ruinas descubiertas, "Ir" nunca manda al monte; textos de desbloqueo explícitos; controles de salud solo con Hospital fundado; ayuda "En 30 segundos".
- [HECHO v20] CINCO PILARES (pedido de Cris: "divide los hábitos en 5 cosas"): agrupar las 10 áreas en 5 pilares con UN material cada uno — 💪 Cuerpo (Ejercicio+Salud) → 🪨 Piedra · 🍎 Alimento (Alimentación, agua) → 🥕 Comida · 🌙 Descanso (Sueño+Bienestar) → 🪵 Leña · 📚 Mente (Educación+Proyectos+Metas) → 📜 Planos · 💗 Vida (Social+Finanzas) → 🤝 Lazos. Monedas = única moneda general. Migrar S.res de 10 a 5 (sumar), barrios por pilar, catálogo de edificios por pilar, HUD con los 5 materiales a la vista (barra compacta), textos uniformes en todo el juego.
- [HECHO v21] SUPERVIVENCIA + HERRAMIENTA INICIAL: tu choza tiene 3 necesidades visibles (🥕 comida, 🪵 calor/leña, 💧 agua) que se llenan con hábitos y bajan suave con los días (sin castigo, solo se ve triste); partes con un HACHA VIEJA: despejas el monte casilla a casilla gastando energía de Cuerpo; mejoras de herramientas (pico, linterna, bote) abren zonas → base de las aventuras.
- [HECHO v22] VIAJAR A OTRAS ZONAS (estilo Pokémon): mapas aparte por sendero/portal o "volando" desde la fogata. Primera: Cerro del Dragón.
- [HECHO v23] AVENTURA 1: EL DRAGÓN (fuerza = sesiones de Cuerpo de la semana).
- [HECHO v24-27] Barra inferior (✅ Hoy · 🎯 Objetivos · 🏗️ Construir · 🔥 Viajar) con contadores; HUD izquierdo solo avatar, Hoy y materiales; auras de hábitos (cada lugar fundado con vitalidad alta suelta su símbolo: 💪 ❤️ 🍎 ✨ 🌸 📖 ⚙️ 🎶 🪙 ⭐); luciérnagas de noche según Descanso; vecinos saludan 👋 al pasar; etapa del pueblo con barra de progreso (eraScore = nivel + 0.25×edificios + 1.5×dragones + despejes) en Objetivos › Hoy; QA completo de menús sin errores (qa.py), fps 59.
- v28 ZONA BOSQUE ANTIGUO (linterna): exploración con hallazgos ligados a hábitos de Mente.
- v29 ZONA PLAYA ESCONDIDA (bote): peces raros y descanso.
- v30 HUERTO JUGABLE (agua + alimento): plantar, regar con el hábito del agua, cosechar comida.
- v31 PULIDO + balance de 4-6 meses (revisar costos con datos de uso).

## 🌱 VISIÓN 2 (Cris, 2 dic 18:16) — MANDA SOBRE LA VISIÓN DEFINITIVA
- Iteraciones CADA 2 HORAS.
- El mundo parte "latero": casi nada desarrollado, CHOZAS, tierra seca. Termina hermoso. A Cris le encantó partir desde abajo con chozas.
- Cada hábito se conecta con su ENTORNO: si no tomo agua, el sector del Mercado se ve seco; al cumplirlo florece; si lo dejo, se vuelve a secar, CON ANIMACIONES del secado y la floración. Todos los hábitos investigados deben conectarse de alguna forma con algo visible del mundo.
- Inventar mecánicas/minijuegos ligados a hábitos (ej.: Gimnasio → fuerza → pelear contra un dragón, ir a buscarlo). El juego tiene que ser MUY grande.
- No tiene que ser necesariamente una ciudad: es "nuestro pueblo" que desarrollamos desde cero.
- Sigue valiendo: sin castigo duro (lo seco se recupera), city-builder infinito, sin historia larga.

### Ideas de conexiones hábito → entorno (ir implementando)
agua → fuentes, pozo, canales y plantas del Mercado · sueño → estrellas, luciérnagas y luces cálidas de noche en las casas · caminar/pasos → senderos que se marcan y flores a los lados · fuerza/gimnasio → cancha, estatuas de héroes, el dragón · estudio/lectura → faroles y libros flotando en la Biblioteca, el campus crece · meditación → estanque con lotos, jardín zen con arena rastrillada · verduras/fruta → huertos con frutos, árboles frutales · cocinar → humo de chimeneas, olor (vapor) en el mercado · social → vecinos en las calles, música y guirnaldas · finanzas → banco con luces, monedas en la fuente · protector solar → toldos y sombrillas en la playa · dientes → sonrisas/brillos en los vecinos · pantallas apagadas → cielo con más estrellas · proyectos → grúas y obras en movimiento.

### Mecánicas grandes por inventar (backlog)
- DRAGÓN DEL CERRO (Gimnasio): el dragón aparece en el cerro; tu fuerza = racha y sesiones de fuerza de la semana; pelea por turnos/ritmo una vez por semana; si pierdes, vuelves a entrenar. Premios: escamas para construir.
- EXPEDICIONES (Caminar): mapa de rutas fuera del pueblo que se desbloquean con pasos/caminatas.
- HUERTO (Alimentación): plantar, regar con el hábito del agua, cosechar.
- BIBLIOTECA ENCANTADA (Estudio): puzles cortos que se abren con sesiones de estudio.
- MERCADO/TRUEQUE (Finanzas): precios que suben/bajan; ahorrar da interés.
- FESTIVAL DEL PUEBLO (Social): evento semanal si el barrio social está vivo.

### Hoja de ruta VISIÓN 2 (cada 2 h, una pieza grande por vez)
- [HECHO v17] Zonas que florecen/se secan según hábitos de los últimos 7 días (pasto seco con grietas y plantas rodadoras / flores; árboles verdes→amarillos→pelados; hojas y pétalos animados), agua → fuente/pozo y Mercado, ERAS del pueblo (caserío: tierra, chozas, antorchas, pozo, sin autos · pueblo: adoquines, bicis · villa: asfalto y autos · ciudad: micros), estaciones nivel 1 y edificios de barrios nivel 1 = chozas, pantalla de título, controles periódicos de salud en el Hospital.
- v18 CONEXIONES 1: sueño (estrellas/luciérnagas/luces), caminar (senderos marcados), meditación (lotos), estudio (faroles/libros), social (vecinos y guirnaldas) — cada una visible y animada al cumplir/abandonar.
- v19 DRAGÓN DEL CERRO (minijuego de fuerza).
- v20 CONEXIONES 2 (huerto con agua y frutas, chimeneas por cocinar, banco, playa con toldos) + fachadas más bonitas por era.
- v21 PULIDO (bugs, rendimiento, sonidos).
- v22 EXPEDICIONES (caminar) / HUERTO jugable.

## ⭐ VISIÓN DEFINITIVA (Cris, 2 dic 17:00) — MANDA SOBRE TODO LO DEMÁS
NO es un juego de historia. Es un city-builder de celular INFINITO y adictivo (tipo SimCity BuildIt / Township / Pocket City), donde la ciudad crece SOLO en función de los hábitos.
- Cada tipo de hábito desarrolla su propio tipo de lugar: si quiero crecer el barrio universitario, necesito hábitos de estudio; deporte → barrio deportivo, etc.
- Los lugares mejoran con las RACHAS del área (más racha = más nivel / más producción). Mantener la ciudad = mantener los hábitos. Sin castigo duro: un lugar sin hábitos "se duerme" (para de producir, se ve apagado), nunca se destruye; despierta con un hábito.
- Hay dinero y cosas que comprar/construir: lotes, edificios, mejoras, terrenos nuevos, decoración.
- Nunca se acaba: siempre hay un siguiente edificio, nivel, terreno o colección.
- Hábitos nuevos → lugares nuevos (cada hábito del catálogo puede desbloquear un "plano" de edificio).
- Debe servir de central de organización (ver el día, las rachas, el plan).
- Historia/capítulos/eventos de corazón: DESCARTADOS. Vecinos y frases quedan solo como ambiente. Pesca, mascota, logros, misiones: secundarios (no borrar, no priorizar).
- Equipos de Cris: iPhone 13 Pro (390x844 @3x, 120 Hz) y iPad 11ª gen (820x1180 @2x, también horizontal). Probar en ambos.
- Pidió también: intro (pantalla de título + tutorial corto), progreso sincronizado iPad↔iPhone, música de fondo.

## MÉTODO DE ITERACIÓN (acordado)
0. OBLIGATORIO antes de publicar: correr /home/claude/tools/repro/t.py (equipo NUEVO sin localStorage + db simulado con la partida real de la nube, y equipo con partida local). v15 salió con pantalla verde en equipo nuevo (S.lots undefined porque load() devolvía defaultState() sin migrate). Toda propiedad nueva de S debe existir también en defaultState o pasar por migrate.
1. Una iteración = UN sistema grande, terminado y pulido. Nada de 6 detalles sueltos.
2. Cada 4ª iteración = solo pulido (bugs, rendimiento, textos, sensación/"juice").
3. Tomar SIEMPRE el primer pendiente de la hoja de ruta de abajo; Cris puede reordenarla.
4. Probar con capturas en iPhone 13 Pro y iPad (vertical y horizontal) + partidas guardadas viejas (migrate) antes de publicar.
5. Resumen a Cris: qué cambió, qué probar, y 1 pregunta concreta si hace falta.
6. No agrandar el mapa por agrandarlo; el crecimiento debe venir de construir.

## HOJA DE RUTA NUEVA (city-builder de hábitos) — actualizada 2 dic 18:10 con el pedido de Cris
Pedido de Cris (17:59): hábitos semanales con investigación, Hospital/Salud, mejores fachadas, movilidad, ciudad más llena y mejor distribuida, música, todo más ordenado y conciso (muchos objetivos confusos), bug al revisar objetivos cumplidos, sonidos de clic.
- [HECHO v15] ECONOMÍA Y CONSTRUCCIÓN + sync en vivo + revisión iPad.
- [HECHO v16] Hábitos semanales (fq), Hospital/Salud, panel Objetivos (Hoy/Logros/Cumplidos + Siguiente paso), avisos en cola, sonidos de clic, música v2, fachadas nivel 1, micro/viaje rápido, más decoración, caminar más rápido.
- v17 INTRO + CONTROLES PERIÓDICOS: (los 12 hábitos de salud diarios/semanales YA están en catalog.json, total 169). Agregar 'controles periódicos' (mensual/semestral/anual tipo misión jefe: EMP, dentista, vacunas, audición) desde villa/periodicos_salud.json; pantalla de título/intro y tutorial nuevo centrado en construir (hábito → recurso → construir → recolectar).
- v18 RACHAS QUE MEJORAN LUGARES: producción del barrio × racha, niveles 4-5 de edificios con racha, objetivos de ciudad.
- v19 FACHADAS Y DISTRIBUCIÓN: rediseño de fachadas de estaciones niveles 2-5 y de edificios construidos (más detalle, toldos, letreros, jardineras), plazas de bolsillo y menos pasto vacío entre lotes.
- v20 HÁBITOS NUEVOS → LUGARES NUEVOS + MUNICIPALIDAD (central de organización).
- v21 PULIDO (frases de vecinos de la biblia como ambiente, botón de comentarios, registro de uso).
- v22 EXPANSIÓN INFINITA.
(La hoja de ruta de ciudad de abajo queda como historial; sus fases 4-6 de historia están descartadas.)

### Hoja de ruta de la ciudad (una fase por iteración, ajustar según los documentos)
1. [HECHO v13] CIUDAD BASE: mapa más grande organizado en cuadras y avenidas (calles con veredas, pasos de cebra, semáforos), barrios temáticos alrededor de cada estación (Centro con plaza, Barrio Universitario, Deportivo con cancha y parque, Comercio/Mercado, Residencial, Financiero, Parque/Zen con estanque, Este con Observatorio). Edificios de relleno variados (casas, edificios de departamentos, almacén, panadería, farmacia, kiosco, café, paradero, metro). Mantener las 9 estaciones como edificios emblema.
   OJO técnico: un mapa grande no cabe en un solo canvas prerender en iOS (límite ~16.7 M px): pasar el suelo a CHUNKS (ej. 16x16 tiles) prerenderizados bajo demanda. Mantener índices de SLOTS de decoración (remapear coordenadas, no índices). Mantener migrate().
2. [HECHO v14] VIDA URBANA: tráfico (autos, buses, bicis) por las avenidas, peatones con rutinas por hora (casa → trabajo/estudio → plaza → casa), luces de ventanas que se encienden de noche, más ambiente.
3. TRANSPORTE JUGABLE: paraderos/metro como viaje rápido entre barrios (práctico con mapa grande).
4. VECINOS CON HISTORIA: residentes con nombre, personalidad, barrio, horario y corazones de amistad (estilo Stardew), diálogos y eventos de corazón tomados de la biblia narrativa; pedidos de vecinos ligados a hábitos.
5. CONSTRUIR LA CIUDAD: proyectos tipo "Centro Comunitario"/obras públicas (estilo Stardew bundles / Animal Crossing) que se financian con constancia de hábitos y abren barrios, lotes o servicios; ranking/evaluación de la ciudad.
6. HISTORIA PRINCIPAL: capítulos ligados a hitos de hábitos, alcalde/a, eventos de calendario chileno (Fiestas Patrias en septiembre, Navidad, Año Nuevo, inicio de semestre).
Mantener siempre: los hábitos y su lógica sana (sin culpa), rendimiento fluido en celular, compatibilidad de partidas.

## v1 (2026-12-02 02:25)
Pueblo 50x42, avatar personalizable, 8 estaciones (Gimnasio, Jardín Zen, Biblioteca, Taller, Mercado, Café, Tu Casa, Banco) con 5 niveles visuales, hábitos editables con días y dificultad, XP y monedas, bonos por estación completa y día perfecto, estado floreciente/estable/descuidada, vecinos que crecen con la ciudad, encargados con consejos, gato Michi, ciclo día/noche real, faroles, luciérnagas, patos, mariposas, fuente, portal con "PRONTO", tienda (8 sombreros, 8 decoraciones en 14 espacios), resumen semanal, minimapa ampliable, tap-to-walk con A*, joystick, pinch-zoom, sonido, respaldo, día que termina a las 4:00. Biblioteca con 157 hábitos de la investigación (filtros por área, evidencia y búsqueda; agregar con un toque).

## v2 (2026-12-02 03:29) — versión publicada 1796192961-78a5
Rachas con 2 comodines por semana por hábito ("nunca falles dos veces"), streakInfo() devuelve {n,used,left}. Versión mínima por hábito (campo h.mini, defaults en DEF_MINI, botón punteado bajo cada hábito, cuenta para racha y da 50% XP; S.mini[k]). Contador "Total N" por hábito y "días activos (nunca baja)" en el resumen. Bono de regreso +20 si ayer no hiciste nada y antes sí (B.back). Cofre diario junto a la fuente al completar el primer hábito del día (S.chest {k,open}): monedas, sombrero o decoración gratis. Letra de evidencia (h.ev) en hábitos agregados desde la biblioteca. Ayuda actualizada.

## v3 (2026-12-02 04:34) — versión 1796196854-2510
Misiones diarias (S.q {k,list,flags}; ensureQuests() genera 3 por día con semilla de fecha: hábitos de una estación, la estación más descuidada, un hábito difícil, total del día, conversar con un encargado, visitar un lugar (PLACES: estanque/huerto/portal/plaza), acariciar mascota). Reclamar da monedas + 1 galleta; las 3 dan +30 y galleta extra. Chip "Misiones x/3" con punto rojo si hay algo para reclamar. Mascota (S.pet {k:perro|zorro|pollito,name,xp,treats,asked}): sigue al jugador por su rastro, salta, corazón al cumplir hábitos o al tocarla, 5 niveles (pañuelo, cascabel, capa, corona), +1 xp por hábito y +10 por galleta. Se ofrece adoptar a quienes no tienen mascota. Nunca se pone triste.

## v4 (2026-12-02 05:39) — versión 1796200748-682e
Pesca en el estanque (S.fish {bait,caught:{id:{n,best}},total}): +1 carnada por hábito (máx 20, se descuenta al deshacer), 3 de regalo. Acercarse o tocar el agua → hoja "Estanque" → lanzar → espera → minijuego de mantener presionado (zona verde sigue al pez, barra de progreso), 12 especies en 4 rarezas (2 solo de noche), rarezas suben con el nivel de ciudad. Álbum de peces con siluetas, récord de tamaño, premio +200 al completarlo. Misión nueva "Pesca un pez". Entrada en menú.

## v5 (2026-12-02 06:42) — versión 1796204559-54fb
Diario (S.journal[k]={m:1-5,t}): carita + una línea, +5 la primera vez del día, historial 14 días; desde Tu Casa y el menú; caritas en el gráfico semanal del resumen. Revisión semanal (S.reviews[weekKey]={ok,adj,ts}): % de lo planeado, días activos, barras por estación, hábito estrella, "el que más costó" con botones para hacerlo más fácil, quitar el día que más falla o darle versión mínima; dos preguntas; +40 una vez por semana; aviso en fin de semana. Graduación: al llegar a 66 veces un hábito se gradúa (+66 monedas, fuegos artificiales, chip "Graduado").

## v6 (2026-12-02 07:46) — versión 1796208367-5819
Estaciones del año según calendario de Chile (season(): verano dic-feb, otoño mar-may, invierno jun-ago, primavera sep-nov): tinte del suelo, árboles naranjos en otoño, cerezos rosados en primavera, hojas/pétalos cayendo. Lluvia determinista por bloques de 3 h (probabilidad según estación; S.set.weather 'auto'|'despejado'), gotas en pantalla, ondas en el suelo, sin mariposas; con lluvia suben los peces raros. Modo descanso (S.paused[k]=1; 1/3/7/14 días desde Ajustes): esos días no cuentan como fallas en rachas, racha global ni salud de estaciones; HUD muestra "Modo descanso". Arreglado: botón de sonido no se marcaba (snd ahora 1/0). Vecinos comentan la estación/lluvia/descanso.

## v7 (2026-12-02 08:50) — versión 1796212235-739a
La Gaceta (S.gz = día leído; se abre sola la primera vez del día si hay historial): titular según el % de ayer, estación más activa, frase del diario, noticias (S.news: subidas de nivel, vecinos nuevos, graduaciones, día perfecto, peces raros/nuevos, nivel de mascota, revisión). Nuevo comienzo (lunes, día 1 del mes, primera semana de marzo/agosto, año nuevo): misiones x2 monedas, aviso en Gaceta y en Misiones. Lista rápida de hoy (desde Resumen): marcar todos los hábitos agrupados por estación sin caminar, con versión mínima y toasts de XP.

## v8 (2026-12-02 09:53) — versión 1796216028-9b1a
Logros (ACHS, 29; S.ach[id]=ts reclamado, S.achSeen avisados, S.qdone misiones reclamadas, S.hr[k][hid]=hora de marcado para "Madrugador"): medallas con barra de progreso y botón Reclamar (monedas), aviso toast + punto rojo en el botón de menú. Personalizar estación (S.stc[sid]={name,col}): nombre y color en Editar hábitos; applyStc() deriva techo y muro del color; minimapa se actualiza.

## v9 (2026-12-02 10:58) — versión 1796219925-9996
Feria de fin de semana (isWeekend: sáb/dom según now0): banderines alrededor de la plaza, 2 puestos (STALLS), vecinos se reúnen en la plaza, pestaña "Feria" en la tienda con 2 sombreros (fiesta, vincha) y 1 decoración (linternas de papel que brillan de noche) marcados feria:1 (excluidos del cofre), +50% monedas al pescar, aviso en La Gaceta. Música suave procedural (WebAudio: acordes + melodía pentatónica, versión de noche más lenta), pájaros de día, grillos de noche, sonido de lluvia; ajustes music/amb; se suspende al ocultar la página. unlockAudio ahora reanuda el AudioContext.

## v10 (2026-12-02 12:04) — versión 1796223855-5500
Mapa ampliado al Este (MW 50→64; franja de bosque x47–49 con barrera en (48,27-28) hasta ciudad nv. EAST_LV=8; S.east se activa solo en checkEast() con banner y noticia). Zona Este: calle y=27 hasta x58, camino x58-59 al Mirador (MIR 58.5,7.5, telescopio, estrellas de noche), faroles. Nueva estación 9 'metas' = Observatorio (style 'observatory' con cúpula, telescopio, cúpula dorada en nv5; keeper Astra; sin hábitos por defecto; oculta y con andamios "PRÓXIMAMENTE" mientras está bloqueada). Metas grandes (S.goals [{id,n,t,c,u,done}], máx 6 activas): avance +/−, cumplir da +100, noticia y logro. Logros nuevos Explorador y Meta cumplida. Suelo prerender con gs máx 1.75 por tamaño. Zoom de escritorio máx 1.8.

## v11 (2026-12-02 13:09) — versión 1796227742-9170
Primeros pasos para jugadores nuevos (S.onb): tras crear el avatar, hoja "Empieza con pocos" con todos los hábitos por defecto, 3 preseleccionados, recomienda 3–5 (aviso si >6); se borran los no elegidos. Partidas existentes quedan con onb=1. Tutorial de 5 pasos (S.tut, 99 = listo): entrar a una estación, marcar un hábito, abrir el cofre, ver misiones, conversar; tarjeta abajo a la izquierda con "Saltar", flecha amarilla en el mundo (y flecha en el borde si el objetivo está fuera de pantalla); +50 al terminar. Partidas con historial saltan el tutorial. Revisión semanal: botón "Copiar resumen para compartir".

## v12 (2026-12-02 14:12) — versión 1796231562-3982
Corregir días anteriores: selector Hoy/Ayer/Anteayer en cada estación (viewDay), togglePast(sid,hid,k) solo para 1–2 días atrás, da XP y monedas (sin bonos, cofre ni misiones), cuenta para rachas. Mapa de calor de 12 semanas (heatHTML) por estación y general en el Resumen. Toasts limitados a 3 visibles; varios logros nuevos a la vez se agrupan en un solo aviso.

## v13 CIUDAD FASE 1 (2026-12-02 15:21) — versión 1796235698-adbc
Mapa 96x72. Tiles: 0 pasto 1 vereda/pasaje 2 agua 3 plaza 4 bosque 5 asfalto 6 arena 7 bandejón 8 cerro 9 madera. Calles: HST (y14 2 carriles, Alameda y34 5 con bandejón y36, y50 hasta x80, costanera y59) y VST (x16, x30, Av. Central x46 con bandejón x48, x64, x78). Bloques COLS×ROWS con distritos DIST; relleno procedural `fillers` (casa, pareada, depto, calamina, ladrillo, tienda con letrero SHOPS, galpón, torre del campus) por filas con pasajes, sprites cacheados por escala/noche (fillerSprite). Suelo por bloques de 16x16 (getChunk/paintGround, LRU 14, gs≤1.5), con veredas con solera, líneas viales, pasos de cebra, plaza, lago con puente rojo, cancha, playa y muelle (PIER; también se pesca ahí). Estaciones movidas a sus barrios (plots nuevos), Plaza de Armas en C3R1 (PC 57.5,24.5), lago en el parque (POND 87,48.5), cerro NE con Observatorio y barrera BAR (89,12), mirador MIR (84,9.6), arco de la Av. Central GATE. SLOTS de decoración remapeados a la plaza (mismos índices). PLACES nuevos (+muelle). ~44 fps en Chrome headless con DPR 3 de noche (software).
ÚLTIMA base_version: 1796268368-4451

## Backlog (prioridad aproximada)
- [x] v2 PRÁCTICO+ADICTIVO: "días libres" semanales por hábito/racha (Sharif & Shu: 2 skip days +40%), racha que no se rompe con 1 falla ("nunca falles dos veces"), bono de regreso tras faltar, contador total de días que nunca baja, versión mínima del hábito que cuenta.
- [x] Cofre diario sorpresa. - [x] Álbum de coleccionables (peces).
- [x] Misiones diarias de vecinos.
- [x] Mascota que te sigue y crece.
- [x] Pesca en el estanque.
- [x] Estaciones del año y lluvia. - [x] Feria de fin de semana.
- [x] Zona nueva (Este) desbloqueable por nivel de ciudad.
- [x] Revisión semanal y diario. - [x] Modo descanso.
- [ ] Interiores de edificios, texturas, mejor arte nivel 5 por estilo.
- [x] Planilla Sheets: slug f2cca7d4-9c26-484d-8da7-dcf98d58cbd0 (https://claude.ai/artifact/Wyx9KQEWQATAvbsTGzbBp3), hoja 'Hábitos' A1:J158, node 63452057-b99c, revisión 3. CSV fuente: /home/claude/tools/habitos_evidencia.csv
- Informe narrativo: /home/claude/reports/Hábitos con evidencia científica.md (cuando termine el redactor).

- [x] Logros/insignias (ej. 'Madrugador', 'Lector', 30 días de agua).
- [x] Observatorio/Metas. - [ ] Norte del portal (otra zona futura).
- [x] Personalizar estaciones (nombre, color). - [ ] Crear una 9ª estación propia.
- [x] Sonido ambiente y música suave.

- [x] Tutorial interactivo. - [ ] Rendimiento/pulido: teléfono real, accesibilidad.
- [x] Copiar resumen semanal.

- [ ] Recordatorio visual de hora: hábitos con hora sugerida (mañana/tarde/noche) y orden del día.
- [ ] Interior de Tu Casa decorable.
- [ ] Modo alto contraste / texto grande.

## Ideas extra del informe (reports/Hábitos con evidencia científica.md, sección 6)
- [x] Mostrar la letra de evidencia (A–D) también en cada hábito de la estación, no solo en la biblioteca.
- [x] "Graduar" un hábito cerca del día 66 (se vuelve automático: insignia + menos peso en la lista).
- [x] Eventos de "nuevo comienzo" (inicio de semestre en marzo y agosto, lunes, cumpleaños).
- [x] Recompensas informativas + narrativa (La Gaceta).

## v14 — Vida urbana (fase 2)
- Tráfico: carriles por calle (mano derecha), autos/taxis/bicis, 2 micros en la Alameda que paran 2.5 s en paraderos; frenan por distancia, ceden en cruces (XBOX) y paran ante Cris.
- "Ánimo urbano": nº de autos = 13 + 13×(avance del día) (+3 fin de semana). syncTraffic cada 5 s.
- Vecinos con horario (casa/trabajo/paseo/feria según hora); de noche se meten a su casa (n.hidden). Población hasta 28. Frases según lo que hacen.
- Mobiliario: paraderos (12), bancas plaza/costanera/laguna, basureros y grifos en esquinas, kiosko, carro de completos, faro.
- Palomas en la plaza que vuelan al acercarse.
- Luces de autos de noche (máx 10). FPS headless noche DPR3 ≈36 (antes 44).
- Próximo: fase 3 transporte/viaje rápido (subirse a la micro, paraderos como teletransporte, funicular al cerro).

## v15 — Economía y construcción (2 dic 17:45)
- Recursos por área (RES): cada hábito da ceil(xp/2) del recurso de su área (⚡ Energía, 🍃 Calma, 📘 Saber, ⚙️ Ingenio, 🍎 Nutrición, 💗 Vínculos, 🌙 Descanso, 🐷 Ahorro, ⭐ Visión). Se resta al desmarcar.
- Lotes: los 74 fillers (menos la torre del campus) son lotes con key "x_y", repartidos balanceados entre las 9 áreas (cap = ceil(74/9)). S.lots[key]={b:'area:tier',lv,acc,t}. Lote vacío = sitio con reja y cartel "+recurso" (verde si alcanza para construir).
- BCAT: 6 edificios por área (tiers BT: costo monedas+recurso, producción/h, nivel de estación requerido). Costo sube 12% por edificio ya construido en el barrio. Mejoras a nivel 2-3 (+60% c/u).
- Producción: barrio despierto si cumpliste un hábito del área hoy o ayer (o modo descanso). Acumula hasta 8 h. Burbuja $ para recolectar (en cadena con los cercanos). Dormido: oscuro con "z", no se destruye.
- UI: botón 🏗️ Construir/“N listos” bajo Misiones; hoja "Tu ciudad" (barrios, recolectar todo, Ir = teletransporte al barrio); hoja de lote; línea de barrio en cada estación; ayuda actualizada.
- Migración: S.res inicial = xp/3 por área; grantLots regala 2 edificios básicos por barrio + extra según nivel de estación (S.bgrant=2).
- Sync v2: doc {savedAt, dev, state}; onSnapshot para cambios en vivo; traer al volver a la app y cada 60 s; antes de subir revisa si otro equipo escribió y une (mergeStates: unión de registros, máximos de xp/monedas/recursos, unión de lotes). Punto de estado en el chip del avatar; "Tus dispositivos" + "Sincronizar ahora" en Ajustes.
- Probado: iPhone 13 Pro (390x844@3), iPad vertical y horizontal; partida vieja migrada sin errores; fps headless noche ≈48.

## v15.1 — Arreglo pantalla verde (2 dic 17:53)
- Causa: en un equipo sin partida local, load() devolvía defaultState() sin pasar por migrate → S.lots undefined → initLots se caía al iniciar → solo fondo verde.
- Arreglo: load() pasa defaultState por migrate; initLots/grantLots crean S.lots/S.res si faltan.
- Nuevo: aviso visible "Ups, algo falló al cargar" con el detalle del error y botón Recargar si algo revienta antes de arrancar (window.__villaReady).
- Nueva prueba fija: tools/repro/t.py (db simulado con la partida real de la nube).

## v16 — Semanales, Hospital, Objetivos, música (2 dic 18:10)
- Frecuencia por hábito: h.fq = 1..6 veces por semana (0/ausente = días fijos con h.days). wdone(h) cuenta la semana (lunes a domingo). sched(): un semanal solo cuenta en el día si se hizo ese día, o hoy si es "urgente" (cuota restante >= días que quedan). todayList incluye semanales pendientes; todayCount usa sched estricto. Racha semanal = semanas seguidas cumpliendo (wkStreak). Editor: selector Días fijos / 1×..5×. Catálogo: fqFromFreq(f).
- Defaults nuevos: Entrenar 4×, Estirar 3×, Hobby 2×, Cocinar 3×, Llamar a la familia 1×, Revisar presupuesto 1×. Hoja "Novedades" (S.fqOffer) propone convertir esos hábitos en partidas viejas (FQ_SUG con evidencia) y anuncia el Hospital; espera a que no haya otra hoja abierta.
- Estación nueva salud: Hospital (plot [37,23], cuadra C2R1), Dra. Paz, recurso 🩺 Vitalidad, Barrio de la Salud, 6 edificios (Farmacia… Hospital regional), hábitos por defecto: protector solar, dientes, chequeo semanal (1×). Partidas viejas lo reciben por migrate.
- Lotes: un lote construido usa el área de su edificio (f.area0 guarda la asignación original).
- Objetivos: chip "Objetivos" abre panel con pestañas Hoy (Siguiente paso + misiones + Esta semana), Logros (para reclamar / en camino) y Cumplidos (totales, hechos hoy, medallas, metas). Menú → Logros abre la pestaña.
- Avisos: toasts en cola (máx 2, sin repetidos; arriba del todo si hay hoja abierta); banners en cola y, con hoja abierta, se vuelven toast.
- Sonido: clic suave en todo botón (pointerdown), sonido al abrir/cerrar hojas. Música v2: 5 temas (Plaza al sol, Atardecer en la costanera, Luces del cerro, Té y lluvia, Feria en la plaza) con acordes, bajo, batería sintetizada, melodía por motivos; volumen en Ajustes (S.set.vol).
- Fachadas: las estaciones nivel 1 ya no son chozas, usan su estilo propio (FOOT[1]=[4,3]).
- Movilidad: P.speed 150; paraderos = viaje rápido gratis (hoja "Paradero", fundido #fade).
- Decoración: flores, arbustos y maceteros en pasto libre (tileHash).
- Pruebas: repro t.py (equipo nuevo + local), t3 (novedades, objetivos, estación con semanal), t4 (hospital, micro, fps 60 iPhone@3).

- v16b: catalog.json +12 hábitos de salud (diarios y semanales con evidencia A/B). Reporte: /home/claude/reports/Frecuencia de hábitos diarios y semanales.md

## v17 — Mundo vivo y caserío (2 dic 20:15)
- Vitalidad por zona (VIT/VD): ZONE = estación más cercana por baldosa (initZones). vitOf(hábitos): promedio ponderado últimos 7 días (hoy solo cuenta si ya hiciste algo; modo descanso = mínimo .6). Hábitos con "agua/hidrat" → WATER (fuente/pozo) y la mitad de la vitalidad del Mercado. VD se anima hacia VIT (sube rápido, baja lento) con pétalos al florecer y hojas secas al secarse; S.vp guarda lo mostrado para animar el cambio al volver a abrir.
- drawVitality: capa de sequedad sobre pasto (tinte, grietas, plantas rodadoras) o flores animadas si v>.74. Árboles: color mezclado hacia amarillo y pelados si muy seco (treeTint); pinos también. Hojas que caen de árboles secos.
- ERAS (calcEra con cityLv + 0.25·edificios): 0 caserío (<7), 1 pueblo (<15), 2 villa (<26), 3 ciudad. Caserío: calles de tierra, sin marcas, antorchas, pozo en vez de fuente, sin autos. Pueblo: adoquines, solo bicis. Villa: asfalto y autos. Ciudad: + micros. Banner + noticia al subir de era (S.era).
- Chozas: estaciones nivel 1 vuelven a ser chozas (techo de paja con el color de la estación); edificios de lotes = choza si caserío o barrio nivel 1; versión chica en pueblo/nivel 2 (visType).
- Pantalla de título (#title) en cada apertura: también desbloquea el audio en iPhone.
- Hospital: Controles de salud periódicos (CHK: EMP, dentista, vacunas, influenza, audición, bloqueador, límite de volumen) con S.chk y premio grande; aviso en Objetivos › Hoy.
- Pruebas: t5 (seco vs verde, título, hospital), t.py, t4. fps 60 en iPhone@3.

## v17.1 — Sincronización v3 (2 dic 22:00)
- Problema real: el iPad y el celular creaban cada uno su propia partida; la última en guardarse pisaba a la otra (en la nube quedó "Vecino"). Además el control de "cambios sin subir" vivía en localStorage aparte.
- Ahora: S.gid (id de partida) y S.sb (savedAt de la versión de la nube en que se basa) viajan dentro de la partida. dirty = savedAt > sb.
- Al abrir: se espera a la nube (máx 7 s) antes de mostrar avatar/onboarding (bootPopups). Equipo nuevo o partida sin terminar → adopta la de la nube. Si las dos partidas son distintas (gid distinto o sin hábitos en común) → hoja "Encontramos dos partidas" para elegir una (resolveChoice); la elegida queda en todos los equipos.
- Mismo juego: si la nube cambió y aquí no → adopta; si ambos cambiaron → une (mergeStates). Antes de subir siempre revisa la nube. onSnapshot + revisión cada 30 s + al volver a la app + al cerrar.
- Pantalla de título muestra el estado: "Partida guardada en tu cuenta" o "Solo en este equipo".
- Prueba nueva: tools/repro/tsync.py (dos equipos con db compartido simulado): elegir partida, celular nuevo la adopta, cambio en vivo, cambios simultáneos se juntan. Todo OK.

## v18 — Partir de nada (2 dic 22:55)
- S.found{area:fecha}; founded(id) (Tu Casa siempre). Migrate: áreas con xp>0 o hábitos cumplidos quedan fundadas. Sin fundar: terreno con piedras y letrero "?" (render tipo 19), sin encargado ni decoración, lotes bloqueados, aviso en la hoja de la estación. Al cumplir el primer hábito → foundStation: banner, noticia, pétalos, el encargado entra desde la puerta del pueblo.
- popTarget = (lugares fundados − 1) + 0.6 × edificios construidos (máx 30); checkArrivals tras fundar/construir ("Llegó X a vivir al pueblo"). Vecinos conversan en parejas (updChats). Autos: Ajustes › Autos en las calles (apagado por defecto).
- Partida nueva: lots/res vacíos, bgrant 2 (sin edificios regalados), found vacío. Partidas viejas: hoja única "Partir desde cero" (S.ns); doNewStart reinicia construcciones, monedas, niveles, recursos, era; conserva hábitos/historial/ajustes; S.epoch++ (mergeStates toma entero el de mayor epoch).
- P.speed 200. Nombre flotante del jugador oculto. dust() de lotes renombrado lotDust (antes pisaba al dust de estaciones).
- Pruebas: t6 (oferta, reinicio, fundar Mercado), t.py, tsync.py OK.

## v19 — Pueblo perdido (2 dic 23:00)
- REV (Uint8Array de baldosas descubiertas) + FOGA (opacidad animada). computeRev: claro de Tu Casa (radio 6.5 + 0.35×edificios + 3×era + nivel), claro por lugar fundado (5 + 1.1×nivel + 2×era) y camino desde casa (A* sobre baseBlock = bloque sin niebla, pathToRaw); plaza si era≥1 o ≥4 fundados; lago y muelle en era≥1; calles en era≥2; todo en era 3. Se recalcula al fundar, construir y cada 20 s si cambió (revKey).
- computeBlock: lo no descubierto bloquea el paso. drawFog: monte con arbustos/pinos animados que se despeja con animación. Render salta árboles, props, lotes, faroles, estaciones y NPC dentro del monte. Minimapa con monte y sin lugares sin fundar.
- npcVisible(n) (oculto, encargado sin fundar, dentro del monte) en toque, globos, cercanía y minimapa. Vecinos aparecen/se mueven solo en lo descubierto (villagerTarget envuelve villagerTarget0; spawnVillager reubica).
- propOK: caserío solo flores/arbustos/maceteros; bancas desde pueblo; paraderos y demás desde villa. Micro solo era≥2.
- Ruinas (drawRuins) en lotes vacíos del caserío y en lugares sin fundar ("Ruinas · área").
- Agua: baldosas de agua bajo el lago se pintan como pasto (el óvalo cubre), sin tablita roja; waterEdge: orillas de arena + espuma; drawWaterFx: corriente animada en el río y ondas en el mar.

## v19.1 — Menú claro y construir coherente (2 dic 23:25)
- Ver HECHO v19.1 arriba. Pruebas: audit.py (menú, ciudad, objetivos, estación, ruina), t.py OK.

## v20-23 (2 dic 23:30, hechas seguidas a pedido de Cris)
- v20: PIL (5 pilares) y PK (área→pilar). S.res con claves de pilar (migración suma las 10 áreas). RES[área] muestra el material del pilar. #matBar (⚡ + 5 materiales) en la columna izquierda; hoja de pilar (openPil); pilares arriba de "Tu ciudad"; textos de ayuda/menú con los 5 pilares.
- v21: S.need {c,l,a,t} (comida, leña, agua; bajan 30/día; se llenan por pilar y por hábitos de agua); hogar cálido (>=60 promedio) = +20% monedas. S.en energía (+1 por hábito, máx 12). Hacha: tocar el monte en el borde → "Monte espeso" → despejar (⚡1, +2 🪵, hallazgos al azar); S.clear se suma a computeRev. Herramientas en Tu Casa (S.tools): pico, linterna (despeja más), bote. Humo de la choza si hay leña.
- v22: fogata de viaje junto a Tu Casa (prop 'fogata', acción "Viajar", menú › Mapa del mundo). ZONES: Cerro del Dragón (requiere pico), Bosque Antiguo y Playa Escondida (pronto).
- v23: pelea con el dragón (#zone, canvas propio): barra de ritmo, 3 golpes por día, 3 corazones, daño = fuerza (10 + 6×hábitos de Cuerpo de la semana + niveles) ×1.6 si perfecto; la vida del dragón se mantiene entre días; al vencerlo: monedas + 🪨 + noticia; vuelve con más nivel (S.drg).

## v24-27 (2 dic 23:36)
- #nav (barra inferior) reemplaza chips Objetivos/Construir (ocultos); #act, #tut y #hint suben. updNav en refreshHUD.
- updAura/drawAura (símbolos por lugar según VD), drawFireflies (VD.sueno), waveAt (👋), eraHTML + eraScore; calcEra usa eraScore.
- Pruebas: qa.py (todos los menús y estaciones) 0 errores, t.py, tsync.py, t8, t10 OK.

## v28 — Plan semanal (3 dic 00:25, sobre la v2 de Cris)
- Hábitos por cantidad: h.wq (meta semanal) + h.u (min|veces|pag|km). S.amt[día][hábito]. Tocar el hábito abre "¿Cuánto hiciste hoy?" (+15/30/60/120 min o cantidad libre, borrar). El primer registro del día marca el hábito (XP normal); material extra por cada hora/unidad base; al cumplir la meta: banner + 30 🪙. No exige nada diario; aparece en la lista hasta cumplir la meta. Racha = semanas cumplidas.
- Editor: opción "Cantidad" + unidad + meta con −/+. Migrate conserva wq/u (lista blanca de campos del hábito).
- Plan de la semana (menú › Plan de la semana; se abre solo el domingo o lunes si no está hecho; botón 📅 en Objetivos › Esta semana): 1) cómo te fue (metas semanales y hábitos diarios), premio semanal = 40–200 🪙 + 2–12 de cada material según % cumplido (cobro único por semana, S.plan.paid); 2) ajustar metas con −/+; "Listo" (+20 🪙). Reemplaza la revisión semanal.
- Default nuevo: "Estudiar con foco" = 10 h a la semana.

### Pendiente (orden sugerido, solo cuando Cris lo pida)
1. Capítulos por etapa con hitos y premios únicos. 2. Contratos semanales fácil/medio/difícil dentro del plan del domingo. 3. Misiones de barrio. 4. Eventos (feria, cosecha, lluvia, celebraciones). 5. Vecinos con personalidad media. 6. Pulir estilo (siluetas de edificios, eras, estaciones del año). 7. Calibrar economía para 7-10 hábitos/día (simular 30 días). 8. Zonas Bosque y Playa, huerto.

## v29 — 2026-12-03 (base_version 1796313961-fa81)
- Expansión de Cris integrada a la oficial (onboarding personalizado por áreas, hábito propio, focusAreas, título ilustrado, frases del guardián, pájaros/polen).
- 5 arreglos: título sin sol duplicado ni árbol flotante; "pueblo" en vez de "ciudad"; mascota espera al fin del tutorial; HUD "Hoy —" durante onboarding; aviso del Observatorio.
- Gráficos estilo Stardew: paleta cálida, contornos café oscuro, pasto con matas pixeladas, árboles con copa en capas y brillo arriba-izquierda, bosque denso con hojas pixel, pinos sombreados, chozas con tablones y techo de paja por hileras, veredas naturales en el caserío, modo Pixel (por defecto) / Suaves en Ajustes.
- Tests: t.py, tsync, qa (0 errores, 60 fps), t11, gfx pixel/suave iPhone+iPad OK.

## v30 — 2026-12-03 — Textos nítidos en modo Pixel
- Causa: en Pixel el mundo se dibuja a 0,55× y se agranda con `image-rendering:pixelated`; los textos iban en esa misma capa y salían gruesos y borrosos.
- Arreglo: capa `#gtx` a resolución completa encima del mundo (sin toques). Durante `render()` se graban `fillText`/`strokeText` del lienzo del mundo y los globos, etiquetas, emotes, marcadores de hábitos y monedas flotantes (`hiDraw`); `hiFlush()` los repite con la misma transformación × `hiK`. De noche la capa se oscurece igual que el mundo. En modo Suave la capa queda oculta (1×1 px).
- Sin campos nuevos en la partida (no toca `migrate` ni sync).
- Test nuevo: `tests/ttext.py` (falló antes del arreglo: "sin capa #gtx"; ahora `TEXT FAILS []`).
- Tests: t.py (local noerr; equipo nuevo con el mismo 404 de la línea base), tsync `errs [] []`, qa 0 errores 60,5 fps, t11 noerr, ttext OK, gfx pixel/suave iPhone+iPad noerr.

## v31 — 2026-12-03 — Suelo y monte sin grilla
- Pasto sin damero: se quitó el color alterno por baldosa `(x+y)&1` y los cuadros de tinte por baldosa. Ahora hay manchas en celdas de 8 px (`groundPatches` + `vnoise`) que cruzan las baldosas: claro más amarillo, oscuro más azulado, sin difuminado.
- Caserío: las veredas ya no son franjas verde brillante (antes se pintaban como pasto y la sequedad no las tocaba). Ahora son senderos de tierra con matas que se asoman por los bordes y piedritas (`pathEdge`). La parcela de cada lugar ya no tiene borde blanco punteado.
- Sequedad: el tinte se dibuja en tiras por fila (sin costuras entre baldosas). Las grietas son de pixel, con 3 variantes y brillo arriba, y hay matas secas color paja.
- Monte: arbustos con posición, tamaño y tono variados (3 paletas por grupo con `vnoise`), arbustos chicos entre baldosas, pinos con tronco y luz arriba-izquierda. El suelo oscuro solo va bajo baldosas rodeadas de monte, así el borde queda hecho de arbustos y no en escalera. Los datos por baldosa se calculan una vez (`fogD`).
- Capa de textos: ahora limpia solo el rectángulo usado (antes, toda la capa en cada cuadro).
- gfx.py cierra la Gaceta antes de la foto del mundo.
- Rendimiento: en el escenario del bosque con Chrome headless a DPR 3 (software, este equipo) da 43–44,5 fps frente a 45–46 de v29: dentro del ruido. qa.py 60,5 fps.
- Tests: t.py (local noerr; 404 de favicon en equipo nuevo, igual que la línea base), tsync `errs [] []`, qa 0 errores 60,5 fps, t11 noerr, ttext OK, gfx pixel/suave iPhone+iPad noerr.

## v32 — 2026-12-03 — HUD del celular más ordenado
- Celular (≤700 px): los 6 materiales van en una grilla de 3×2 bajo "Hoy" (182×65 px). Antes era una columna de 64×204 que tapaba un tercio del lado izquierdo. El iPad sigue con la columna, porque ahí sobra espacio. Solo cambia el CSS; los botones y la lógica son los mismos.
- Tests: t.py (local noerr; 404 de favicon igual que la línea base), tsync `errs [] []`, qa 0 errores 60,5 fps, t11 noerr, ttext OK, gfx pixel/suave iPhone+iPad noerr.
- Publicado en el artifact (versión 1796317084-cc44, label v32).
- Siguiente sugerido: título en estilo pixel (hoy es vector plano y no combina con el juego), después capítulos por era y contratos semanales.

## v33 — 2026-12-03 — Etapa 2: orden y estabilidad
- Bloque `CFG` al inicio del script con los valores ajustables (reposo, respaldos, graduación, bonos).
- Partida dañada: si el guardado no se puede leer, se guarda aparte (`-danado-…`, se conservan 3), se carga la última copia buena (`-ok`) y se avisa. Antes partía de cero sin avisar.
- Restaurar respaldo: rechaza textos que no son partida (`{}`), muestra lo que hay ahora frente al respaldo y pide confirmar. Se puede deshacer ("Volver a la partida de antes de restaurar"). Gana a la nube (sube el `epoch`).
- iPhone + iPad: unión de 3 vías con el ancestro común (`S.bases`, historial de versiones de la nube). Monedas, materiales, XP, peces, mascota, lotes, misiones, cofre y decoración suman lo ganado en ambos equipos. Un hábito desmarcado en un equipo queda desmarcado. Si no hay ancestro, se usa la unión anterior.
- Graduación (vez 66) se paga una sola vez (`S.grad`; las partidas viejas se calculan desde el registro). Deshacer resta lo mismo que dio (+8/+25) y la XP de la mascota. Se acabó el truco de marcar y desmarcar.
- `migrate` limita `need`, `amt`, `drg`, `decor`, `hats` y `fish.caught`. Favicon vacío (sin 404).
- Batería: 10 s sin tocar ni caminar → 30 fps; al tocar vuelve a 60.
- Ajustes: "Mostrar fps" (`S.set.fps`, apagado por defecto).
- Una sola acción siguiente: la pista de abajo muestra `nextGoal()` con su botón ("Cumple tu primer hábito de hoy · Ir a Mercado ›") y al tocarla lo hace. Se esconde al caminar, con menú abierto o en el tutorial; ya no se apaga a los 9 s.
- Arreglo: "Ir a …" no hacía nada si la estación no tenía camino (en la niebla). Ahora abre la estación directo, también desde "Siguiente paso" en Objetivos.
- Tests nuevos: `tsave.py` (6 fallas en v32 → 0), `tmerge.py` (4 fallas en v32 → 0, 3 de 3 corridas), `tidle.py` (no corre en v32: no hay contador; ahora reposo 30 fps, al tocar 60, la pista se toca).
- Tests: t.py fresh noerr y local noerr (sin 404), tsync `errs [] []`, qa 0 errores 60,5 fps, t11 noerr, ttext OK, tmerge OK, tsave OK, tidle OK, gfx pixel/suave iPhone+iPad noerr. Evidencia: `production/qa/evidence/villa-v33-pista-{iphone,ipad}.png`.
- Publicado en el artifact (versión 1796327313-729f, label v33). Aceptado por Cris.
