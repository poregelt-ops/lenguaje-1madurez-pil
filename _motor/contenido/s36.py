UNIDAD4 = 'Gramática, léxico, sociolingüística y producción de recursos'
COMP6 = 'Elabora textos, gráficos y otros recursos, a partir de información obtenida a través de medios de comunicación masiva y electrónica.'
IND62 = 'Crea textos, gráficos y otros recursos a partir de la información obtenida en medios de comunicación masiva y electrónica.'


def vf(q, v, ok, mal):
    return {'t': 'vf', 'q': q, 'v': v, 'fb': (ok, mal)}


def op(q, ops):
    return {'t': 'op', 'q': q, 'ops': ops}


def mc(q, ok_txt, ok_fb, malas, pos):
    ops = [(t, False, f) for t, f in malas]
    ops.insert(pos, (ok_txt, True, ok_fb))
    return op(q, ops)


SEMANA = {
 'num': '36', 'unidad': 'IV',
 'unidadNombre': UNIDAD4,
 'indicadorCorto': 'Indicador 6.2',
 'competencia': {'n': 'Competencia 6 · CNB', 't': COMP6},
 'indicador': {'n': 'Indicador de logro 6.2', 't': IND62},
 'seccion': {
   'unidadCorta': 'Proyecto final',
   'titulo': 'Informe escrito y Proyecto Final de Curso · Evaluación Final',
   'sub': 'Cierra el año integrando todo lo aprendido: investiga, redacta y presenta un informe escrito con apoyos visuales, y presenta tu evaluación final.',
   'contenidos': 'Competencia 6 · Indicador 6.2. Estructura y presentación del informe escrito: carátula, introducción, contenido, conclusiones, recomendaciones y bibliografía. Apoyos visuales. Ensayo final. Proyecto Final de Curso. Evaluación Final.',
   'sincronica': 'Sesión en vivo: presentación breve de los informes finales.',
   'evaluacion': 'Informe final escrito en PDF (rúbrica final) más la Evaluación Final del área en Moodle (prueba integradora de 20 preguntas). Valores en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Tu informe final: de la idea a la presentación',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 36 · Cápsula audiovisual', 'sub': 'Proyecto final de curso',
    'l1': 'Tu informe', 'l2': 'final', 'tag': 'Integra todo lo aprendido', 'emo': '🏆', 'bolas': 7,
    'voz': 'Llegaste a la última semana del curso. Hoy reunirás todo lo que aprendiste para presentar un informe escrito completo.'},
   {'tipo': 'tarjetas', 'titulo': 'Partes del informe', 'sub': 'Seis componentes.',
    'cards': [['📕', 'Carátula', 'Título, autor,', 'fecha'], ['🚪', 'Introducción', 'Tema y propósito', ''], ['📄', 'Contenido', 'Desarrollo con', 'datos y fuentes'], ['✅', 'Conclusiones', 'Lo que se', 'aprendió'], ['💡', 'Recomendaciones', 'Propuestas', 'concretas'], ['📚', 'Bibliografía', 'Fuentes', 'consultadas']],
    'voz': 'El informe tiene seis partes. La carátula con el título, el autor y la fecha. La introducción, que presenta el tema y el propósito. El contenido, con datos y fuentes. Las conclusiones, lo que se aprendió. Las recomendaciones, con propuestas concretas. Y la bibliografía, con las fuentes consultadas.'},
   {'tipo': 'metodo', 'titulo': 'Cómo elaborarlo', 'sub': 'Cuatro etapas.', 'nota': 'Aplica las cuatro etapas de redacción.',
    'pasos': [['🗺️', 'Planifica'], ['🔎', 'Investiga'], ['✍️', 'Redacta'], ['🔍', 'Revisa']],
    'voz': 'Para elaborarlo, aplica lo que aprendiste. Planifica el tema y el esquema. Investiga con fuentes confiables y fichas. Redacta con coherencia y buena puntuación. Y revisa por capas antes de entregar.'},
   {'tipo': 'tarjetas', 'titulo': 'Lo que aprendiste este año', 'sub': 'Cuatro unidades.',
    'cards': [['🗣️', 'Argumentar', 'Debates y', 'semiología'], ['📖', 'Leer', 'Estrategias y', 'literatura'], ['✍️', 'Escribir', 'Redacción y', 'ortografía'], ['🔤', 'Analizar', 'Gramática, léxico', 'y recursos']],
    'voz': 'Este año aprendiste a argumentar y a comunicarte. A leer con estrategia y a disfrutar la literatura. A escribir con normas. Y a analizar tu idioma y a crear recursos con la información que investigas.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · El informe es solo para entregar', 'sub': 'Es una oportunidad.', 'emo': '🏆',
    'mito': ['El informe es solo', 'para cumplir.'],
    'evid': [['💬', 'Es una oportunidad', 'de comunicar tus ideas.'], ['🧠', 'Muestra lo que', 'sabes y puedes hacer.']],
    'voz': 'Un mito común es creer que el informe es solo para cumplir. Falso. Es una oportunidad de comunicar tus ideas y de mostrar lo que sabes y puedes hacer.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta final', 'sub': 'Último paso del curso.',
    'ruta': [['📄', 'Lectura: estructura del informe'], ['💻', 'Guía: proyecto final'], ['📝', 'Evaluación final']],
    'frase': 'Terminas el curso: ¡lo lograste!', 'emo': '🏆',
    'voz': 'Esta semana leerás la estructura del informe, elaborarás tu proyecto final y presentarás la evaluación final. Terminas el curso: lo lograste. Felicidades.'},
  ],
  'fuentes': 'Cassany, D. (1995). La cocina de la escritura. Anagrama; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'Estructura y presentación del informe escrito',
  'sub': 'Una lectura para planificar y presentar tu proyecto final',
  'gancho': 'Tu proyecto final integra lo que aprendiste este año: planificar, investigar, redactar, revisar y presentar con apoyos visuales. (Guía didáctica.)',
  'bloques': [
   ['Qué es un informe escrito', '<p>Un <b>informe</b> es un texto funcional que presenta de manera ordenada información sobre un tema, con datos, conclusiones y recomendaciones. Usa lenguaje claro y objetivo. Se usa en el estudio, el trabajo y la comunidad.</p>'],
   ['Partes del informe', '<p><b>Carátula:</b> título, nombre, grado, fecha. <b>Introducción:</b> tema, propósito y qué contiene. <b>Contenido o desarrollo:</b> datos, explicaciones y apoyos visuales (cuadros, gráficos, imágenes). <b>Conclusiones:</b> lo que se aprendió o comprobó. <b>Recomendaciones:</b> propuestas concretas. <b>Bibliografía:</b> fuentes consultadas con sus fichas.</p>'],
   ['Apoyos visuales', '<p>Un cuadro, un gráfico o una imagen ayudan a entender los datos. Deben tener <b>título</b>, ser <b>legibles</b> y estar <b>relacionados con el texto</b>. Se citan con su fuente. No saturan: es mejor pocos y claros.</p>'],
   ['El ensayo final', '<p>Además del informe, puedes cerrar con un <b>ensayo breve</b> donde expreses tu opinión fundamentada sobre el tema, con tesis, argumentos y conclusión. Integra lo aprendido en la Unidad I (argumentación) y en la Unidad III (redacción).</p>'],
  ],
  'bloques2': [
   ['Un ejemplo de esquema', '<p><b>Tema:</b> «La diversidad de idiomas en mi comunidad». <b>Introducción:</b> por qué elegí el tema. <b>Desarrollo:</b> idiomas que se hablan, quiénes los hablan, datos de entrevistas. <b>Conclusiones:</b> lo que descubrí. <b>Recomendaciones:</b> acciones para valorar los idiomas. <b>Bibliografía:</b> fuentes y entrevistas.</p>'],
   ['Presentación', '<p>Entrega tu informe en PDF, con letra legible, márgenes ordenados y páginas numeradas. Si lo presentas oralmente, prepara tres ideas clave y mira al público. Respeta el tiempo.</p>'],
   ['Lista de revisión final', '<p>Revisa por capas: sentido y orden; enlaces y concordancia; puntuación; grafías y tildes. Comprueba que citaste las fuentes y que pediste permiso para usar datos o imágenes de personas.</p>'],
   ['Por qué importa en tu vida', '<p>Saber elaborar un informe te prepara para estudios superiores y para el trabajo. Es un producto que demuestra cómo piensas, investigas y escribes.</p>'],
  ],
  'linea': [['Planificar', 'Tema y esquema'], ['Investigar', 'Fuentes y fichas'], ['Redactar', 'Seis partes'], ['Presentar', 'PDF y apoyos visuales']],
  'preguntas': [
   'Menciona las seis partes de un informe y la función de cada una.',
   'Elige un tema para tu informe y escribe el esquema.',
   'Explica qué requisitos debe cumplir un apoyo visual.',
   'Escribe tu tesis para el ensayo final.'],
  'fuentes': 'Guía didáctica. Marco teórico: Cassany (1995), La cocina de la escritura.',
 },

 'guia': {
  'titulo': 'Proyecto Final de Curso',
  'minProduccion': 120,
  'activacion': {
   'titulo': 'tu mejor trabajo del año',
   'etiqueta': 'Cierre del curso',
   'html': '<p>Este año hiciste debates, lecturas, redacciones, glosarios y recursos informativos. El [[proyecto final|Trabajo que integra los aprendizajes del curso en un producto completo.]] reúne todo en un informe escrito con apoyos visuales.</p>'
           '<p>Elige un tema de tu comunidad, planifica, investiga, redacta, revisa y presenta.</p>',
  },
  'diag': {
   'items': [
    {'t': 'El informe lleva carátula, introducción, contenido, conclusiones, recomendaciones y bibliografía.', 'v': 'V', 'e': 'Son sus seis partes.'},
    {'t': 'Los apoyos visuales no necesitan título.', 'v': 'F', 'e': 'Deben tener título y fuente.'},
    {'t': 'Las conclusiones resumen lo aprendido o comprobado.', 'v': 'V', 'e': 'Cierran el informe.'},
    {'t': 'Conviene revisar el informe antes de entregarlo.', 'v': 'V', 'e': 'Revisa por capas.'}],
   'pregunta': 'Antes de empezar: ¿qué tema de tu comunidad te gustaría investigar?'},
  'modulos': [
   {'tipo': 'tabla', 'titulo': 'Partes del informe', 'intro': 'Filtra por parte.',
    'cols': ['Parte', 'Función', 'Qué incluye', 'Consejo'], 'filtroCol': 0,
    'filas': [
     ['Carátula', 'Identifica el trabajo', 'Título, nombre, grado, fecha', 'Que sea clara y ordenada'],
     ['Introducción', 'Presenta el tema', 'Tema, propósito, contenido', 'Breve y motivadora'],
     ['Contenido', 'Desarrolla', 'Datos, explicaciones, apoyos visuales', 'Con subtítulos y fuentes'],
     ['Conclusiones', 'Cierra las ideas', 'Lo que se aprendió o comprobó', 'No agregar datos nuevos'],
     ['Recomendaciones', 'Propone', 'Acciones concretas', 'Realistas y respetuosas'],
     ['Bibliografía', 'Cita las fuentes', 'Fichas bibliográficas y hemerográficas', 'Ordenadas alfabéticamente']]},
   {'tipo': 'tarjetas', 'titulo': 'Lo que aprendiste este año', 'intro': 'Toca cada tarjeta.',
    'cards': [
     {'n': 'Unidad I', 'ico': '🗣️', 'html': '<p>Argumentación, diálogo, semiología y códigos de Guatemala.</p>'},
     {'n': 'Unidad II', 'ico': '📖', 'html': '<p>Estrategias lectoras, niveles de comprensión y literatura.</p>'},
     {'n': 'Unidad III', 'ico': '✍️', 'html': '<p>Redacción, puntuación, ortografía y tildes.</p>'},
     {'n': 'Unidad IV', 'ico': '🔤', 'html': '<p>Gramática, léxico, idiomas de Guatemala y recursos informativos.</p>'}]},
   {'tipo': 'lectura', 'titulo': 'Plan de tu proyecto',
    'html': '<p>Elige un tema de tu comunidad (idiomas, tradiciones, medio ambiente, salud, oficios…). Planifica con las cuatro etapas, investiga con fichas, redacta un informe de dos a cuatro páginas con al menos un apoyo visual y escribe un ensayo breve de cuatro párrafos con tu opinión.</p>'},
   {'tipo': 'acordeon', 'titulo': 'Lista de revisión final', 'intro': 'Abre cada capa.',
    'items': [
     {'t': 'Sentido y enlaces', 'html': '<p>Ideas ordenadas, conectores y concordancia.</p>'},
     {'t': 'Puntuación', 'html': '<p>Puntos, comas, dos puntos y signos dobles.</p>'},
     {'t': 'Grafías, tildes y fuentes', 'html': '<p>Ortografía, tildes y fuentes citadas.</p>'}]},
  ],
  'glosario': [
   ['Informe', 'Texto que presenta información ordenada sobre un tema.'],
   ['Carátula', 'Primera página con los datos del trabajo.'],
   ['Conclusión', 'Cierre con lo aprendido o comprobado.'],
   ['Recomendación', 'Propuesta de acción.'],
   ['Bibliografía', 'Lista de fuentes consultadas.'],
   ['Apoyo visual', 'Cuadro, gráfico o imagen que complementa el texto.'],
   ['Ensayo', 'Texto breve que defiende una opinión.']],
  'pausa': 'escribe en tres líneas el tema de tu informe y por qué lo elegiste.',
  'practicaA': {'titulo': 'Actividad A · Estructura del informe', 'intro': 'Elige la respuesta correcta.', 'tipo': 'op',
   'items': [
    {'c': 'La parte que presenta el tema y el propósito es la…', 'o': ['introducción', 'bibliografía', 'conclusión', 'carátula'], 'k': 0, 'e': 'Introduce el informe.'},
    {'c': 'La lista de fuentes consultadas es la…', 'o': ['introducción', 'bibliografía', 'conclusión', 'portada'], 'k': 1, 'e': 'Bibliografía.'},
    {'c': 'Las propuestas concretas van en las…', 'o': ['recomendaciones', 'fuentes', 'fichas', 'notas'], 'k': 0, 'e': 'Recomendaciones.'},
    {'c': 'Un apoyo visual debe tener…', 'o': ['título y fuente', 'solo color', 'solo imagen', 'ninguna explicación'], 'k': 0, 'e': 'Título y fuente.'},
    {'c': 'La primera página con título y datos del autor es la…', 'o': ['carátula', 'conclusión', 'bibliografía', 'introducción'], 'k': 0, 'e': 'Carátula.'},
    {'c': 'Antes de entregar el informe conviene…', 'o': ['revisarlo por capas', 'enviarlo sin leer', 'borrar las fuentes', 'cambiar el tema'], 'k': 0, 'e': 'Revisión por capas.'}]},
  'practicaB': {'titulo': 'Actividad B · ¿En qué parte va?', 'intro': 'Clasifica cada elemento según la parte del informe.', 'tipo': 'clasif',
   'categorias': ['Introducción', 'Contenido', 'Conclusiones', 'Bibliografía'],
   'items': [
    {'t': 'Explico por qué elegí este tema', 'k': 'Introducción', 'e': 'Presenta el tema.'},
    {'t': 'Presento un cuadro con los datos de las entrevistas', 'k': 'Contenido', 'e': 'Es desarrollo.'},
    {'t': 'Descubrí que la mayoría de vecinos habla dos idiomas', 'k': 'Conclusiones', 'e': 'Lo que se comprobó.'},
    {'t': 'Pérez, Ana. Cuentos de mi comunidad. 2020.', 'k': 'Bibliografía', 'e': 'Ficha bibliográfica.'},
    {'t': 'Este informe tiene como propósito conocer los idiomas de mi comunidad', 'k': 'Introducción', 'e': 'Propósito.'},
    {'t': 'Explico cómo se transmite el idioma de abuelos a nietos', 'k': 'Contenido', 'e': 'Desarrollo.'},
    {'t': 'Por todo lo anterior, es importante valorar los idiomas', 'k': 'Conclusiones', 'e': 'Cierra las ideas.'},
    {'t': 'López, Carlos. «Parque abre sus puertas». Diario Ejemplo, 2024.', 'k': 'Bibliografía', 'e': 'Ficha hemerográfica.'}]},
  'produccion': [
   'Plan: escribe tu tema, tu propósito y el esquema de tu informe con las seis partes.',
   'Informe: redacta tu informe de dos a cuatro páginas con al menos un apoyo visual y bibliografía.',
   'Ensayo: escribe un ensayo breve de cuatro párrafos con tesis, dos argumentos y conclusión.'],
  'foro': {'intro': 'En el foro <b>Lo que aprendí este año</b> compartirás tu reflexión final. Prepara aquí tu borrador:', 'pasos': ['Escribe lo que más aprendiste.', 'Cuenta qué te costó y cómo lo superaste.', 'Menciona una meta para el próximo año.', 'Escribe al menos cinco líneas.']},
  'metas': ['Planifico y redacto un informe completo.', 'Integro apoyos visuales y fuentes.', 'Reviso por capas.', 'Presento con orgullo mi proyecto final.'],
 },

 'foro': {'titulo': 'Lo que aprendí este año',
  'pregunta': '¿Qué fue lo que más aprendiste en Comunicación y Lenguaje este año? ¿Qué te costó y cómo lo superaste? ¿Qué meta te propones para el próximo año?',
  'pasos': ['Escribe lo que más aprendiste.', 'Cuenta qué te costó y cómo lo superaste.', 'Menciona una meta para el próximo año.'],
  'extension': 'Tu aporte debe tener al menos 5 líneas.',
  'despues': 'comenta el aporte de un compañero y celebra un logro suyo.'},

 'evidencia': {'titulo': 'Evidencia Semana 36', 'puntos': 10, 'tipo': 'Informe final escrito',
  'producto': 'el informe final escrito en PDF con apoyos visuales, bibliografía y ensayo breve (rúbrica final). La evaluación final del área vale 20 puntos.',
  'rubrica': [['Estructura completa del informe', '3 pts', '2 pts', '0-1 pts'], ['Contenido, fuentes y apoyos visuales', '3 pts', '2 pts', '0-1 pts'], ['Redacción: puntuación, grafías y tildes', '2 pts', '1 pt', '0 pts'], ['Ensayo breve con tesis y argumentos', '2 pts', '1 pt', '0 pts']]},

 'quiz': {'nombre': 'Evaluación Final · Prueba integradora de Comunicación y Lenguaje L1', 'puntos': 20,
  'nota': '20 preguntas, 1 punto cada una, un solo intento. Vale 20 puntos (valor provisional).',
  'preguntas': [
   mc('En una argumentación, la idea que se defiende se llama…', 'tesis', 'Correcto.', [('título', 'No es la idea defendida.'), ('conclusión final únicamente', 'La tesis se plantea desde el inicio.')], 0),
   mc('Decir «tú no sabes nada, así que tu opinión no vale» es una falacia…', 'ad hominem', 'Correcto: ataca a la persona.', [('de autoridad', 'No apela a una autoridad.'), ('de generalización', 'No generaliza.')], 1),
   mc('Los signos que representan algo por convención social se llaman…', 'símbolos', 'Correcto.', [('señales naturales', 'No son naturales.'), ('ruidos', 'No son ruidos.')], 2),
   mc('Anticipar de qué tratará un texto antes de leerlo es…', 'predecir', 'Correcto.', [('resumir', 'Se resume después de leer.'), ('memorizar', 'No es memorizar.')], 0),
   mc('Opinar con razones sobre lo que dice un texto corresponde al nivel…', 'argumentativo', 'Correcto.', [('literal', 'El literal identifica datos escritos.'), ('inferencial únicamente', 'Es distinto.')], 0),
   mc('Los tres géneros literarios son…', 'lírico, narrativo y dramático', 'Correcto.', [('noticia, crónica y reportaje', 'Son géneros periodísticos.'), ('informe, carta y aviso', 'Son textos funcionales.')], 2),
   mc('La tradición oral es…', 'literatura que se transmite hablando', 'Correcto.', [('solo literatura escrita', 'No necesita escritura.'), ('un género periodístico', 'No lo es.')], 0),
   mc('En el proceso de redacción, decidir intención, lector y tono es parte de la…', 'planificación', 'Correcto.', [('revisión', 'La revisión corrige.'), ('publicación', 'Viene al final.')], 1),
   mc('Elige la frase con concordancia correcta:', 'Las mochilas azules', 'Correcto.', [('Las mochilas azul', 'El adjetivo no concuerda.'), ('Los mochilas azules', 'El artículo no concuerda.')], 2),
   mc('Tras el saludo de una carta formal se escribe…', 'dos puntos', 'Correcto.', [('coma y punto', 'No corresponde.'), ('puntos suspensivos', 'No corresponde.')], 0),
   mc('¿Cuál está bien escrita?', 'Viaje', 'Correcto.', [('Biaje', 'Se escribe con v.'), ('Viage', 'Termina en -aje.')], 0),
   mc('Las palabras esdrújulas…', 'siempre llevan tilde', 'Correcto.', [('nunca llevan tilde', 'Siempre la llevan.'), ('solo la llevan si terminan en n', 'Siempre la llevan.')], 0),
   mc('En «Yo ___ la respuesta», la forma correcta es…', 'sé', 'Correcto: verbo saber.', [('se', 'Es pronombre.'), ('sè', 'No existe.')], 1),
   mc('Las categorías gramaticales invariables son…', 'adverbio, preposición, conjunción e interjección', 'Correcto.', [('sustantivo, adjetivo y verbo', 'Son variables.'), ('artículo y pronombre', 'Son variables.')], 0),
   mc('Estudiar cómo se combinan las palabras en sintagmas es del nivel…', 'sintáctico', 'Correcto.', [('fonológico', 'Estudia los sonidos.'), ('semántico', 'Estudia el significado.')], 2),
   mc('«Sacacorchos» se forma por…', 'composición', 'Correcto.', [('derivación', 'No es derivación.'), ('parasíntesis', 'No es parasíntesis.')], 0),
   mc('«Chocolate» es una palabra que el español tomó del…', 'náhuatl', 'Correcto.', [('inglés', 'Es del náhuatl.'), ('árabe', 'Es del náhuatl.')], 1),
   mc('La ficha que registra los datos de un periódico es la…', 'hemerográfica', 'Correcto.', [('bibliográfica', 'Registra libros.'), ('de resumen', 'Resume ideas.')], 2),
   mc('La parte de un informe que lista las fuentes consultadas es la…', 'bibliografía', 'Correcto.', [('introducción', 'Presenta el tema.'), ('carátula', 'Es la primera página.')], 0),
   vf('Parafrasear exige citar la fuente aunque se usen palabras propias.', True, 'Correcto.', 'Incorrecto: las ideas ajenas siempre se citan.'),
  ]},
}
