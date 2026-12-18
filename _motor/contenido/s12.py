UNIDAD2 = 'Estrategias lectoras y literatura hispanoamericana'
COMP3 = 'Desarrolla habilidades lectoras para comprender textos funcionales o literarios.'
IND32 = 'Utiliza las habilidades lectoras apropiadas para comprender textos de diversa índole y dificultad.'

AVISO = ('La cooperativa «El Esfuerzo» informa que, a partir del primero de marzo, la tienda comunitaria cerrará los domingos. '
         'La junta directiva explicó que varios socios que atendían ese día renunciaron a sus turnos por motivos de estudio y de trabajo. '
         'Aun así, aseguró que el cierre es temporal y que se reunirá cada mes para evaluar la situación. '
         'Algunos vecinos opinaron que el cierre afectará a las familias que solo pueden comprar los domingos.')

SEMANA = {
 'num': '12', 'unidad': 'II',
 'unidadNombre': UNIDAD2,
 'indicadorCorto': 'Indicador 3.2',
 'competencia': {'n': 'Competencia 3 · CNB', 't': COMP3},
 'indicador': {'n': 'Indicador de logro 3.2', 't': IND32},
 'seccion': {
   'unidadCorta': 'Comprensión lectora',
   'titulo': 'Niveles de comprensión lectora',
   'sub': 'Entender un texto no es solo repetir lo que dice. Aprende a leer lo que está escrito, lo que se opina y lo que se puede inferir y proponer.',
   'contenidos': 'Competencia 3 · Indicador 3.2. Niveles de comprensión lectora: literal e interpretativo, argumentativo e inferencial-propositivo. Preguntas inferenciales e hipótesis. Lectura crítica.',
   'sincronica': 'Sesión en vivo: análisis grupal de un texto con preguntas de los tres niveles.',
   'evaluacion': 'Guía interactiva exportada a PDF con el análisis multinivel de un texto (rúbrica analítica). Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Los niveles de la lectura crítica',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 12 · Cápsula audiovisual', 'sub': 'Niveles de comprensión lectora',
    'l1': 'Leer entre', 'l2': 'y más allá de las líneas', 'tag': 'Literal, argumentativo e inferencial', 'emo': '🪜', 'bolas': 7,
    'voz': 'Dos personas leen el mismo aviso. Una repite lo que dice. La otra entiende lo que significa, opina y propone qué hacer. La diferencia son los niveles de comprensión.'},
   {'tipo': 'tarjetas', 'titulo': 'Tres niveles de lectura', 'sub': 'Cada nivel pide más.',
    'cards': [['👀', 'Literal e interpretativo', 'Lo que dice y', 'lo que significa'], ['⚖️', 'Argumentativo', 'Opinar con razones', 'sobre lo leído'], ['💡', 'Inferencial y propositivo', 'Deducir lo no dicho', 'y proponer']],
    'voz': 'El primer nivel es literal e interpretativo: qué dice el texto y qué significa. El segundo es argumentativo: opinar con razones sobre lo leído. Y el tercero es inferencial y propositivo: deducir lo que el texto no dice y proponer soluciones o ideas nuevas.'},
   {'tipo': 'tarjetas', 'titulo': 'Preguntas para cada nivel', 'sub': 'Ejemplos con un aviso de cooperativa.',
    'cards': [['❓', '¿Quién, qué, cuándo?', 'Respuestas que están', 'escritas en el texto'], ['🗨️', '¿Estás de acuerdo?', 'Tu opinión con', 'razones'], ['🔮', '¿Qué pasaría si…?', 'Hipótesis a partir', 'de pistas']],
    'voz': 'Para el nivel literal preguntas quién, qué y cuándo. Para el argumentativo, estás de acuerdo y por qué. Y para el inferencial, qué pasaría si, formulando hipótesis a partir de las pistas del texto.'},
   {'tipo': 'comparar', 'titulo': 'Dato y deducción', 'sub': 'No es lo mismo.',
    'izq': {'emo': '📌', 't': 'Lo que el texto dice', 'items': ['Está escrito', 'Se puede subrayar', 'Es una respuesta literal']},
    'der': {'emo': '🧩', 't': 'Lo que el texto sugiere', 'items': ['No está escrito', 'Se deduce de pistas', 'Es una inferencia']}, 'vs': 'VS',
    'voz': 'Lo que el texto dice está escrito y se puede subrayar. Lo que el texto sugiere no está escrito: se deduce de pistas, y eso es una inferencia.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Comprender es repetir lo que dice el texto', 'sub': 'Es más que eso.', 'emo': '🧠',
    'mito': ['Entender un texto es', 'repetir lo que dice.'],
    'evid': [['🔍', 'Comprender incluye interpretar,', 'opinar y deducir.'], ['💡', 'La inferencia necesita', 'pistas del texto.']],
    'voz': 'Un mito común es creer que entender un texto es repetir lo que dice. Falso. Comprender incluye interpretar, opinar y deducir. Y una buena inferencia siempre se apoya en pistas del propio texto.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora, a analizar.',
    'ruta': [['📄', 'Lectura: los 3 niveles'], ['💻', 'Guía: preguntas multinivel'], ['🧾', 'Evidencia: análisis de un texto']],
    'frase': 'Lee lo escrito, opina y propone', 'emo': '🪜',
    'voz': 'Esta semana leerás un texto en tres niveles, resolverás preguntas inferenciales y formularás hipótesis en tu análisis. Lee lo escrito, opina y propone.'},
  ],
  'fuentes': 'Cassany, D. (2006). Tras las líneas. Anagrama; Solé, I. (1992). Estrategias de lectura. Graó; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'Los tres niveles de lectura crítica',
  'sub': 'Una lectura para analizar un aviso en tres niveles de comprensión',
  'gancho': 'Leerás un aviso ficticio de una cooperativa y lo analizarás en tres niveles. (Texto ficticio con fines didácticos.)',
  'bloques': [
   ['El texto', '<p><i>%s</i></p>' % AVISO],
   ['Nivel 1 · Literal e interpretativo', '<p>En el nivel <b>literal</b> localizas información escrita: ¿qué cooperativa informa? («El Esfuerzo»); ¿qué cambia? (la tienda cierra los domingos); ¿desde cuándo? (el primero de marzo); ¿por qué? (los socios que atendían ese día renunciaron a sus turnos). Son datos que puedes subrayar.</p><p>En el nivel <b>interpretativo</b> explicas el sentido con tus palabras: «temporal» significa que el cierre no será definitivo, y «evaluar la situación» quiere decir revisar cada mes si se puede reabrir.</p>'],
   ['Nivel 2 · Argumentativo', '<p>En este nivel valoras el texto y das tu opinión con razones. Por ejemplo: «Creo que el cierre es comprensible porque no hay quien atienda, pero la junta debería buscar voluntarios, ya que muchas familias dependen de la tienda». Aquí aplicas lo que aprendiste de tesis y premisas: tu opinión se apoya en razones que otros pueden revisar.</p><p>También puedes evaluar al texto: ¿informa con claridad? ¿incluye todas las perspectivas, o solo la de la junta?</p>'],
   ['Nivel 3 · Inferencial y propositivo', '<p>Aquí <b>deduces lo que el texto no dice</b>, apoyándote en pistas. El aviso menciona que los vecinos opinaron que el cierre afectará a quienes solo pueden comprar los domingos. De ahí se infiere que probablemente son personas que trabajan entre semana. También puedes formular una <b>hipótesis</b>: «si no aparecen voluntarios, el cierre podría hacerse permanente». Y luego <b>propones</b>: «se podría organizar turnos rotativos entre los vecinos o abrir los domingos solo por la mañana».</p>'],
  ],
  'bloques2': [
   ['Cómo formular una inferencia', '<p>Una buena inferencia sigue tres pasos: <b>1)</b> identifica una pista en el texto; <b>2)</b> relaciónala con lo que ya sabes; <b>3)</b> formula una conclusión probable usando «probablemente», «es posible que» o «se puede deducir». No es adivinar: debe apoyarse en datos del texto.</p>'],
   ['Cómo formular una hipótesis', '<p>La <b>hipótesis</b> es una explicación o predicción que se puede comprobar con más información. Se escribe con la forma «si… entonces…»: «si hay turnos rotativos, entonces la tienda podrá abrir los domingos». Se debe poder revisar y, si hace falta, cambiar.</p>'],
   ['La lectura crítica', '<p>La <b>lectura crítica</b> combina los tres niveles: entiende lo que dice, valora con argumentos y propone con creatividad. No se trata de criticar por criticar, sino de analizar con razones y buscar soluciones.</p>'],
   ['Por qué importa en tu vida', '<p>Leer en varios niveles te ayuda a entender avisos, contratos y noticias; a opinar con fundamento en tu comunidad; y a tomar decisiones informadas en el trabajo y en la vida diaria.</p>'],
  ],
  'linea': [['Nivel 1', 'Qué dice y qué significa'], ['Nivel 2', 'Qué opino y por qué'], ['Nivel 3', 'Qué se infiere y qué propongo'], ['Resultado', 'Lectura crítica']],
  'preguntas': [
   'Responde dos preguntas literales sobre el aviso y una interpretativa.',
   '¿Estás de acuerdo con la decisión de la junta? Responde con una tesis y dos razones.',
   'Formula una inferencia y una hipótesis a partir del aviso.',
   'Propón una solución para que la tienda abra los domingos, con una razón.'],
  'fuentes': 'Texto ficticio elaborado con fines didácticos. Marco teórico: Cassany (2006), Tras las líneas; Solé (1992), Estrategias de lectura.',
 },

 'guia': {
  'titulo': 'Análisis en tres niveles',
  'minProduccion': 60,
  'activacion': {
   'titulo': 'leer más allá de las líneas',
   'etiqueta': 'Saberes previos · comunidad',
   'html': '<p>Piensa en un aviso que viste en tu comunidad, en un anuncio de trabajo o en un mensaje de un grupo. Entender qué dice es solo el primer paso: también conviene saber qué significa, si estás de acuerdo y qué se puede deducir. Eso es leer en varios [[niveles de comprensión|Maneras de entender un texto: literal, interpretativa, argumentativa e inferencial.]].</p>'
           '<p>Hoy analizarás un aviso en tres niveles, resolverás preguntas inferenciales y formularás hipótesis.</p>',
  },
  'diag': {
   'items': [
    {'t': 'Una pregunta literal se responde con datos escritos en el texto.', 'v': 'V', 'e': 'Está en el texto y se puede subrayar.'},
    {'t': 'Una inferencia es lo mismo que adivinar sin pistas.', 'v': 'F', 'e': 'Debe apoyarse en pistas del texto.'},
    {'t': 'Dar tu opinión con razones corresponde al nivel argumentativo.', 'v': 'V', 'e': 'Opinas y justificas.'},
    {'t': 'Proponer una solución a partir de un texto es parte del nivel inferencial y propositivo.', 'v': 'V', 'e': 'Es el nivel más alto.'}],
   'pregunta': 'Antes de estudiar: ¿recuerdas algún texto que entendiste solo después de pensarlo mejor?'},
  'modulos': [
   {'tipo': 'lectura', 'titulo': 'El texto para analizar',
    'html': '<p><i>%s</i></p><p>Léelo dos veces: la primera para entender de qué trata y la segunda para analizarlo en los tres niveles.</p>' % AVISO},
   {'tipo': 'tarjetas', 'titulo': 'Los niveles y sus preguntas', 'intro': 'Toca cada tarjeta para ver qué se pregunta en cada nivel.',
    'cards': [
     {'n': 'Literal e interpretativo', 'ico': '👀', 'html': '<p>¿Qué dice? ¿Quién? ¿Cuándo? ¿Qué significa «temporal»?</p><p><i>Respuestas que están o se explican desde el texto.</i></p>'},
     {'n': 'Argumentativo', 'ico': '⚖️', 'html': '<p>¿Estás de acuerdo? ¿Por qué? ¿El texto es claro y justo?</p><p><i>Opinión con tesis y razones.</i></p>'},
     {'n': 'Inferencial y propositivo', 'ico': '💡', 'html': '<p>¿Qué se deduce? ¿Qué pasaría si…? ¿Qué propones?</p><p><i>Pistas, hipótesis y soluciones.</i></p>'}]},
   {'tipo': 'tabla', 'titulo': 'Cómo responder cada nivel', 'intro': 'Filtra por nivel.',
    'cols': ['Nivel', 'Pregunta tipo', 'Cómo responder', 'Ejemplo con el aviso'], 'filtroCol': 0,
    'filas': [
     ['Literal', '¿Desde cuándo cierra?', 'Busca el dato en el texto', 'Desde el primero de marzo'],
     ['Interpretativo', '¿Qué significa «temporal»?', 'Explica con tus palabras', 'Que no será definitivo'],
     ['Argumentativo', '¿Estás de acuerdo con el cierre?', 'Tesis y razones', 'Sí, porque no hay quien atienda; pero habría que buscar voluntarios'],
     ['Argumentativo', '¿El aviso incluye todas las voces?', 'Evalúa el texto', 'Solo cita a la junta y a algunos vecinos'],
     ['Inferencial', '¿Quiénes compran los domingos?', 'Usa pistas y conocimientos', 'Probablemente personas que trabajan entre semana'],
     ['Propositivo', '¿Qué propones?', 'Solución con razón', 'Turnos rotativos entre vecinos']]},
   {'tipo': 'acordeon', 'titulo': 'Cómo formular inferencias e hipótesis', 'intro': 'Abre cada paso.',
    'items': [
     {'t': 'Inferencia en tres pasos', 'html': '<p>1) Busca una pista. 2) Relaciónala con lo que sabes. 3) Escribe una conclusión probable con «probablemente» o «es posible que».</p>'},
     {'t': 'Hipótesis con «si… entonces…»', 'html': '<p>Ejemplo: «Si hay turnos rotativos, entonces la tienda podrá abrir los domingos».</p>'},
     {'t': 'Evita las suposiciones sin pistas', 'html': '<p>Una suposición sin apoyo en el texto es solo un prejuicio. Señala siempre la pista en que te basas.</p>'}]},
  ],
  'glosario': [
   ['Nivel literal', 'Comprensión de lo que el texto dice de forma explícita.'],
   ['Nivel interpretativo', 'Explicación del sentido con las propias palabras.'],
   ['Nivel argumentativo', 'Valoración y opinión con razones sobre lo leído.'],
   ['Nivel inferencial', 'Deducción de lo que el texto no dice, a partir de pistas.'],
   ['Nivel propositivo', 'Propuesta de soluciones o ideas a partir del texto.'],
   ['Inferencia', 'Conclusión probable que se deduce de pistas.'],
   ['Hipótesis', 'Explicación o predicción que se puede comprobar.']],
  'pausa': 'relee el aviso. ¿Qué pista te hace pensar que el cierre afecta a personas que trabajan entre semana?',
  'practicaA': {'titulo': 'Actividad A · Preguntas sobre el aviso', 'intro': 'Lee cada pregunta sobre el aviso y elige la respuesta más adecuada.', 'tipo': 'op',
   'items': [
    {'c': '¿Desde cuándo cierra la tienda los domingos?', 'o': ['Desde el primero de marzo', 'Desde fin de año', 'Desde el lunes', 'No lo dice'], 'k': 0, 'e': 'Dato literal.'},
    {'c': 'En el texto, «temporal» significa que el cierre…', 'o': ['es definitivo', 'durará un tiempo y se revisará', 'ya terminó', 'es obligatorio'], 'k': 1, 'e': 'Interpretación del término.'},
    {'c': '¿Cuál es una razón por la que se cerró la tienda?', 'o': ['Falta de mercadería', 'Renuncia de socios que atendían los domingos', 'Una multa', 'Un robo'], 'k': 1, 'e': 'Dato literal: renunciaron a sus turnos.'},
    {'c': '«Probablemente quienes compran los domingos trabajan entre semana» es una…', 'o': ['respuesta literal', 'inferencia', 'cita textual', 'definición'], 'k': 1, 'e': 'Se deduce de pistas.'},
    {'c': 'Decir «estoy de acuerdo porque…» corresponde al nivel…', 'o': ['literal', 'argumentativo', 'interpretativo', 'ortográfico'], 'k': 1, 'e': 'Es una opinión con razones.'},
    {'c': 'Proponer turnos rotativos entre vecinos es parte del nivel…', 'o': ['propositivo', 'literal', 'ortográfico', 'descriptivo'], 'k': 0, 'e': 'Propone una solución.'}]},
  'practicaB': {'titulo': 'Actividad B · ¿De qué nivel es la pregunta?', 'intro': 'Clasifica cada pregunta en el nivel de comprensión que exige.', 'tipo': 'clasif',
   'categorias': ['Literal e interpretativo', 'Argumentativo', 'Inferencial y propositivo'],
   'items': [
    {'t': '¿Quién informa en el aviso?', 'k': 'Literal e interpretativo', 'e': 'El dato está escrito.'},
    {'t': '¿Qué quiere decir «evaluar la situación»?', 'k': 'Literal e interpretativo', 'e': 'Explicas el sentido.'},
    {'t': '¿Estás de acuerdo con la decisión? Justifica.', 'k': 'Argumentativo', 'e': 'Opinas con razones.'},
    {'t': '¿Es justo que se cierre sin consultar a los vecinos?', 'k': 'Argumentativo', 'e': 'Valoras con argumentos.'},
    {'t': '¿Qué pasaría si no aparecen voluntarios?', 'k': 'Inferencial y propositivo', 'e': 'Formulas una hipótesis.'},
    {'t': '¿Qué solución propondrías para abrir los domingos?', 'k': 'Inferencial y propositivo', 'e': 'Propones.'},
    {'t': '¿En qué mes empieza el cierre?', 'k': 'Literal e interpretativo', 'e': 'El dato está escrito.'},
    {'t': '¿Qué deduces sobre las personas que compran los domingos?', 'k': 'Inferencial y propositivo', 'e': 'Infieres a partir de pistas.'}]},
  'produccion': [
   'Análisis multinivel: elige un texto breve (un aviso, una noticia o un anuncio) y escribe dos preguntas y respuestas de cada nivel.',
   'Hipótesis: formula dos hipótesis con la forma «si… entonces…» a partir del texto y explica en qué pista te basas.',
   'Propuesta: escribe una solución a un problema que plantee el texto, con una razón.'],
  'foro': {'intro': 'En el foro <b>Una inferencia que me sorprendió</b> compartirás un ejemplo. Prepara aquí tu borrador:', 'pasos': ['Escribe la pista del texto.', 'Escribe tu inferencia.', 'Explica cómo la comprobarías.', 'Escribe al menos cuatro líneas.']},
  'metas': ['Distingo los niveles de comprensión.', 'Formulo inferencias con pistas.', 'Escribo hipótesis con si… entonces.', 'Propongo soluciones a partir de lo leído.'],
 },

 'foro': {'titulo': 'Una inferencia que me sorprendió',
  'pregunta': '¿Qué pista de un texto te permitió deducir algo que no estaba escrito? Cuenta qué inferiste y cómo podrías comprobarlo.',
  'pasos': ['Describe el texto y la pista.', 'Escribe tu inferencia con «probablemente» o «es posible que».', 'Explica cómo la comprobarías.'],
  'extension': 'Tu respuesta debe tener al menos 4 líneas.',
  'despues': 'responde a un compañero con una pista distinta que apoye o cuestione su inferencia.'},

 'evidencia': {'titulo': 'Evidencia Semana 12', 'puntos': 10, 'tipo': 'Actividad práctica 8',
  'producto': 'el análisis multinivel de un texto, con preguntas de tres niveles, hipótesis y una propuesta.',
  'rubrica': [['Preguntas y respuestas correctas en los tres niveles', '4 pts', '2-3 pts', '0-1 pts'], ['Inferencias e hipótesis con apoyo en el texto', '3 pts', '2 pts', '0-1 pts'], ['Propuesta fundamentada', '2 pts', '1 pt', '0 pts'], ['Prácticas resueltas y redacción propia', '1 pt', '0.5 pts', '0 pts']]},
}
