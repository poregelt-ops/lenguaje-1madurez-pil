UNIDAD1 = 'Comunicación oral, argumentación y semiología'
COMP1 = 'Argumenta sus puntos de vista en una discusión o diálogo guiado.'
IND13 = 'Participa en entrevistas y técnicas grupales, con orden, respeto y claridad en la expresión de sus ideas.'

SEMANA = {
 'num': '06', 'unidad': 'I',
 'unidadNombre': UNIDAD1,
 'indicadorCorto': 'Indicador 1.3',
 'competencia': {'n': 'Competencia 1 · CNB', 't': COMP1},
 'indicador': {'n': 'Indicador de logro 1.3', 't': IND13},
 'seccion': {
   'unidadCorta': 'Comunicación oral',
   'titulo': 'La entrevista y las técnicas grupales',
   'sub': 'Preguntar bien es tan importante como responder bien. Aprende a preparar una entrevista y a participar en un panel, un foro, una mesa redonda o un simposio.',
   'contenidos': 'Competencia 1 · Indicador 1.3. La entrevista: tipos, preparación, desarrollo y cierre. Preguntas abiertas y cerradas. Técnicas grupales: panel, foro, mesa redonda y simposio. Roles: moderador, expositor y participante.',
   'sincronica': 'Sesión en vivo: simulacro de entrevista en parejas y organización de una mesa redonda.',
   'evaluacion': 'Guion de entrevista en PDF (guía interactiva) con lista de cotejo. Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Entrevistas y técnicas grupales',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 6 · Cápsula audiovisual', 'sub': 'La entrevista y las técnicas grupales',
    'l1': 'Preguntar', 'l2': 'y conversar en grupo', 'tag': 'Entrevista, panel, foro, mesa redonda y simposio', 'emo': '🎙️', 'bolas': 7,
    'voz': 'Una buena entrevista no es un interrogatorio, y una buena reunión no es un grito colectivo. Hoy aprenderás a preparar una entrevista y a participar en las técnicas grupales con orden y respeto.'},
   {'tipo': 'tarjetas', 'titulo': 'Las tres fases de una entrevista', 'sub': 'Antes, durante y después.',
    'cards': [['📝', 'Preparación', 'Objetivo, persona', 'y preguntas'], ['🎙️', 'Desarrollo', 'Saludo, preguntas', 'y escucha activa'], ['🤝', 'Cierre', 'Agradecer y', 'confirmar datos']],
    'voz': 'La entrevista tiene tres fases. En la preparación se define el objetivo, se investiga a la persona y se redactan las preguntas. En el desarrollo se saluda, se pregunta y se escucha con atención. Y en el cierre se agradece y se confirman los datos importantes.'},
   {'tipo': 'comparar', 'titulo': 'Dos tipos de preguntas', 'sub': 'Cada una sirve para algo distinto.',
    'izq': {'emo': '🔒', 't': 'Preguntas cerradas', 'items': ['Se responden con sí, no o un dato', 'Sirven para confirmar', 'Ej.: ¿Vive usted aquí?']}, 'der': {'emo': '🔓', 't': 'Preguntas abiertas', 'items': ['Invitan a explicar y contar', 'Sirven para profundizar', 'Ej.: ¿Cómo cambió el barrio?']}, 'vs': 'VS',
    'voz': 'Las preguntas cerradas se responden con sí, no o un dato, por ejemplo, ¿vive usted aquí? Las preguntas abiertas invitan a explicar, por ejemplo, ¿cómo cambió el barrio en estos años? Una buena entrevista combina ambas, con más preguntas abiertas.'},
   {'tipo': 'tarjetas', 'titulo': 'Cuatro técnicas grupales', 'sub': 'Para dialogar con orden.',
    'cards': [['🪑', 'Panel', 'Expertos dialogan', 'ante el público'], ['🗣️', 'Foro', 'El público opina', 'tras una exposición'], ['🔵', 'Mesa redonda', 'Posturas distintas', 'con un moderador'], ['🎓', 'Simposio', 'Exposiciones breves', 'sobre un tema']],
    'voz': 'El panel reúne a personas expertas que dialogan frente al público. El foro abre la palabra al público después de una exposición. La mesa redonda enfrenta posturas distintas con un moderador. Y en el simposio, varias personas exponen aspectos de un tema, en forma breve y ordenada.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · El moderador decide quién tiene razón', 'sub': 'Su papel es otro.', 'emo': '⏱️',
    'mito': ['El moderador decide', 'quién tiene la razón.'],
    'evid': [['⏱️', 'Reparte la palabra', 'y controla el tiempo.'], ['⚖️', 'Se mantiene neutral', 'y cuida el respeto.']],
    'voz': 'Un mito común es creer que el moderador decide quién tiene la razón. Falso. El moderador reparte la palabra, controla el tiempo, se mantiene neutral y cuida que haya respeto.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora te toca preguntar.',
    'ruta': [['📄', 'Lectura: la entrevista de doña Rosa'], ['💻', 'Guía: tu guion de entrevista'], ['💬', 'Foro: cómo organizar una mesa redonda']],
    'frase': 'Quien pregunta bien, aprende más', 'emo': '🎙️',
    'voz': 'Esta semana leerás una entrevista modelo, prepararás tu propio guion y comentarás en el foro cómo organizarías una mesa redonda. Quien pregunta bien, aprende más.'},
  ],
  'fuentes': 'Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1; Cassany, D., Luna, M. y Sanz, G. (1994). Enseñar lengua. Graó.',
 },

 'caso': {
  'titulo': 'La entrevista de doña Rosa',
  'sub': 'Una lectura para planificar una entrevista y distinguir las técnicas grupales',
  'gancho': 'Karina debe entrevistar a una vecina para un trabajo de su curso. Veamos cómo prepara su entrevista y qué técnicas grupales se usan en su comunidad. (Situación ficticia con fines didácticos.)',
  'bloques': [
   ['El encargo', '<p>Karina estudia por madurez y trabaja en una tienda. Para su curso debe entrevistar a una persona mayor de su comunidad sobre cómo ha cambiado el barrio. Elige a doña Rosa, vecina de toda la vida, que conoce la historia del lugar.</p><p>Karina sabe que una entrevista no se improvisa. Dedica una tarde a prepararla.</p>'],
   ['Preparación', '<p>Primero define el <b>objetivo</b>: conocer cómo ha cambiado la vida del barrio en cuarenta años. Luego investiga un poco: pregunta a su mamá quién es doña Rosa y qué hizo en la comunidad. Después redacta las preguntas en orden: primero las más fáciles y generales, luego las más profundas, y deja las más delicadas para el final. También pide permiso para grabar y acuerda día, hora y lugar.</p>'],
   ['Preguntas abiertas y cerradas', '<p>Las <b>preguntas cerradas</b> se responden con un sí, un no o un dato breve: «¿Nació usted aquí?». Sirven para confirmar información. Las <b>preguntas abiertas</b> invitan a explicar: «¿Cómo era el barrio cuando usted llegó?». Karina prepara de ambas, pero con más abiertas, porque quiere que doña Rosa cuente su historia.</p>'],
   ['Desarrollo y cierre', '<p>El día de la entrevista, Karina saluda, explica el propósito, agradece el tiempo y empieza. Escucha con atención, no interrumpe y hace preguntas de seguimiento: «Dice usted que antes había un río. ¿Qué pasó con él?». Al terminar, agradece, resume lo más importante y pregunta si puede citar sus palabras. Después revisa sus notas y escribe un resumen.</p>'],
  ],
  'bloques2': [
   ['Técnicas grupales', '<p>Las técnicas grupales organizan el diálogo entre varias personas. El <b>panel</b> reúne a expertos que conversan sobre un tema ante el público. El <b>foro</b> abre la palabra al público después de una exposición. La <b>mesa redonda</b> reúne personas con posturas distintas que discuten con un moderador. El <b>simposio</b> consiste en exposiciones breves de varias personas sobre aspectos de un mismo tema.</p>'],
   ['Los roles', '<p>En una técnica grupal hay roles. El <b>moderador</b> presenta el tema, reparte la palabra, controla el tiempo y mantiene el respeto, sin decidir quién tiene razón. Los <b>expositores</b> presentan sus ideas con orden y claridad. Los <b>participantes</b> escuchan, piden la palabra y respetan los turnos.</p>'],
   ['Un ejemplo en la comunidad', '<p>La comunidad de Karina organiza una mesa redonda sobre el uso del agua. Participan una maestra, un agricultor y una promotora de salud. La moderadora presenta el tema, da tres minutos a cada uno, y luego abre un turno de preguntas. Al final resume los puntos de acuerdo.</p>'],
   ['Por qué importa en tu vida', '<p>Entrevistar sirve para trabajos, reportajes, selección de personal y para conocer mejor a los demás. Las técnicas grupales sirven para reuniones, asambleas y juntas de vecinos. Hablar con orden, respeto y claridad mejora cualquier conversación.</p>'],
  ],
  'linea': [['Antes', 'Objetivo, investigación y preguntas'], ['Durante', 'Saludo, preguntas y escucha activa'], ['Después', 'Agradecimiento y resumen'], ['En grupo', 'Mesa redonda con moderador']],
  'preguntas': [
   'Explica la diferencia entre preguntas abiertas y cerradas con un ejemplo de la lectura.',
   '¿Qué hizo Karina en la preparación antes de la entrevista?',
   '¿Qué papel cumple el moderador en una mesa redonda?',
   'Redacta cinco preguntas, con al menos tres abiertas, para entrevistar a una persona de tu comunidad.'],
  'fuentes': 'Situación ficticia elaborada con fines didácticos; cualquier parecido con personas reales es coincidencia. Marco: Currículo Nacional Base, Comunicación y Lenguaje L1.',
 },

 'guia': {
  'titulo': 'Tu guion de entrevista',
  'minProduccion': 60,
  'activacion': {
   'titulo': 'preguntar también se aprende',
   'etiqueta': 'Saberes previos · comunidad',
   'html': '<p>Seguro has estado en una conversación en la que alguien responde «sí» o «no» a todo, y la plática se acaba. Eso pasa cuando las preguntas son cerradas. Una buena [[entrevista|Conversación planificada en la que una persona pregunta y otra responde, con un propósito definido.]] se prepara, tiene un propósito y combina preguntas que hacen hablar a la otra persona.</p>'
           '<p>Hoy prepararás un guion de entrevista y conocerás las técnicas grupales más usadas en la comunidad y en el trabajo.</p>',
  },
  'diag': {
   'items': [
    {'t': 'Una pregunta abierta puede responderse con un sí o un no.', 'v': 'F', 'e': 'Las abiertas invitan a explicar.'},
    {'t': 'La entrevista tiene fases de preparación, desarrollo y cierre.', 'v': 'V', 'e': 'Cada fase tiene tareas distintas.'},
    {'t': 'El moderador de una mesa redonda reparte la palabra.', 'v': 'V', 'e': 'Y controla el tiempo y el respeto.'},
    {'t': 'En una entrevista conviene interrumpir para demostrar interés.', 'v': 'F', 'e': 'Se escucha con atención y se hacen preguntas de seguimiento.'}],
   'pregunta': 'Antes de estudiar: ¿a quién te gustaría entrevistar de tu comunidad y por qué?'},
  'modulos': [
   {'tipo': 'linea', 'titulo': 'Las fases de la entrevista', 'intro': 'Recorre cada fase para ver qué debes hacer.',
    'eventos': [
     {'f': 'Fase 1', 't': 'Preparación', 'html': 'Define el objetivo, investiga a la persona, redacta las preguntas y pide permiso para grabar.'},
     {'f': 'Fase 2', 't': 'Desarrollo', 'html': 'Saluda, explica el propósito, pregunta, escucha con atención y haz preguntas de seguimiento.'},
     {'f': 'Fase 3', 't': 'Cierre', 'html': 'Agradece, resume lo importante y confirma si puedes citar sus palabras.'},
     {'f': 'Fase 4', 't': 'Después', 'html': 'Revisa tus notas y redacta un resumen con las ideas principales.'}]},
   {'tipo': 'tarjetas', 'titulo': 'Cuatro técnicas grupales', 'intro': 'Toca cada tarjeta para girarla y ver cómo funciona.',
    'cards': [
     {'n': 'Panel', 'ico': '🪑', 'html': '<p>Personas expertas conversan sobre un tema ante el público.</p><p><i>Ejemplo: tres docentes dialogan sobre el uso del celular en clase.</i></p>'},
     {'n': 'Foro', 'ico': '🗣️', 'html': '<p>El público opina o pregunta después de una exposición.</p><p><i>Ejemplo: tras una charla de salud, los vecinos hacen preguntas.</i></p>'},
     {'n': 'Mesa redonda', 'ico': '🔵', 'html': '<p>Personas con posturas distintas discuten un tema con un moderador.</p><p><i>Ejemplo: debate sobre el uso del agua.</i></p>'},
     {'n': 'Simposio', 'ico': '🎓', 'html': '<p>Varias personas exponen, de forma breve, aspectos de un mismo tema.</p><p><i>Ejemplo: cuatro estudiantes exponen sobre la historia del barrio.</i></p>'}]},
   {'tipo': 'tabla', 'titulo': 'Preguntas abiertas y cerradas', 'intro': 'Compara y filtra.',
    'cols': ['Tipo', 'Característica', 'Ejemplo', 'Cuándo usarla'], 'filtroCol': 0,
    'filas': [
     ['Cerrada', 'Se responde con sí, no o un dato', '¿Nació usted aquí?', 'Para confirmar datos'],
     ['Cerrada', 'Respuesta breve', '¿Cuántos años tiene?', 'Para precisar'],
     ['Abierta', 'Invita a explicar', '¿Cómo era el barrio cuando llegó?', 'Para conocer experiencias'],
     ['Abierta', 'Pide una opinión', '¿Qué opina del cambio?', 'Para profundizar'],
     ['Seguimiento', 'Surge de lo que dijo la persona', 'Dice que había un río. ¿Qué pasó con él?', 'Para ampliar una idea'],
     ['Seguimiento', 'Pide un ejemplo', '¿Puede darme un ejemplo?', 'Para aclarar']]},
   {'tipo': 'acordeon', 'titulo': 'Roles en una técnica grupal', 'intro': 'Abre cada rol y revisa sus responsabilidades.',
    'items': [
     {'t': 'Moderador', 'html': '<p>Presenta el tema, reparte la palabra, controla el tiempo y mantiene el respeto. No decide quién tiene razón.</p>'},
     {'t': 'Expositor', 'html': '<p>Presenta sus ideas con orden y claridad, dentro del tiempo asignado.</p>'},
     {'t': 'Participante o público', 'html': '<p>Escucha, pide la palabra y respeta los turnos. Puede preguntar o aportar al final.</p>'}]},
  ],
  'glosario': [
   ['Entrevista', 'Conversación planificada con un propósito, en la que una persona pregunta y otra responde.'],
   ['Pregunta abierta', 'Pregunta que invita a explicar con las propias palabras.'],
   ['Pregunta cerrada', 'Pregunta que se responde con sí, no o un dato.'],
   ['Panel', 'Técnica en la que personas expertas conversan ante el público.'],
   ['Foro', 'Técnica en la que el público opina tras una exposición.'],
   ['Mesa redonda', 'Técnica en la que personas con posturas distintas discuten con un moderador.'],
   ['Simposio', 'Técnica de exposiciones breves de varias personas sobre un mismo tema.']],
  'pausa': 'piensa en una persona de tu comunidad cuya historia valga la pena contar. ¿Cuál sería tu primera pregunta abierta?',
  'practicaA': {'titulo': 'Actividad A · Entrevista y técnicas grupales', 'intro': 'Lee cada situación y elige la respuesta correcta.', 'tipo': 'op',
   'items': [
    {'c': '«¿Cómo era el barrio cuando usted llegó?» es una pregunta…', 'o': ['cerrada', 'abierta', 'retórica', 'de cierre'], 'k': 1, 'e': 'Invita a explicar.'},
    {'c': '«¿Nació usted aquí?» es una pregunta…', 'o': ['abierta', 'cerrada', 'de seguimiento', 'de opinión'], 'k': 1, 'e': 'Se responde con sí o no.'},
    {'c': 'Agradecer y confirmar si se pueden citar las palabras de la persona corresponde a la fase de…', 'o': ['preparación', 'desarrollo', 'cierre', 'investigación'], 'k': 2, 'e': 'Es parte del cierre.'},
    {'c': 'Tres docentes conversan sobre un tema ante el público. Es un…', 'o': ['panel', 'foro', 'simposio', 'monólogo'], 'k': 0, 'e': 'Personas expertas dialogan ante el público.'},
    {'c': 'Después de una charla, el público hace preguntas y opina. Es un…', 'o': ['panel', 'simposio', 'foro', 'debate'], 'k': 2, 'e': 'El foro abre la palabra al público.'},
    {'c': '¿Cuál es una tarea del moderador?', 'o': ['Decidir quién gana', 'Controlar el tiempo y repartir la palabra', 'Opinar más que todos', 'Interrumpir a los expositores'], 'k': 1, 'e': 'Reparte la palabra y controla el tiempo.'}]},
  'practicaB': {'titulo': 'Actividad B · Clasifica las preguntas', 'intro': 'Clasifica cada pregunta como abierta, cerrada o de seguimiento.', 'tipo': 'clasif',
   'categorias': ['Abierta', 'Cerrada', 'Seguimiento'],
   'items': [
    {'t': '¿Cuántos años lleva viviendo aquí?', 'k': 'Cerrada', 'e': 'Pide un dato.'},
    {'t': '¿Cómo recuerda las fiestas de su infancia?', 'k': 'Abierta', 'e': 'Invita a explicar.'},
    {'t': 'Usted mencionó una escuela. ¿Qué pasó con ella?', 'k': 'Seguimiento', 'e': 'Surge de lo que dijo la persona.'},
    {'t': '¿Trabajó siempre en el mercado?', 'k': 'Cerrada', 'e': 'Se responde con sí o no.'},
    {'t': '¿Qué cambió más en estos años y por qué?', 'k': 'Abierta', 'e': 'Pide explicar y opinar.'},
    {'t': '¿Puede darme un ejemplo de eso que dice?', 'k': 'Seguimiento', 'e': 'Amplía una idea ya dicha.'},
    {'t': '¿Vive usted en la colonia?', 'k': 'Cerrada', 'e': 'Respuesta de sí o no.'}]},
  'produccion': [
   'Guion de entrevista: escribe el propósito, la persona a entrevistar y cómo la contactarás.',
   'Redacta diez preguntas: al menos cinco abiertas, dos cerradas y dos de seguimiento posibles, en orden.',
   'Escribe el saludo inicial y el cierre de tu entrevista.',
   'Elige una técnica grupal (panel, foro, mesa redonda o simposio) y explica en tres líneas cómo la organizarías.'],
  'foro': {'intro': 'En el foro <b>Cómo organizaría una mesa redonda</b> compartirás tu plan. Prepara aquí tu borrador:', 'pasos': ['Elige un tema de tu comunidad.', 'Indica quiénes participarían y qué papel tendría el moderador.', 'Describe el orden de la mesa.', 'Escribe al menos cuatro líneas.']},
  'metas': ['Preparo una entrevista con propósito.', 'Distingo preguntas abiertas y cerradas.', 'Reconozco cuatro técnicas grupales.', 'Describo el papel del moderador.'],
 },

 'foro': {'titulo': 'Cómo organizaría una mesa redonda',
  'pregunta': '¿Qué tema de tu comunidad discutirías en una mesa redonda, quiénes participarían y cómo organizarías el diálogo para que haya respeto?',
  'pasos': ['Indica el tema y por qué es importante.', 'Propón tres participantes con posturas distintas y el papel del moderador.', 'Describe el orden y el tiempo de cada intervención.'],
  'extension': 'Tu respuesta debe tener al menos 4 líneas.',
  'despues': 'comenta el plan de un compañero y sugiere una pregunta para el público.'},

 'evidencia': {'titulo': 'Evidencia Semana 6', 'puntos': 10, 'tipo': 'Actividad práctica 4',
  'producto': 'el guion de entrevista (propósito, diez preguntas, saludo y cierre) y la elección de una técnica grupal.',
  'rubrica': [['Propósito claro y diez preguntas en orden', '4 pts', '2-3 pts', '0-1 pts'], ['Variedad de preguntas abiertas, cerradas y de seguimiento', '3 pts', '2 pts', '0-1 pts'], ['Saludo, cierre y técnica grupal explicada', '2 pts', '1 pt', '0 pts'], ['Redacción propia y respetuosa', '1 pt', '0.5 pts', '0 pts']]},
}
