UNIDAD4 = 'Gramática, léxico, sociolingüística y producción de recursos'
COMP6 = 'Elabora textos, gráficos y otros recursos, a partir de información obtenida a través de medios de comunicación masiva y electrónica.'
IND62 = 'Crea textos, gráficos y otros recursos a partir de la información obtenida en medios de comunicación masiva y electrónica.'

CRONICA = ('Sábado por la mañana en la colonia Las Flores: antes de las nueve ya había filas de niños con cubetas y palas. '
           'La jornada de siembra comenzó con unas palabras de la señora Elena, vecina fundadora, y terminó con una pequeña ronda de refacción. '
           'Al mediodía, los surcos estaban listos y los vecinos prometieron regar las plantas por turnos.')

SEMANA = {
 'num': '35', 'unidad': 'IV',
 'unidadNombre': UNIDAD4,
 'indicadorCorto': 'Indicador 6.2',
 'competencia': {'n': 'Competencia 6 · CNB', 't': COMP6},
 'indicador': {'n': 'Indicador de logro 6.2', 't': IND62},
 'seccion': {
   'unidadCorta': 'Recursos informativos',
   'titulo': 'Trifoliares, carteles y géneros periodísticos: informar a tu comunidad',
   'sub': 'Un buen recurso informativo atrae, informa y mueve a la acción. Planifica un trifoliar o cartel y escribe una crónica breve.',
   'contenidos': 'Competencia 6 · Indicador 6.2. Documentos de comunicación masiva y visual: trifoliares, volantes, carteles y periódicos murales. Géneros periodísticos: crónica, reportaje y opinión. Diseño informativo y estructura periodística.',
   'sincronica': 'Sesión en vivo: presentación de bocetos de trifoliares y carteles.',
   'evaluacion': 'Trifoliar o cartel digital más una crónica breve en PDF (rúbrica). Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Informa con claridad y diseño',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 35 · Cápsula audiovisual', 'sub': 'Recursos informativos',
    'l1': 'Informa', 'l2': 'a tu comunidad', 'tag': 'Trifoliares, carteles y crónicas', 'emo': '📢', 'bolas': 7,
    'voz': 'Un cartel o un trifoliar bien hecho puede movilizar a toda una comunidad. Hoy aprenderás a diseñar recursos informativos y a escribir una crónica.'},
   {'tipo': 'tarjetas', 'titulo': 'Recursos informativos', 'sub': 'Cuatro formatos.',
    'cards': [['📄', 'Trifoliar', 'Hoja doblada en', 'tres partes'], ['🗞️', 'Volante', 'Hoja breve para', 'repartir'], ['🪧', 'Cartel', 'Mensaje grande', 'para ver a distancia'], ['📌', 'Periódico mural', 'Noticias en un', 'espacio público']],
    'voz': 'El trifoliar es una hoja doblada en tres partes. El volante es una hoja breve para repartir. El cartel es un mensaje grande que se ve a distancia. Y el periódico mural reúne noticias en un espacio público.'},
   {'tipo': 'metodo', 'titulo': 'Diseño que informa', 'sub': 'Cuatro reglas.', 'nota': 'Menos texto, más claridad.',
    'pasos': [['🎯', 'Un mensaje'], ['🔠', 'Letra legible'], ['🎨', 'Pocos colores'], ['📣', 'Llamada a la acción']],
    'voz': 'Para diseñar un buen recurso, usa un solo mensaje principal. Letras que se lean fácilmente. Pocos colores que combinen bien. Y una llamada clara a la acción.'},
   {'tipo': 'comparar', 'titulo': 'Noticia, crónica y reportaje', 'sub': 'Géneros periodísticos.',
    'izq': {'emo': '📰', 't': 'Noticia', 'items': ['Informa un hecho reciente', 'Es breve y objetiva', 'Responde qué, quién, cuándo']},
    'der': {'emo': '📖', 't': 'Crónica y reportaje', 'items': ['Narran con más detalle', 'La crónica sigue el orden del tiempo', 'El reportaje investiga a fondo']}, 'vs': 'VS',
    'voz': 'La noticia informa un hecho reciente de manera breve y objetiva. La crónica narra con más detalle, siguiendo el orden del tiempo. Y el reportaje investiga un tema a fondo.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Más texto informa más', 'sub': 'Lo claro informa mejor.', 'emo': '✂️',
    'mito': ['Más texto', 'informa mejor.'],
    'evid': [['👁️', 'Se lee de un vistazo', 'si es breve.'], ['🎯', 'Un mensaje claro', 'se recuerda más.']],
    'voz': 'Un mito común es creer que más texto informa mejor. Falso. Un cartel se lee de un vistazo si es breve, y un mensaje claro se recuerda más.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora, a crear.',
    'ruta': [['📄', 'Lectura: diseño informativo'], ['💻', 'Guía: planifica tu recurso'], ['📥', 'Evidencia: recurso y crónica']],
    'frase': 'Informa con claridad', 'emo': '📢',
    'voz': 'Esta semana leerás sobre diseño informativo, planificarás tu recurso y entregarás un trifoliar o cartel con una crónica breve. Informa con claridad.'},
  ],
  'fuentes': 'Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1; criterios generales de diseño gráfico y periodismo escolar.',
 },

 'caso': {
  'titulo': 'Diseño informativo y estructura periodística',
  'sub': 'Una lectura para planificar un recurso informativo para tu comunidad',
  'gancho': 'Avisos, carteles y trifoliares ayudan a las comunidades a organizarse. Aprende a diseñarlos y a escribir una crónica. (Ejemplos inventados con fines didácticos.)',
  'bloques': [
   ['Trifoliar, volante, cartel y periódico mural', '<p>El <b>trifoliar</b> es una hoja doblada en tres partes, con portada, contenido y datos de contacto. El <b>volante</b> es una hoja breve para repartir. El <b>cartel</b> comunica un mensaje principal con imagen y letra grande. El <b>periódico mural</b> exhibe noticias, avisos y reportajes en un espacio común.</p>'],
   ['Reglas de diseño informativo', '<p>1) <b>Un mensaje principal</b> claro. 2) <b>Jerarquía visual</b>: el título más grande, luego los datos, al final el contacto. 3) <b>Letra legible</b> y con buen contraste. 4) <b>Pocos colores</b> que combinen. 5) <b>Imágenes</b> relacionadas con el tema. 6) <b>Llamada a la acción</b>: «Ven», «Únete», «Participa».</p>'],
   ['Estructura de un trifoliar', '<p><b>Portada:</b> título y una imagen. <b>Interior:</b> tres bloques breves (qué, cómo, por qué). <b>Contraportada:</b> datos de contacto, fecha, lugar. Usa frases cortas y viñetas.</p>'],
   ['Crónica, reportaje y opinión', '<p>La <b>crónica</b> narra un hecho en orden cronológico, con detalles y ambiente. El <b>reportaje</b> investiga un tema a profundidad con varias fuentes. La <b>opinión</b> expresa un punto de vista fundamentado. La <b>noticia</b> informa un hecho reciente de manera objetiva.</p>'],
  ],
  'bloques2': [
   ['Ejemplo de crónica breve', '<p><i>«%s»</i></p><p>Observa el orden cronológico, los detalles (cubetas, palas, filas) y el cierre con un compromiso.</p>' % CRONICA],
   ['Cómo escribir una crónica', '<p>1) Elige un hecho real de tu comunidad. 2) Anota qué, quién, cuándo y dónde. 3) Narra en orden del tiempo, con detalles de lo que viste y oíste. 4) Incluye alguna voz de los participantes. 5) Cierra con una idea final. 6) Revisa ortografía y puntuación.</p>'],
   ['Ética en el manejo de fuentes', '<p>Pide permiso para publicar fotos o nombres de personas, cita las fuentes y no inventes datos. Respeta las opiniones de los demás aunque no coincidan con la tuya.</p>'],
   ['Por qué importa en tu vida', '<p>Informar bien es una habilidad útil en el trabajo, en una asociación o en tu comunidad. Un buen recurso informativo reúne ideas, diseño y respeto.</p>'],
  ],
  'linea': [['Planificar', 'Mensaje, público y formato'], ['Redactar', 'Textos breves y claros'], ['Diseñar', 'Jerarquía, color y letra'], ['Revisar', 'Datos, ortografía y permisos']],
  'preguntas': [
   'Explica la diferencia entre un trifoliar y un cartel.',
   'Escribe el mensaje principal y la llamada a la acción de un cartel para tu comunidad.',
   'Explica por qué la crónica sigue el orden cronológico.',
   'Elige un hecho de tu comunidad y escribe qué, quién, cuándo y dónde para una crónica.'],
  'fuentes': 'Ejemplos inventados con fines didácticos. Marco: criterios generales de diseño gráfico y periodismo escolar.',
 },

 'guia': {
  'titulo': 'Planifica tu recurso informativo',
  'minProduccion': 90,
  'activacion': {
   'titulo': 'un aviso que sí funciona',
   'etiqueta': 'Saberes previos · comunicación masiva',
   'html': '<p>Piensa en un cartel que viste y recordaste. ¿Qué lo hizo efectivo? Probablemente tenía un mensaje claro, buen diseño y una [[llamada a la acción|Frase que invita al público a hacer algo: ven, únete, participa.]].</p>'
           '<p>Hoy planificarás un trifoliar o cartel para tu comunidad y escribirás una crónica breve.</p>',
  },
  'diag': {
   'items': [
    {'t': 'Un cartel debe tener mucho texto.', 'v': 'F', 'e': 'Debe ser breve y claro.'},
    {'t': 'La crónica narra en orden cronológico.', 'v': 'V', 'e': 'Sigue el orden del tiempo.'},
    {'t': 'El trifoliar es una hoja doblada en tres partes.', 'v': 'V', 'e': 'Lleva portada, contenido y contacto.'},
    {'t': 'Se puede publicar la foto de cualquier persona sin avisar.', 'v': 'F', 'e': 'Hay que pedir permiso.'}],
   'pregunta': 'Antes de estudiar: ¿qué problema o evento de tu comunidad te gustaría comunicar?'},
  'modulos': [
   {'tipo': 'tabla', 'titulo': 'Recursos informativos', 'intro': 'Filtra por recurso.',
    'cols': ['Recurso', 'Qué es', 'Cuándo usarlo', 'Cuidado'], 'filtroCol': 0,
    'filas': [
     ['Trifoliar', 'Hoja doblada en tres partes', 'Explicar un tema o servicio', 'No sobrecargar de texto'],
     ['Volante', 'Hoja breve', 'Anunciar un evento', 'Incluir fecha, hora y lugar'],
     ['Cartel', 'Mensaje grande', 'Llamar la atención a distancia', 'Un solo mensaje'],
     ['Periódico mural', 'Conjunto de noticias', 'Informar en la escuela o comunidad', 'Actualizarlo'],
     ['Crónica', 'Relato cronológico', 'Narrar un hecho vivido', 'Cuidar los datos'],
     ['Reportaje', 'Investigación a fondo', 'Tratar un tema con varias fuentes', 'Citar fuentes']]},
   {'tipo': 'tarjetas', 'titulo': 'Reglas de diseño', 'intro': 'Toca cada tarjeta.',
    'cards': [
     {'n': 'Un mensaje', 'ico': '🎯', 'html': '<p>Elige una idea principal y destácala.</p>'},
     {'n': 'Jerarquía', 'ico': '🔠', 'html': '<p>Título grande, datos medianos, contacto pequeño.</p>'},
     {'n': 'Color y contraste', 'ico': '🎨', 'html': '<p>Pocos colores y texto fácil de leer.</p>'},
     {'n': 'Llamada a la acción', 'ico': '📣', 'html': '<p>Ven, únete, participa, inscríbete.</p>'}]},
   {'tipo': 'lectura', 'titulo': 'Crónica de ejemplo',
    'html': '<p><i>«%s»</i></p><p>Escribe tu propia crónica breve de un hecho real de tu comunidad, en orden cronológico y con detalles.</p>' % CRONICA},
   {'tipo': 'acordeon', 'titulo': 'Plan de tu recurso', 'intro': 'Abre cada parte.',
    'items': [
     {'t': 'Propósito y público', 'html': '<p>¿Qué quieres lograr y a quién te diriges?</p>'},
     {'t': 'Contenido', 'html': '<p>Título, tres bloques breves, datos de contacto y llamada a la acción.</p>'},
     {'t': 'Diseño', 'html': '<p>Colores, letra, imágenes y distribución.</p>'}]},
  ],
  'glosario': [
   ['Trifoliar', 'Hoja doblada en tres partes.'],
   ['Volante', 'Hoja breve para repartir.'],
   ['Cartel', 'Anuncio con mensaje, imagen y letra grande.'],
   ['Periódico mural', 'Panel con noticias y avisos.'],
   ['Crónica', 'Relato de un hecho en orden cronológico.'],
   ['Reportaje', 'Investigación periodística a fondo.'],
   ['Llamada a la acción', 'Frase que invita a participar.']],
  'pausa': 'recuerda un cartel que viste hoy. ¿Qué mensaje comunicaba y qué recurso de diseño usó?',
  'practicaA': {'titulo': 'Actividad A · Recursos y géneros', 'intro': 'Elige la respuesta correcta.', 'tipo': 'op',
   'items': [
    {'c': 'El trifoliar es una hoja…', 'o': ['sin doblar', 'doblada en tres partes', 'de un solo color', 'solo con imágenes'], 'k': 1, 'e': 'Se dobla en tres.'},
    {'c': 'La crónica narra…', 'o': ['sin orden', 'en orden cronológico', 'solo opiniones', 'solo cifras'], 'k': 1, 'e': 'Sigue el orden del tiempo.'},
    {'c': 'Un cartel eficaz tiene…', 'o': ['un mensaje principal claro', 'muchos mensajes', 'letra muy pequeña', 'ningún color'], 'k': 0, 'e': 'Debe comunicar una idea.'},
    {'c': '«Únete a la jornada de limpieza» es…', 'o': ['una llamada a la acción', 'una noticia', 'una crónica', 'una cita'], 'k': 0, 'e': 'Invita a participar.'},
    {'c': 'El género que investiga un tema a fondo con varias fuentes es el…', 'o': ['reportaje', 'volante', 'cartel', 'aviso'], 'k': 0, 'e': 'El reportaje.'},
    {'c': 'Antes de publicar la foto de una persona conviene…', 'o': ['pedir permiso', 'cambiar su nombre', 'no decir nada', 'copiarla de otra fuente'], 'k': 0, 'e': 'Se pide permiso.'}]},
  'practicaB': {'titulo': 'Actividad B · ¿Qué recurso uso?', 'intro': 'Clasifica cada necesidad según el recurso más adecuado.', 'tipo': 'clasif',
   'categorias': ['Cartel', 'Trifoliar', 'Crónica'],
   'items': [
    {'t': 'Llamar la atención a distancia sobre una jornada de limpieza', 'k': 'Cartel', 'e': 'Mensaje breve y grande.'},
    {'t': 'Explicar paso a paso cómo separar la basura', 'k': 'Trifoliar', 'e': 'Permite varios bloques.'},
    {'t': 'Narrar lo ocurrido en una feria de la escuela', 'k': 'Crónica', 'e': 'Relato de un hecho.'},
    {'t': 'Anunciar una venta de comida con fecha y lugar', 'k': 'Cartel', 'e': 'Mensaje breve.'},
    {'t': 'Explicar los servicios de una biblioteca comunitaria', 'k': 'Trifoliar', 'e': 'Contenido organizado.'},
    {'t': 'Contar cómo fue el partido del sábado', 'k': 'Crónica', 'e': 'Relato cronológico.'},
    {'t': 'Invitar a una reunión de vecinos', 'k': 'Cartel', 'e': 'Mensaje con llamada a la acción.'},
    {'t': 'Informar sobre la vacunación con datos y consejos', 'k': 'Trifoliar', 'e': 'Informa en varios bloques.'}]},
  'produccion': [
   'Plan: completa el plan de tu recurso (propósito, público, contenido y diseño) y haz un boceto.',
   'Recurso: crea un trifoliar o un cartel digital (puede ser en un procesador de texto o una herramienta gratuita) con un mensaje principal y una llamada a la acción.',
   'Crónica: escribe una crónica breve (8 a 10 líneas) de un hecho real de tu comunidad, con permiso de las personas que mencionas.'],
  'foro': {'intro': 'En el foro <b>Mi recurso para la comunidad</b> compartirás tu boceto. Prepara aquí tu borrador:', 'pasos': ['Describe tu recurso.', 'Indica el mensaje y la llamada a la acción.', 'Pide una sugerencia a tus compañeros.', 'Escribe al menos cuatro líneas.']},
  'metas': ['Planifico un recurso informativo.', 'Diseño con claridad.', 'Escribo una crónica breve.', 'Respeto las fuentes y las personas.'],
 },

 'foro': {'titulo': 'Mi recurso para la comunidad',
  'pregunta': 'Describe el recurso informativo que vas a crear (trifoliar, cartel o volante), su mensaje principal y su llamada a la acción.',
  'pasos': ['Describe el recurso y su propósito.', 'Indica el mensaje y la llamada a la acción.', 'Pide una sugerencia a tus compañeros.'],
  'extension': 'Tu aporte debe tener al menos 4 líneas.',
  'despues': 'comenta el recurso de un compañero con una sugerencia respetuosa de mejora.'},

 'evidencia': {'titulo': 'Evidencia Semana 35', 'puntos': 10, 'tipo': 'Recurso informativo y crónica',
  'producto': 'un trifoliar o cartel digital y una crónica breve, entregados en PDF junto con tu plan (rúbrica).',
  'rubrica': [['Recurso con mensaje claro y diseño legible', '4 pts', '2-3 pts', '0-1 pts'], ['Crónica breve en orden cronológico', '3 pts', '2 pts', '0-1 pts'], ['Plan y respeto de las fuentes y permisos', '2 pts', '1 pt', '0 pts'], ['Prácticas resueltas', '1 pt', '0.5 pts', '0 pts']]},
}
