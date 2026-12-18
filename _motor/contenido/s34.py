UNIDAD4 = 'Gramática, léxico, sociolingüística y producción de recursos'
COMP6 = 'Elabora textos, gráficos y otros recursos, a partir de información obtenida a través de medios de comunicación masiva y electrónica.'
IND61 = 'Integra la información obtenida en medios de comunicación masiva y electrónica para elaborar recursos funcionales y de autoaprendizaje.'

NOTICIA = ('Ciudad Verde, 12 de marzo. La alcaldía de Ciudad Verde inauguró ayer un parque comunitario en la colonia Las Flores. '
           'El proyecto, que costó cuatrocientos mil quetzales, incluye juegos infantiles, una cancha y un área de huertos. '
           'La alcaldesa Marta López dijo que el parque beneficiará a más de dos mil familias. Los vecinos pidieron más iluminación y vigilancia. '
           'La alcaldía se comprometió a instalar lámparas en abril.')

SEMANA = {
 'num': '34', 'unidad': 'IV',
 'unidadNombre': UNIDAD4,
 'indicadorCorto': 'Indicador 6.1',
 'competencia': {'n': 'Competencia 6 · CNB', 't': COMP6},
 'indicador': {'n': 'Indicador de logro 6.1', 't': IND61},
 'seccion': {
   'unidadCorta': 'Investigación documental',
   'titulo': 'Investigación documental: fuentes, fichas y organizadores gráficos',
   'sub': 'Investigar no es copiar. Aprende a elegir fuentes confiables, a registrarlas en fichas y a organizar la información en un cuadro sinóptico.',
   'contenidos': 'Competencia 6 · Indicador 6.1. Técnicas de investigación documental. Discriminación de fuentes. Fichas bibliográfica, hemerográfica, de resumen, de cita textual y de paráfrasis. Organizadores gráficos. Géneros periodísticos (noticia y crónica).',
   'sincronica': 'Sesión en vivo: evaluación de fuentes de información.',
   'evaluacion': 'Juego de 4 fichas documentales más un organizador gráfico en PDF (escala de rango). Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Cómo investigar sin plagiar',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 34 · Cápsula audiovisual', 'sub': 'Investigación documental',
    'l1': 'Investiga', 'l2': 'sin plagiar', 'tag': 'Fuentes, fichas y organizadores', 'emo': '🔎', 'bolas': 7,
    'voz': 'Investigar no es copiar y pegar. Hoy aprenderás a elegir buenas fuentes, a registrar lo que encuentras en fichas y a organizar la información sin plagiar.'},
   {'tipo': 'metodo', 'titulo': 'Cómo evaluar una fuente', 'sub': 'Cuatro preguntas.', 'nota': 'Si dudas de la fuente, busca otra que la confirme.',
    'pasos': [['✍️', 'Autor'], ['📅', 'Fecha'], ['🏢', 'Quién publica'], ['🔗', 'Otras fuentes']],
    'voz': 'Para evaluar una fuente, pregunta: ¿quién es el autor? ¿cuándo se publicó? ¿quién la publica? Y ¿otras fuentes confirman lo mismo?'},
   {'tipo': 'tarjetas', 'titulo': 'Cinco tipos de fichas', 'sub': 'Para registrar.',
    'cards': [['📕', 'Bibliográfica', 'Datos de un', 'libro'], ['📰', 'Hemerográfica', 'Datos de un', 'periódico'], ['📝', 'Resumen', 'Idea central con', 'tus palabras'], ['❝', 'Cita textual', 'Palabras exactas', 'entre comillas'], ['🔄', 'Paráfrasis', 'Misma idea con', 'otras palabras']],
    'voz': 'La ficha bibliográfica registra los datos de un libro. La hemerográfica, de un periódico. La de resumen guarda la idea central con tus palabras. La de cita textual, las palabras exactas entre comillas. Y la de paráfrasis, la misma idea dicha con otras palabras.'},
   {'tipo': 'comparar', 'titulo': 'Cita y paráfrasis', 'sub': 'Dos formas de usar una fuente.',
    'izq': {'emo': '❝', 't': 'Cita textual', 'items': ['Palabras exactas', 'Entre comillas', 'Con autor y fuente']},
    'der': {'emo': '🔄', 't': 'Paráfrasis', 'items': ['Tus propias palabras', 'La misma idea', 'También se cita la fuente']}, 'vs': 'VS',
    'voz': 'En la cita textual copias las palabras exactas entre comillas e indicas el autor. En la paráfrasis dices la misma idea con tus palabras, pero también citas la fuente. En ambos casos, se evita el plagio.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Si cambio unas palabras, ya no es plagio', 'sub': 'Hay que citar la fuente.', 'emo': '⚠️',
    'mito': ['Si cambio unas palabras,', 'ya no es plagio.'],
    'evid': [['📚', 'Las ideas ajenas', 'siempre se citan.'], ['🧠', 'Parafrasear bien exige', 'entender el texto.']],
    'voz': 'Un mito común es creer que si cambio unas palabras ya no es plagio. Falso. Las ideas ajenas siempre se citan, y parafrasear bien exige entender el texto.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora, a investigar.',
    'ruta': [['📄', 'Lectura: modelos de fichas'], ['💻', 'Guía: fichas y cuadro sinóptico'], ['📥', 'Evidencia: 4 fichas y organizador']],
    'frase': 'Investiga, cita y crea', 'emo': '🔎',
    'voz': 'Esta semana leerás modelos de fichas, elaborarás cuatro fichas y un cuadro sinóptico de una noticia, y los entregarás en PDF. Investiga, cita y crea.'},
  ],
  'fuentes': 'Cassany, D. (2006). Tras las líneas. Anagrama; American Psychological Association y otros manuales de citación (criterios generales); Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'Modelos de fichas y organizadores gráficos',
  'sub': 'Una lectura para registrar, citar y organizar información sin plagiar',
  'gancho': 'Antes de escribir un informe, necesitas recopilar información de forma ordenada. Aquí tienes modelos para cada ficha. (Datos de ejemplo inventados con fines didácticos.)',
  'bloques': [
   ['Ficha bibliográfica', '<p>Registra un libro: <i>Apellido, Nombre. Título del libro. Ciudad: Editorial, año.</i> Ejemplo (inventado): <i>Pérez, Ana. Cuentos de mi comunidad. Guatemala: Editorial Ejemplo, 2020.</i></p>'],
   ['Ficha hemerográfica', '<p>Registra un artículo de periódico o revista: <i>Autor. «Título del artículo». Nombre del periódico, fecha, página.</i> Ejemplo (inventado): <i>López, Carlos. «Parque comunitario abre sus puertas». Diario Ejemplo, 12 de marzo de 2024, p. 6.</i></p>'],
   ['Fichas de resumen y de cita', '<p>La <b>ficha de resumen</b> sintetiza la idea central con tus palabras. La <b>ficha de cita textual</b> copia exactamente un fragmento entre comillas, con autor y página: <i>«El parque beneficiará a más de dos mil familias» (López, 2024, p. 6).</i></p>'],
   ['Ficha de paráfrasis', '<p>Expresa la misma idea con tus palabras, sin cambiar su significado, y también se cita la fuente: <i>Según López (2024), unas dos mil familias usarán el nuevo parque.</i> Parafrasear exige comprender el texto; cambiar solo una palabra no es paráfrasis.</p>'],
  ],
  'bloques2': [
   ['Una noticia para practicar', '<p><i>%s</i></p><p>Con esta noticia puedes elaborar tus fichas y un cuadro sinóptico.</p>' % NOTICIA],
   ['Géneros periodísticos', '<p>La <b>noticia</b> informa un hecho reciente de manera objetiva y responde: qué, quién, cuándo, dónde y por qué. La <b>crónica</b> narra un hecho en orden cronológico, con detalles y a veces con impresiones del autor. El <b>editorial</b> y la <b>opinión</b> expresan puntos de vista.</p>'],
   ['Cuadro sinóptico', '<p>Es un <b>organizador gráfico</b> que presenta las ideas en forma de llaves o columnas, de lo general a lo particular. Ejemplo para la noticia: <b>Parque comunitario</b> → Qué (inauguración), Dónde (colonia Las Flores), Costo (400 mil quetzales), Beneficiarios (2,000 familias), Pendiente (iluminación en abril).</p>'],
   ['Por qué importa en tu vida', '<p>Saber investigar y citar te protege del plagio y te prepara para el estudio y el trabajo. Una buena ficha ahorra tiempo cuando redactas un informe.</p>'],
  ],
  'linea': [['Buscar', 'Fuentes confiables'], ['Registrar', 'Fichas'], ['Organizar', 'Cuadro sinóptico'], ['Citar', 'Siempre la fuente']],
  'preguntas': [
   'Explica la diferencia entre cita textual y paráfrasis.',
   'Redacta una ficha bibliográfica con un libro que tengas en casa.',
   'Elabora un cuadro sinóptico de la noticia del parque.',
   'Explica por qué cambiar solo una palabra no evita el plagio.'],
  'fuentes': 'Datos y noticia inventados con fines didácticos. Marco teórico: Cassany (2006), Tras las líneas.',
 },

 'guia': {
  'titulo': 'Fichas y cuadro sinóptico',
  'minProduccion': 90,
  'activacion': {
   'titulo': 'de la información al conocimiento',
   'etiqueta': 'Saberes previos · investigación',
   'html': '<p>Cada día lees datos en pantallas y periódicos. Pero ¿cuáles son confiables? La [[investigación documental|Búsqueda, registro y organización de información en fuentes escritas o digitales.]] te enseña a evaluar, registrar y citar lo que encuentras.</p>'
           '<p>Hoy elaborarás fichas y un organizador gráfico a partir de una noticia.</p>',
  },
  'diag': {
   'items': [
    {'t': 'Toda información de internet es confiable.', 'v': 'F', 'e': 'Hay que evaluar la fuente.'},
    {'t': 'La paráfrasis también requiere citar la fuente.', 'v': 'V', 'e': 'Las ideas ajenas se citan.'},
    {'t': 'La ficha hemerográfica registra datos de un periódico.', 'v': 'V', 'e': 'Autor, título, periódico, fecha y página.'},
    {'t': 'Copiar un texto y cambiar una palabra no es plagio.', 'v': 'F', 'e': 'Sí lo es.'}],
   'pregunta': 'Antes de estudiar: ¿cómo sueles saber si una información en internet es confiable?'},
  'modulos': [
   {'tipo': 'tabla', 'titulo': 'Tipos de fichas', 'intro': 'Filtra por tipo de ficha.',
    'cols': ['Ficha', 'Qué registra', 'Datos', 'Ejemplo'], 'filtroCol': 0,
    'filas': [
     ['Bibliográfica', 'Un libro', 'Autor, título, ciudad, editorial, año', 'Pérez, Ana. Cuentos de mi comunidad. 2020.'],
     ['Hemerográfica', 'Artículo de periódico', 'Autor, título, periódico, fecha, página', 'López, C. «Parque…». Diario Ejemplo, 2024.'],
     ['Resumen', 'Idea central', 'Con tus palabras', 'Se inauguró un parque comunitario.'],
     ['Cita textual', 'Palabras exactas', 'Entre comillas, autor y página', '«Beneficiará a más de dos mil familias»'],
     ['Paráfrasis', 'Misma idea, otras palabras', 'Con la fuente', 'Según López, 2 mil familias lo usarán.'],
     ['Organizador', 'Resumen gráfico', 'Cuadro sinóptico', 'Qué, dónde, costo, pendiente']]},
   {'tipo': 'tarjetas', 'titulo': 'Cuatro preguntas para evaluar una fuente', 'intro': 'Toca cada tarjeta.',
    'cards': [
     {'n': 'Autor', 'ico': '✍️', 'html': '<p>¿Quién escribe y qué experiencia tiene?</p>'},
     {'n': 'Fecha', 'ico': '📅', 'html': '<p>¿Está actualizada la información?</p>'},
     {'n': 'Publicador', 'ico': '🏢', 'html': '<p>¿Es una institución o medio confiable?</p>'},
     {'n': 'Contraste', 'ico': '🔗', 'html': '<p>¿Otras fuentes confirman los datos?</p>'}]},
   {'tipo': 'lectura', 'titulo': 'Noticia para fichar',
    'html': '<p><i>%s</i></p><p>Elabora cuatro fichas (hemerográfica, resumen, cita textual y paráfrasis) y un cuadro sinóptico.</p>' % NOTICIA},
   {'tipo': 'acordeon', 'titulo': 'Cómo hacer un cuadro sinóptico', 'intro': 'Abre cada paso.',
    'items': [
     {'t': 'Título', 'html': '<p>Escribe el tema general a la izquierda.</p>'},
     {'t': 'Ideas principales', 'html': '<p>Despliega a la derecha las ideas principales con una llave.</p>'},
     {'t': 'Detalles', 'html': '<p>Cada idea principal se divide en detalles específicos.</p>'}]},
  ],
  'glosario': [
   ['Fuente', 'Origen de la información.'],
   ['Plagio', 'Presentar ideas o textos ajenos como propios.'],
   ['Ficha', 'Tarjeta o registro que guarda datos de una fuente.'],
   ['Cita textual', 'Palabras exactas de la fuente entre comillas.'],
   ['Paráfrasis', 'Misma idea expresada con otras palabras.'],
   ['Organizador gráfico', 'Esquema visual de ideas.'],
   ['Crónica', 'Relato periodístico en orden cronológico.']],
  'pausa': 'busca una noticia breve en un diario. Anota autor, medio y fecha para una ficha hemerográfica.',
  'practicaA': {'titulo': 'Actividad A · Fichas y fuentes', 'intro': 'Elige la respuesta correcta.', 'tipo': 'op',
   'items': [
    {'c': 'La ficha que registra los datos de un periódico es la…', 'o': ['bibliográfica', 'hemerográfica', 'de resumen', 'de paráfrasis'], 'k': 1, 'e': 'Hemerográfica.'},
    {'c': 'La cita textual debe ir…', 'o': ['entre comillas', 'sin comillas', 'en mayúsculas', 'en cursiva solamente'], 'k': 0, 'e': 'Entre comillas, con autor.'},
    {'c': 'La paráfrasis consiste en…', 'o': ['copiar exactamente', 'decir la misma idea con otras palabras y citar la fuente', 'inventar datos', 'cambiar una palabra'], 'k': 1, 'e': 'Misma idea, otras palabras.'},
    {'c': 'Plagiar es…', 'o': ['citar la fuente', 'presentar como propio un texto ajeno', 'resumir con tus palabras', 'usar fichas'], 'k': 1, 'e': 'Es presentar lo ajeno como propio.'},
    {'c': '¿Cuál es una pregunta para evaluar una fuente?', 'o': ['¿Quién es el autor?', '¿Cuántas letras tiene?', '¿De qué color es la página?', '¿Es larga?'], 'k': 0, 'e': 'El autor da confianza.'},
    {'c': 'La crónica se caracteriza por…', 'o': ['narrar en orden cronológico', 'ser solo opinión', 'no tener datos', 'ser una receta'], 'k': 0, 'e': 'Narra el hecho en orden.'}]},
  'practicaB': {'titulo': 'Actividad B · ¿Qué ficha es?', 'intro': 'Clasifica cada ejemplo según el tipo de ficha.', 'tipo': 'clasif',
   'categorias': ['Cita textual', 'Paráfrasis', 'Resumen'],
   'items': [
    {'t': '«El parque beneficiará a más de dos mil familias» (López, 2024)', 'k': 'Cita textual', 'e': 'Palabras exactas entre comillas.'},
    {'t': 'Según López (2024), unas dos mil familias usarán el parque.', 'k': 'Paráfrasis', 'e': 'Misma idea con otras palabras y fuente.'},
    {'t': 'Se inauguró un parque comunitario con juegos, cancha y huertos.', 'k': 'Resumen', 'e': 'Idea central resumida.'},
    {'t': '«Los vecinos pidieron más iluminación y vigilancia» (López, 2024)', 'k': 'Cita textual', 'e': 'Palabras exactas.'},
    {'t': 'Los habitantes solicitaron más luz y seguridad (López, 2024).', 'k': 'Paráfrasis', 'e': 'Reformulación con fuente.'},
    {'t': 'La alcaldía instalará lámparas en abril.', 'k': 'Resumen', 'e': 'Idea central.'},
    {'t': '«Costó cuatrocientos mil quetzales» (López, 2024)', 'k': 'Cita textual', 'e': 'Palabras exactas.'},
    {'t': 'El proyecto tuvo un costo de 400 mil quetzales, según López (2024).', 'k': 'Paráfrasis', 'e': 'Misma idea, otras palabras.'}]},
  'produccion': [
   'Cuatro fichas: elabora una ficha hemerográfica, una de resumen, una de cita textual y una de paráfrasis de la noticia del parque.',
   'Cuadro sinóptico: elabora un cuadro sinóptico de la noticia con tema, ideas principales y detalles.',
   'Evaluación de fuente: elige una noticia de internet y responde las cuatro preguntas de evaluación de fuente.'],
  'foro': {'intro': 'En el foro <b>¿Fuente confiable?</b> compartirás tu evaluación de una fuente. Prepara aquí tu borrador:', 'pasos': ['Indica la fuente.', 'Responde las cuatro preguntas.', 'Concluye si es confiable.', 'Escribe al menos cuatro líneas.']},
  'metas': ['Evalúo la confiabilidad de las fuentes.', 'Elaboro fichas documentales.', 'Cito y parafraseo sin plagiar.', 'Organizo ideas en un cuadro sinóptico.'],
 },

 'foro': {'titulo': '¿Fuente confiable?',
  'pregunta': 'Elige una noticia o una página de internet y evalúa si es una fuente confiable, respondiendo las cuatro preguntas: autor, fecha, publicador y contraste.',
  'pasos': ['Indica la fuente que elegiste.', 'Responde las cuatro preguntas.', 'Concluye si es confiable y por qué.'],
  'extension': 'Tu respuesta debe tener al menos 4 líneas.',
  'despues': 'comenta la evaluación de un compañero y sugiere otra fuente para contrastar.'},

 'evidencia': {'titulo': 'Evidencia Semana 34', 'puntos': 10, 'tipo': 'Cuatro fichas y organizador gráfico',
  'producto': 'la guía en PDF con tus cuatro fichas documentales y tu cuadro sinóptico (escala de rango).',
  'rubrica': [['Cuatro fichas completas y correctas', '4 pts', '2-3 pts', '0-1 pts'], ['Cuadro sinóptico claro y completo', '3 pts', '2 pts', '0-1 pts'], ['Evaluación de una fuente', '2 pts', '1 pt', '0 pts'], ['Prácticas resueltas', '1 pt', '0.5 pts', '0 pts']]},
}
