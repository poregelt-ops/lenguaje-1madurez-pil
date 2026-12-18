UNIDAD3 = 'Normativa ortográfica y proceso de redacción'
COMP4 = 'Elabora diferentes tipos de textos, siguiendo la normativa del idioma, para los que selecciona la estructura adecuada a sus intenciones comunicativas.'


def vf(q, v, ok, mal):
    return {'t': 'vf', 'q': q, 'v': v, 'fb': (ok, mal)}


def op(q, ops):
    return {'t': 'op', 'q': q, 'ops': ops}


def mc(q, ok_txt, ok_fb, malas, pos):
    ops = [(t, False, f) for t, f in malas]
    ops.insert(pos, (ok_txt, True, ok_fb))
    return op(q, ops)


BORRADOR = ('Querido vecino. Le escribo para pedirle que no haga ruido despues de las diez de la noche. mi hijo tiene examen y necesita descansar, '
            'por eso le agradeceria su colaboracion. Con cuanto gusto le ayudare si necesita algo. Atentamente Rosa')

SEMANA = {
 'num': '27', 'unidad': 'III',
 'unidadNombre': UNIDAD3,
 'indicadorCorto': 'Indicadores 4.1 a 4.4',
 'competencia': {'n': 'Competencia 4 · CNB', 't': COMP4},
 'indicador': {'n': 'Indicadores de logro 4.1 a 4.4', 't': 'Redacta siguiendo las cuatro etapas, aplica puntuación, grafías y tilde en los textos que escribe.'},
 'seccion': {
   'unidadCorta': 'Taller integral',
   'titulo': 'Taller integral de redacción normativa · Evaluación de la Unidad III',
   'sub': 'Reúne todo lo que aprendiste: etapas de redacción, puntuación, grafías y tildes. Revisa un texto completo y cierra la unidad con tu prueba normativa.',
   'contenidos': 'Competencia 4 · Indicadores 4.1 a 4.4. Aplicación conjunta de las etapas de redacción, la puntuación, las grafías y la acentuación. Proyecto de unidad: texto funcional revisado. Evaluación de la Unidad III.',
   'sincronica': 'Sesión en vivo: revisión colectiva de un texto con la lista de revisión de la unidad.',
   'evaluacion': 'Texto funcional revisado en PDF (rúbrica) más la Evaluación de la Unidad III en Moodle (prueba normativa de 20 preguntas). Valores en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Revisa como un editor',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 27 · Cápsula audiovisual', 'sub': 'Taller integral de redacción normativa',
    'l1': 'Revisa', 'l2': 'como un editor', 'tag': 'Cierre de la Unidad III', 'emo': '🧰', 'bolas': 7,
    'voz': 'Llegaste al cierre de la Unidad III. Hoy reunirás todo lo que aprendiste para redactar y revisar un texto completo, como lo haría un editor.'},
   {'tipo': 'tarjetas', 'titulo': 'Lo que aprendiste', 'sub': 'Cuatro herramientas.',
    'cards': [['🗺️', 'Etapas', 'Planificar, organizar,', 'escribir y revisar'], ['✒️', 'Puntuación', 'Coma, punto,', 'dos puntos y más'], ['🔤', 'Grafías', 'B, V, G, J, H,', 'C, Z, S y otras'], ['´', 'Tildes', 'Agudas, graves,', 'hiatos y diacríticas']],
    'voz': 'Aprendiste las cuatro etapas de la redacción, los signos de puntuación, las grafías que se confunden y las reglas de la tilde. Hoy las usarás juntas.'},
   {'tipo': 'metodo', 'titulo': 'Lista de revisión', 'sub': 'Cuatro lecturas.', 'nota': 'Revisa una cosa por vez: así no se te escapa nada.',
    'pasos': [['🧠', 'Sentido y orden'], ['🔗', 'Enlaces y concordancia'], ['✒️', 'Puntuación'], ['🔤', 'Grafías y tildes']],
    'voz': 'Revisa en cuatro lecturas. Primero, el sentido y el orden de las ideas. Segundo, los enlaces y la concordancia. Tercero, la puntuación. Y cuarto, las grafías y las tildes.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Con una revisión basta', 'sub': 'Conviene revisar por capas.', 'emo': '🔍',
    'mito': ['Con releer', 'una vez basta.'],
    'evid': [['🔁', 'Cada lectura busca', 'una cosa distinta.'], ['👥', 'Otra persona detecta', 'lo que tú ya no ves.']],
    'voz': 'Un mito común es creer que con releer una vez basta. Falso. Cada lectura busca una cosa distinta, y otra persona detecta lo que tú ya no ves.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Cierra la Unidad III.',
    'ruta': [['📄', 'Lectura: texto para revisar'], ['💻', 'Guía: taller integral'], ['📝', 'Prueba de la Unidad III']],
    'frase': 'Revisa por capas y entrega con orgullo', 'emo': '🧰',
    'voz': 'Esta semana revisarás un texto completo, entregarás tu texto funcional revisado y presentarás la prueba de la unidad. Revisa por capas y entrega con orgullo.'},
  ],
  'fuentes': 'Real Academia Española y ASALE (2010). Ortografía de la lengua española; Cassany, D. (1995). La cocina de la escritura. Anagrama; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'Un texto para revisar: la nota de Rosa',
  'sub': 'Una lectura para aplicar todo lo aprendido en la Unidad III',
  'gancho': 'Rosa redactó una nota para su vecino. Tiene buenas ideas, pero necesita revisión. Revísala por capas. (Situación ficticia con fines didácticos.)',
  'bloques': [
   ['El borrador de Rosa', '<p><i>«%s»</i></p><p>¿Qué problemas notas? Antes de seguir, intenta encontrarlos por tu cuenta.</p>' % BORRADOR],
   ['Primera lectura: sentido y orden', '<p>La nota tiene un orden razonable: saludo, petición, razón y despedida. Sin embargo, el saludo termina en punto en lugar de dos puntos, y la frase «Con cuanto gusto le ayudaré» no se conecta bien con el resto. Conviene quitarla o enlazarla con «Además».</p>'],
   ['Segunda lectura: enlaces y concordancia', '<p>No hay errores de concordancia graves, pero se pueden mejorar los enlaces: «mi hijo tiene examen y necesita descansar; por eso le agradecería su colaboración». El punto y coma une las dos ideas relacionadas.</p>'],
   ['Tercera lectura: puntuación', '<p>Faltan: dos puntos tras «Querido vecino», mayúscula en «Mi hijo» tras el punto, coma antes de «por eso» o punto y coma, y coma antes de la firma («Atentamente,» y luego «Rosa»). Cada signo tiene su regla.</p>'],
  ],
  'bloques2': [
   ['Cuarta lectura: grafías y tildes', '<p>Faltan tildes en <b>después</b>, <b>agradecería</b>, <b>colaboración</b> y <b>ayudaré</b>. «Con cuanto gusto» debería ser «Con cuánto gusto» si es exclamación, o simplemente «Con mucho gusto». La grafía de «agradecería» y de «colaboración» es correcta.</p>'],
   ['Versión revisada', '<p><i>«Querido vecino: le escribo para pedirle que no haga ruido después de las diez de la noche. Mi hijo tiene examen y necesita descansar; por eso le agradecería su colaboración. Además, con mucho gusto le ayudaré si necesita algo. Atentamente, Rosa».</i></p>'],
   ['Cómo preparar tu texto funcional', '<p>Tu <b>proyecto de unidad</b> es un texto funcional (una carta, una solicitud o un aviso) que redactarás con las cuatro etapas: planifica, organiza, escribe y revisa por capas. Entrégalo con tu esquema y tu lista de revisión marcada.</p>'],
   ['Por qué importa en tu vida', '<p>Redactar y revisar con calma te ayuda a presentar solicitudes, correos y trabajos sin errores. Cada texto que entregas es una carta de presentación de ti.</p>'],
  ],
  'linea': [['1', 'Sentido y orden'], ['2', 'Enlaces y concordancia'], ['3', 'Puntuación'], ['4', 'Grafías y tildes']],
  'preguntas': [
   'Menciona dos errores de puntuación del borrador de Rosa y cómo se corrigen.',
   'Escribe tres palabras del borrador que necesitaban tilde y explica por qué.',
   'Redacta tu propia versión del borrador y compárala con la versión revisada.',
   'Elige el tipo de texto funcional que redactarás como proyecto de unidad.'],
  'fuentes': 'Situación ficticia con fines didácticos. Marco teórico: RAE y ASALE (2010); Cassany (1995).',
 },

 'guia': {
  'titulo': 'Taller integral de redacción',
  'minProduccion': 90,
  'activacion': {
   'titulo': 'tu texto, de principio a fin',
   'etiqueta': 'Integración · Unidad III',
   'html': '<p>Cada texto que redactas pasa por un proceso: planificar, organizar, escribir y revisar. En esta semana unirás todo lo aprendido en una sola [[revisión por capas|Revisión en la que cada lectura del texto se concentra en un aspecto distinto.]].</p>'
           '<p>Practica con el borrador de Rosa y luego redacta tu texto funcional.</p>',
  },
  'diag': {
   'items': [
    {'t': 'Conviene revisar un texto una sola vez.', 'v': 'F', 'e': 'Es mejor revisar por capas.'},
    {'t': 'Tras «Querido vecino» corresponde escribir dos puntos.', 'v': 'V', 'e': 'En el saludo formal.'},
    {'t': '«Despues» lleva tilde.', 'v': 'V', 'e': 'Es aguda terminada en s: después.'},
    {'t': 'La firma no necesita coma antes del nombre.', 'v': 'F', 'e': 'Se escribe «Atentamente, Rosa».'}],
   'pregunta': 'Antes de estudiar: ¿qué parte de la revisión te cuesta más?'},
  'modulos': [
   {'tipo': 'tabla', 'titulo': 'Lista de revisión de la unidad', 'intro': 'Filtra por capa.',
    'cols': ['Capa', 'Qué reviso', 'Pregunta', 'Ejemplo'], 'filtroCol': 0,
    'filas': [
     ['1. Sentido', 'Orden y coherencia', '¿Las ideas siguen un orden lógico?', 'Saludo, petición, razón, despedida'],
     ['2. Enlaces', 'Cohesión y concordancia', '¿Uso conectores y coinciden género y número?', 'por eso, además'],
     ['3. Puntuación', 'Signos', '¿Hay dos puntos tras el saludo y comas en la firma?', 'Querido vecino:'],
     ['4. Grafías', 'B, V, G, J, H, C, Z, S…', '¿Escribí cada palabra con su regla?', 'hacer, viaje, hielo'],
     ['4. Tildes', 'Agudas, graves, esdrújulas', '¿Apliqué las reglas?', 'después, agradecería'],
     ['4. Tildes', 'Diacríticas y enfáticas', '¿Distingo tú/tu, sé/se, qué/que?', 'No sé qué quieres']]},
   {'tipo': 'tarjetas', 'titulo': 'Cuatro capas', 'intro': 'Toca cada tarjeta.',
    'cards': [
     {'n': 'Sentido', 'ico': '🧠', 'html': '<p>Orden de ideas, coherencia y claridad.</p>'},
     {'n': 'Enlaces', 'ico': '🔗', 'html': '<p>Conectores y concordancia de género y número.</p>'},
     {'n': 'Puntuación', 'ico': '✒️', 'html': '<p>Punto, coma, dos puntos, signos de entonación y auxiliares.</p>'},
     {'n': 'Grafías y tildes', 'ico': '🔤', 'html': '<p>Reglas de letras, agudas, graves, esdrújulas, hiatos y diacríticas.</p>'}]},
   {'tipo': 'lectura', 'titulo': 'El borrador de Rosa',
    'html': '<p><i>«%s»</i></p><p>Revísalo por capas y escribe tu versión final.</p>' % BORRADOR},
   {'tipo': 'acordeon', 'titulo': 'Cómo entregar tu proyecto', 'intro': 'Abre cada parte.',
    'items': [
     {'t': 'Esquema de planificación', 'html': '<p>Intención, lector, tono y estructura de tu texto.</p>'},
     {'t': 'Borrador y revisión', 'html': '<p>Tu primer borrador y la lista de revisión marcada.</p>'},
     {'t': 'Versión final', 'html': '<p>Texto funcional sin errores de puntuación, grafías ni tildes.</p>'}]},
  ],
  'glosario': [
   ['Texto funcional', 'Texto con un propósito práctico: carta, solicitud, aviso.'],
   ['Revisión por capas', 'Lecturas sucesivas, cada una enfocada en un aspecto.'],
   ['Cohesión', 'Enlace entre las partes de un texto.'],
   ['Coherencia', 'Unidad de sentido de un texto.'],
   ['Puntuación', 'Signos que organizan la lectura.'],
   ['Grafía', 'Manera de escribir una letra.'],
   ['Tilde', 'Acento escrito.']],
  'pausa': 'elige un texto que escribiste esta semana y marca en él una cosa por cada capa de revisión.',
  'practicaA': {'titulo': 'Actividad A · Revisión del borrador', 'intro': 'Elige la corrección adecuada.', 'tipo': 'op',
   'items': [
    {'c': '«Querido vecino.» en el saludo debe escribirse…', 'o': ['Querido vecino,', 'Querido vecino:', 'Querido vecino;', 'Querido vecino…'], 'k': 1, 'e': 'En un saludo formal se escriben dos puntos.'},
    {'c': '«despues» debe escribirse…', 'o': ['despúes', 'después', 'desples', 'despues'], 'k': 1, 'e': 'Aguda terminada en s lleva tilde.'},
    {'c': '«Atentamente Rosa» debe corregirse a…', 'o': ['Atentamente, Rosa', 'Atentamente. Rosa', 'Atentamente: Rosa', 'Atentamente; Rosa'], 'k': 0, 'e': 'Coma tras la despedida.'},
    {'c': '¿Qué conector enlaza bien «necesita descansar» con «le agradecería su colaboración»?', 'o': ['por eso', 'sin embargo', 'aunque', 'ni'], 'k': 0, 'e': 'Expresa consecuencia.'},
    {'c': '«agradeceria» necesita…', 'o': ['tilde: agradecería', 'v en lugar de c', 'h inicial', 'ninguna corrección'], 'k': 0, 'e': 'Es una palabra grave con hiato: agra-de-ce-rí-a.'},
    {'c': 'La capa de revisión que se concentra en conectores y concordancia es la…', 'o': ['segunda: enlaces', 'primera: sentido', 'tercera: puntuación', 'cuarta: grafías'], 'k': 0, 'e': 'Enlaces y concordancia.'}]},
  'practicaB': {'titulo': 'Actividad B · ¿En qué capa corrijo?', 'intro': 'Clasifica cada corrección en la capa de revisión a la que pertenece.', 'tipo': 'clasif',
   'categorias': ['Sentido y enlaces', 'Puntuación', 'Grafías y tildes'],
   'items': [
    {'t': 'Añadir «por eso» para unir dos ideas', 'k': 'Sentido y enlaces', 'e': 'Es un enlace.'},
    {'t': 'Poner dos puntos tras el saludo', 'k': 'Puntuación', 'e': 'Es un signo.'},
    {'t': 'Escribir «después» con tilde', 'k': 'Grafías y tildes', 'e': 'Aplica la regla de la tilde.'},
    {'t': 'Corregir «las guías nuevo» por «las guías nuevas»', 'k': 'Sentido y enlaces', 'e': 'Concordancia.'},
    {'t': 'Escribir «hacer» con h', 'k': 'Grafías y tildes', 'e': 'Grafía.'},
    {'t': 'Poner coma tras «Atentamente»', 'k': 'Puntuación', 'e': 'Es un signo.'},
    {'t': 'Reordenar las ideas del texto', 'k': 'Sentido y enlaces', 'e': 'Orden y coherencia.'},
    {'t': 'Distinguir «sé» de «se»', 'k': 'Grafías y tildes', 'e': 'Tilde diacrítica.'}]},
  'produccion': [
   'Versión revisada: reescribe el borrador de Rosa con todas las correcciones y marca cada una con la capa a la que pertenece.',
   'Texto funcional: redacta una carta, solicitud o aviso de 8 a 10 líneas siguiendo las cuatro etapas. Adjunta tu esquema de planificación.',
   'Lista de revisión: marca en tu texto una corrección por cada capa y explica la regla aplicada.'],
  'foro': {'intro': 'En el foro <b>Mi lista de revisión</b> compartirás una corrección. Prepara aquí tu borrador:', 'pasos': ['Escribe la frase con error.', 'Escribe la corrección y la capa.', 'Explica la regla.', 'Escribe al menos tres líneas.']},
  'metas': ['Aplico las cuatro etapas de redacción.', 'Reviso por capas.', 'Uso puntuación, grafías y tildes.', 'Entrego un texto funcional sin errores.'],
 },

 'foro': {'titulo': 'Mi lista de revisión',
  'pregunta': 'Comparte una corrección que hiciste en tu texto, la capa de revisión a la que pertenece y la regla que aplicaste.',
  'pasos': ['Escribe la frase con error.', 'Escribe la corrección y su capa.', 'Explica la regla aplicada.'],
  'extension': 'Tu aporte debe tener al menos 3 líneas.',
  'despues': 'revisa la corrección de un compañero y sugiere una mejora.'},

 'evidencia': {'titulo': 'Evidencia Semana 27', 'puntos': 10, 'tipo': 'Texto funcional revisado',
  'producto': 'el texto funcional revisado en PDF con tu esquema, la versión revisada del borrador de Rosa y tu lista de revisión marcada.',
  'rubrica': [['Texto funcional completo siguiendo las cuatro etapas', '4 pts', '2-3 pts', '0-1 pts'], ['Puntuación, grafías y tildes correctas', '3 pts', '2 pts', '0-1 pts'], ['Lista de revisión marcada y explicada', '2 pts', '1 pt', '0 pts'], ['Prácticas resueltas', '1 pt', '0.5 pts', '0 pts']]},

 'quiz': {'nombre': 'Evaluación Unidad III · Prueba normativa', 'puntos': 20,
  'nota': '20 preguntas, 1 punto cada una, un solo intento. Vale 20 puntos (valor provisional).',
  'preguntas': [
   mc('¿Cuál es la primera etapa del proceso de redacción?', 'Planificación', 'Correcto.', [('Revisión', 'Es la última etapa.'), ('Escritura', 'Es la tercera etapa.')], 0),
   mc('Elegir el tono, el lector y la intención ocurre en la…', 'planificación', 'Correcto.', [('revisión', 'La revisión corrige el texto.'), ('escritura', 'La escritura redacta el borrador.')], 1),
   mc('La coherencia de un texto se refiere a que…', 'las ideas tienen sentido y orden', 'Correcto.', [('las palabras estén en negrita', 'No tiene que ver con el formato.'), ('todas las oraciones sean largas', 'No depende de la longitud.')], 2),
   mc('Elige la frase con concordancia correcta:', 'Las guías nuevas', 'Correcto.', [('Las guías nuevo', 'El adjetivo no concuerda.'), ('Los guías nuevas', 'El artículo no concuerda.')], 0),
   mc('Elige la frase bien puntuada:', 'Ana, ven aquí.', 'Correcto: el vocativo va con coma.', [('Ana ven, aquí.', 'La coma está mal ubicada.'), ('Ana; ven aquí.', 'No corresponde punto y coma.')], 1),
   mc('Tras el saludo de una carta formal se escribe…', 'dos puntos', 'Correcto.', [('punto y coma', 'No corresponde.'), ('puntos suspensivos', 'No corresponde.')], 2),
   mc('Los signos de interrogación y exclamación en español…', 'se escriben en pareja', 'Correcto: se abren y se cierran.', [('solo se escriben al final', 'En español se abren también.'), ('no se usan', 'Sí se usan.')], 0),
   mc('En un diálogo, la raya (—) sirve para…', 'marcar la intervención de cada hablante', 'Correcto.', [('separar sílabas', 'Eso lo hace el guion.'), ('agrupar elementos', 'Eso lo hacen las llaves.')], 1),
   mc('Se escribe con b la terminación del pretérito imperfecto…', '-aba (cantaba)', 'Correcto.', [('-ava (cantava)', 'No se escribe con v.'), ('-abba', 'No existe.')], 2),
   mc('¿Cuál está bien escrita?', 'Viaje', 'Correcto: terminación -aje.', [('Biaje', 'Se escribe con v.'), ('Viage', 'Termina en -aje.')], 0),
   mc('¿Cuál está bien escrita?', 'Hueso', 'Correcto: hue- con hache.', [('Ueso', 'Falta la hache.'), ('Jueso', 'No lleva jota.')], 0),
   mc('El plural de «luz» es…', 'luces', 'Correcto: la z cambia a c.', [('luzes', 'La z cambia a c.'), ('lúces', 'No lleva tilde.')], 1),
   mc('Entre vocales, el sonido fuerte de la r se escribe…', 'rr', 'Correcto: perro.', [('r', 'Entre vocales suena suave.'), ('rrr', 'No existe.')], 2),
   mc('«Árbol» lleva tilde porque es una palabra…', 'grave que no termina en n, s ni vocal', 'Correcto.', [('aguda terminada en vocal', 'No es aguda.'), ('esdrújula', 'No es esdrújula.')], 0),
   mc('Las palabras esdrújulas…', 'siempre llevan tilde', 'Correcto.', [('nunca llevan tilde', 'Siempre la llevan.'), ('solo la llevan si terminan en n', 'Siempre la llevan.')], 0),
   mc('¿Cuál es un hiato con tilde?', 'día', 'Correcto: dí-a.', [('cielo', 'Es un diptongo.'), ('aire', 'Es un diptongo.')], 1),
   mc('En «Yo ___ la respuesta», la palabra correcta es…', 'sé', 'Correcto: verbo saber.', [('se', 'Es pronombre.'), ('sè', 'No existe.')], 2),
   mc('En «¿___ vienes?», la forma correcta es…', 'Cuándo', 'Correcto: interrogativo con tilde.', [('Cuando', 'Sin tilde no es interrogativo.'), ('Cuandó', 'La tilde no va ahí.')], 0),
   vf('La revisión de un texto solo consiste en corregir la ortografía.', False, 'Correcto: también se revisan el sentido y los enlaces.', 'Incorrecto: la revisión incluye sentido, enlaces, puntuación, grafías y tildes.'),
   vf('Los verbos terminados en -ger y -gir se escriben con ge, con excepciones como tejer y crujir.', True, 'Correcto.', 'Incorrecto: la regla es correcta.'),
  ]},
}
