UNIDAD3 = 'Normativa ortográfica y proceso de redacción'
COMP4 = 'Elabora diferentes tipos de textos, siguiendo la normativa del idioma, para los que selecciona la estructura adecuada a sus intenciones comunicativas.'
IND42 = 'Aplica las normas de puntuación al escribir textos literarios y funcionales.'

DIALOGO = ('—¿Vienes a la fiesta? —preguntó Marta.\n'
           '—¡Claro que sí! —respondió Luis—. Llevaré la música.')

SEMANA = {
 'num': '22', 'unidad': 'III',
 'unidadNombre': UNIDAD3,
 'indicadorCorto': 'Indicador 4.2',
 'competencia': {'n': 'Competencia 4 · CNB', 't': COMP4},
 'indicador': {'n': 'Indicador de logro 4.2', 't': IND42},
 'seccion': {
   'unidadCorta': 'Entonación y auxiliares',
   'titulo': 'Signos de entonación y signos auxiliares: diálogos y citas',
   'sub': 'Los signos de interrogación y exclamación dan entonación a lo que escribes; las comillas, paréntesis, corchetes, llaves y guiones ayudan a citar, aclarar y dialogar.',
   'contenidos': 'Competencia 4 · Indicador 4.2. Signos de entonación: interrogación y exclamación (signos dobles). Signos auxiliares: comillas, paréntesis, corchetes, llaves y guiones. Redacción de diálogos y citas.',
   'sincronica': 'Sesión en vivo: lectura dramatizada de un diálogo escrito por la clase.',
   'evaluacion': 'Guía en PDF con un texto dialogado y citado (escala de rango). Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Dale voz a lo que escribes',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 22 · Cápsula audiovisual', 'sub': 'Signos de entonación y auxiliares',
    'l1': 'Dale voz', 'l2': 'a tu texto', 'tag': '¿? ¡! comillas, paréntesis y guiones', 'emo': '🗨️', 'bolas': 7,
    'voz': 'Cuando hablamos, la voz sube, baja y se emociona. Al escribir, esa entonación se muestra con signos. Hoy conocerás los signos de entonación y los signos auxiliares.'},
   {'tipo': 'tarjetas', 'titulo': 'Signos de entonación', 'sub': 'Siempre van en pareja.',
    'cards': [['❓', 'Interrogación', 'Abre con ¿ y', 'cierra con ?'], ['❗', 'Exclamación', 'Abre con ¡ y', 'cierra con !']],
    'voz': 'En español, los signos de interrogación y de exclamación siempre van en pareja: se abre con el signo invertido y se cierra con el signo normal. No basta con poner solo el de cierre.'},
   {'tipo': 'tarjetas', 'titulo': 'Signos auxiliares', 'sub': 'Para citar, aclarar y dialogar.',
    'cards': [['💬', 'Comillas', 'Citan palabras', 'o títulos'], ['🔹', 'Paréntesis', 'Aclaran o', 'añaden datos'], ['🔲', 'Corchetes', 'Aclaran dentro', 'de una cita'], ['➖', 'Raya', 'Marca el diálogo'], ['{ }', 'Llaves', 'Agrupan', 'elementos']],
    'voz': 'Las comillas citan palabras o títulos. Los paréntesis aclaran o añaden datos. Los corchetes aclaran dentro de una cita. La raya marca el diálogo. Y las llaves agrupan elementos en esquemas.'},
   {'tipo': 'comparar', 'titulo': 'Diálogo: mal y bien', 'sub': 'Cómo escribir lo que dicen.',
    'izq': {'emo': '❌', 't': 'Sin signos', 'items': ['Vienes a la fiesta preguntó Marta', 'Claro que sí respondió Luis', 'Se confunde quién habla']},
    'der': {'emo': '✅', 't': 'Con rayas y signos', 'items': ['—¿Vienes a la fiesta? —preguntó Marta.', '—¡Claro que sí! —respondió Luis.', 'Se ve quién habla']}, 'vs': 'VS',
    'voz': 'Sin signos, no se sabe dónde termina lo que dice cada persona. Con rayas, interrogación y exclamación, el diálogo se entiende: se ve quién habla y con qué entonación.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Basta con el signo de cierre', 'sub': 'En español van los dos.', 'emo': '❓',
    'mito': ['Basta con poner', 'el signo de cierre.'],
    'evid': [['↕️', 'En español se abre', 'con el signo invertido.'], ['📖', 'Así lo establece', 'la norma de la RAE.']],
    'voz': 'Un mito común es creer que basta con poner el signo de cierre, como en inglés. Falso. En español se abre con el signo invertido y se cierra con el normal, según la norma.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora, a dialogar.',
    'ruta': [['📄', 'Lectura: normas de signos dobles'], ['💻', 'Guía: diálogo y citas'], ['📥', 'Evidencia: texto dialogado']],
    'frase': 'Abre y cierra siempre', 'emo': '🗨️',
    'voz': 'Esta semana leerás las normas de los signos dobles, redactarás un diálogo con citas y entregarás tu guía en PDF. Recuerda: abre y cierra siempre.'},
  ],
  'fuentes': 'Real Academia Española y ASALE (2010). Ortografía de la lengua española; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'Normas sobre signos dobles y auxiliares',
  'sub': 'Una lectura para escribir diálogos y citas correctamente',
  'gancho': 'Para que el lector «escuche» tu texto, necesitas signos de entonación y auxiliares. (Ejemplos elaborados con fines didácticos, según la Ortografía de la RAE.)',
  'bloques': [
   ['Interrogación y exclamación', '<p>Se escriben siempre <b>en pareja</b>: <b>¿ … ?</b> y <b>¡ … !</b>. La pregunta o exclamación empieza donde empieza el sentido: «Si vienes, ¿me avisas?». Después del signo de cierre no se necesita punto. Para expresar duda o sorpresa a la vez, algunos textos usan <b>?!</b> o <b>¡?</b>, pero conviene no abusar de ellos.</p>'],
   ['Las comillas', '<p>Las <b>comillas</b> (« » “ ”) sirven para <b>citar palabras textuales</b>, escribir títulos de poemas o cuentos, y destacar palabras con sentido irónico o especial. Si la cita termina la oración, el punto va después de las comillas de cierre: «Dijo: “Nos vemos mañana”».</p>'],
   ['Paréntesis, corchetes y llaves', '<p>Los <b>paréntesis</b> encierran aclaraciones o datos (años, siglas). Los <b>corchetes</b> se usan dentro de una cita para aclarar o completar («“Ella [la maestra] llegó tarde”») y para señalar que se omitió un fragmento […]. Las <b>llaves</b> agrupan elementos en esquemas o cuadros.</p>'],
   ['La raya y el guion', '<p>La <b>raya</b> (—) abre y separa las intervenciones en un diálogo y también encierra aclaraciones del narrador. Se escribe sin espacio entre la raya y la palabra siguiente. El <b>guion</b> (-) es más corto: une palabras compuestas («teórico-práctico») y separa sílabas al final del renglón.</p>'],
  ],
  'bloques2': [
   ['Un diálogo bien escrito', '<p><i>%s</i></p><p>Observa que cada intervención empieza con raya, que las preguntas y exclamaciones llevan sus dos signos y que la aclaración del narrador va entre rayas.</p>' % DIALOGO.replace('\n', '<br>')],
   ['Una cita bien escrita', '<p>Según la maestra, «la lectura es el mejor ejercicio para la mente». Si se omite una parte: «la lectura […] es el mejor ejercicio para la mente». Siempre se indica quién lo dijo.</p>'],
   ['Errores frecuentes', '<p>Poner solo el signo de cierre; olvidar la raya al cambiar de hablante; escribir espacios entre la raya y la palabra; abusar de las exclamaciones; usar comillas sin indicar quién dijo la cita; abrir un paréntesis y no cerrarlo.</p>'],
   ['Por qué importa en tu vida', '<p>Saber citar y dialogar te sirve para escribir trabajos escolares sin copiar, cuentos y mensajes con claridad. Citar bien también es una forma de respetar el trabajo de otras personas.</p>'],
  ],
  'linea': [['¿ ?', 'Preguntas, siempre en pareja'], ['¡ !', 'Exclamaciones, siempre en pareja'], ['« »', 'Citas y títulos'], ['—', 'Diálogos y aclaraciones']],
  'preguntas': [
   'Explica por qué en español los signos de interrogación y exclamación se escriben en pareja.',
   'Escribe un diálogo de cuatro intervenciones con rayas, una pregunta y una exclamación.',
   'Cita una frase textual de un compañero e indica quién la dijo.',
   'Escribe una frase con una aclaración entre paréntesis.'],
  'fuentes': 'Ejemplos elaborados con fines didácticos. Marco teórico: RAE y ASALE (2010), Ortografía de la lengua española.',
 },

 'guia': {
  'titulo': 'Diálogos y citas con signos auxiliares',
  'minProduccion': 60,
  'activacion': {
   'titulo': 'escribir lo que se dice',
   'etiqueta': 'Saberes previos · diálogo',
   'html': '<p>Cuando mandas un audio, tu voz muestra si preguntas, te sorprendes o bromeas. Al escribir, esa emoción se muestra con la [[entonación escrita|Uso de signos de interrogación y exclamación para indicar cómo se dice algo.]] y con signos que marcan quién habla.</p>'
           '<p>Hoy redactarás un diálogo y una cita con los signos correctos.</p>',
  },
  'diag': {
   'items': [
    {'t': 'En español basta con escribir el signo de interrogación de cierre.', 'v': 'F', 'e': 'Se abre con ¿ y se cierra con ?.'},
    {'t': 'La raya marca el cambio de hablante en un diálogo.', 'v': 'V', 'e': 'Abre cada intervención.'},
    {'t': 'Las comillas sirven para citar palabras textuales.', 'v': 'V', 'e': 'Marcan lo dicho por otros.'},
    {'t': 'Los corchetes y los paréntesis son exactamente iguales.', 'v': 'F', 'e': 'Los corchetes aclaran dentro de una cita.'}],
   'pregunta': 'Antes de estudiar: ¿qué signo de esta lista usas poco y por qué?'},
  'modulos': [
   {'tipo': 'tabla', 'titulo': 'Signos y sus usos', 'intro': 'Filtra por signo.',
    'cols': ['Signo', 'Uso', 'Ejemplo', 'Cuidado'], 'filtroCol': 0,
    'filas': [
     ['¿ ?', 'Preguntas', '¿Vienes mañana?', 'Siempre los dos signos'],
     ['¡ !', 'Exclamaciones', '¡Qué alegría!', 'No abusar'],
     ['« » “ ”', 'Citas y títulos', 'Dijo: «Nos vemos».', 'Indicar quién habla'],
     ['( )', 'Aclaraciones', 'Nació en 2010 (hace trece años).', 'Cerrar siempre'],
     ['[ ]', 'Aclarar dentro de una cita', '«Ella [la maestra] llegó».', 'No para aclarar fuera de citas'],
     ['—', 'Diálogo y aclaración', '—¿Vienes? —preguntó Ana.', 'Sin espacio tras la raya']]},
   {'tipo': 'tarjetas', 'titulo': 'Cinco auxiliares', 'intro': 'Toca cada tarjeta.',
    'cards': [
     {'n': 'Comillas', 'ico': '💬', 'html': '<p>Citan palabras textuales o títulos de poemas y cuentos.</p>'},
     {'n': 'Paréntesis', 'ico': '🔹', 'html': '<p>Añaden aclaraciones, años o siglas.</p>'},
     {'n': 'Corchetes', 'ico': '🔲', 'html': '<p>Aclaran o completan dentro de una cita.</p>'},
     {'n': 'Raya', 'ico': '➖', 'html': '<p>Marca los cambios de hablante en un diálogo.</p>'},
     {'n': 'Llaves', 'ico': '{ }', 'html': '<p>Agrupan elementos en un esquema.</p>'}]},
   {'tipo': 'lectura', 'titulo': 'Un diálogo bien escrito',
    'html': '<p><i>%s</i></p><p>Observa las rayas, los signos dobles y la aclaración del narrador entre rayas.</p>' % DIALOGO.replace('\n', '<br>')},
   {'tipo': 'acordeon', 'titulo': 'Reglas del diálogo', 'intro': 'Abre cada regla.',
    'items': [
     {'t': 'Una raya por intervención', 'html': '<p>Cada vez que cambia el hablante, empieza una nueva línea con raya.</p>'},
     {'t': 'Aclaración del narrador', 'html': '<p>Va entre rayas dentro de la intervención: —Sí —dijo Ana—, iré.</p>'},
     {'t': 'Signos dobles completos', 'html': '<p>Cada pregunta o exclamación lleva su signo de apertura y de cierre.</p>'}]},
  ],
  'glosario': [
   ['Signo doble', 'Signo que se abre y se cierra: ¿?, ¡!, paréntesis.'],
   ['Raya', 'Signo largo (—) que marca el diálogo.'],
   ['Guion', 'Signo corto (-) que une palabras o separa sílabas.'],
   ['Cita textual', 'Reproducción exacta de palabras de otro.'],
   ['Comillas', 'Signos que encierran citas o títulos.'],
   ['Corchetes', 'Signos que aclaran dentro de una cita.'],
   ['Entonación', 'Modo de decir algo: pregunta, exclamación o afirmación.']],
  'pausa': 'piensa en una conversación de hoy. ¿Cómo la escribirías como diálogo, con rayas?',
  'practicaA': {'titulo': 'Actividad A · Signos de entonación y auxiliares', 'intro': 'Elige la opción correcta.', 'tipo': 'op',
   'items': [
    {'c': '¿Cuál está bien escrita?', 'o': ['Vienes a la fiesta?', '¿Vienes a la fiesta?', '¿Vienes a la fiesta', 'Vienes a la fiesta¿'], 'k': 1, 'e': 'Lleva signo de apertura y de cierre.'},
    {'c': '¿Cuál está bien escrita?', 'o': ['Qué alegría!', '¡Qué alegría', '¡Qué alegría!', 'Qué alegría¡'], 'k': 2, 'e': 'Exclamación completa.'},
    {'c': 'En un diálogo, la raya sirve para…', 'o': ['marcar la intervención de cada hablante', 'separar sílabas', 'agrupar elementos', 'dar una cifra'], 'k': 0, 'e': 'Marca los cambios de hablante.'},
    {'c': 'Los corchetes dentro de una cita sirven para…', 'o': ['aclarar o completar lo dicho', 'cerrar el texto', 'cambiar de hablante', 'escribir el título'], 'k': 0, 'e': 'Aclaran dentro de la cita.'},
    {'c': '¿Cuál usa bien las comillas?', 'o': ['Dijo: “Nos vemos mañana”.', 'Dijo Nos vemos mañana”.', 'Dijo: “Nos vemos mañana.', 'Dijo “Nos: vemos mañana”.'], 'k': 0, 'e': 'Abre y cierra la cita.'},
    {'c': 'El guion corto (-) sirve para…', 'o': ['unir palabras compuestas', 'marcar un diálogo', 'citar', 'preguntar'], 'k': 0, 'e': 'Une palabras como teórico-práctico.'}]},
  'practicaB': {'titulo': 'Actividad B · ¿Qué signo corresponde?', 'intro': 'Clasifica cada situación según el signo que debes usar.', 'tipo': 'clasif',
   'categorias': ['Interrogación o exclamación', 'Comillas', 'Raya', 'Paréntesis o corchetes'],
   'items': [
    {'t': 'Preguntar la hora a un amigo', 'k': 'Interrogación o exclamación', 'e': 'Pregunta.'},
    {'t': 'Reproducir las palabras exactas de la maestra', 'k': 'Comillas', 'e': 'Cita textual.'},
    {'t': 'Marcar el cambio de hablante en un diálogo', 'k': 'Raya', 'e': 'Diálogo.'},
    {'t': 'Añadir el año de nacimiento de un escritor', 'k': 'Paréntesis o corchetes', 'e': 'Dato aclaratorio.'},
    {'t': 'Expresar sorpresa: «Qué susto»', 'k': 'Interrogación o exclamación', 'e': 'Exclamación.'},
    {'t': 'Escribir el título de un poema', 'k': 'Comillas', 'e': 'Los títulos de poemas van entre comillas.'},
    {'t': 'Aclarar un pronombre dentro de una cita', 'k': 'Paréntesis o corchetes', 'e': 'Corchetes en citas.'},
    {'t': 'Intervención de un personaje en un cuento', 'k': 'Raya', 'e': 'Se marca con raya.'}]},
  'produccion': [
   'Diálogo: escribe un diálogo de seis intervenciones entre dos personas con rayas, al menos una pregunta, una exclamación y una aclaración del narrador.',
   'Cita: escribe una frase textual de una persona, con comillas, indicando quién la dijo, y otra con corchetes que aclaren algo.',
   'Revisión: marca en tu texto cada signo doble y comprueba que esté abierto y cerrado.'],
  'foro': {'intro': 'En el foro <b>Diálogo en tres líneas</b> compartirás un diálogo breve. Prepara aquí tu borrador:', 'pasos': ['Escribe tres intervenciones con raya.', 'Incluye una pregunta o exclamación.', 'Revisa los signos dobles.', 'Escribe al menos tres líneas.']},
  'metas': ['Uso signos dobles completos.', 'Escribo diálogos con rayas.', 'Cito con comillas y corchetes.', 'Reviso mis signos antes de entregar.'],
 },

 'foro': {'titulo': 'Diálogo en tres líneas',
  'pregunta': 'Escribe un diálogo breve de tres intervenciones con rayas, una pregunta y una exclamación.',
  'pasos': ['Escribe las tres intervenciones con raya.', 'Incluye una pregunta o exclamación completa.', 'Revisa que cada signo esté abierto y cerrado.'],
  'extension': 'Tu aporte debe tener al menos 3 líneas.',
  'despues': 'continúa el diálogo de un compañero con una nueva intervención.'},

 'evidencia': {'titulo': 'Evidencia Semana 22', 'puntos': 10, 'tipo': 'Texto dialogado y citado',
  'producto': 'la guía en PDF con tu diálogo de seis intervenciones, tus citas y la revisión de signos (escala de rango).',
  'rubrica': [['Diálogo con rayas y aclaraciones correctas', '4 pts', '2-3 pts', '0-1 pts'], ['Signos de entonación completos', '3 pts', '2 pts', '0-1 pts'], ['Citas con comillas y corchetes', '2 pts', '1 pt', '0 pts'], ['Prácticas resueltas', '1 pt', '0.5 pts', '0 pts']]},
}
