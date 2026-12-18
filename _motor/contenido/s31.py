UNIDAD4 = 'Gramática, léxico, sociolingüística y producción de recursos'
COMP5 = 'Utiliza conceptos elementales de orden fonético, morfológico, semántico y sintáctico en su comunicación oral y escrita.'
IND52 = 'Amplía su vocabulario con apoyo de estrategias cognitivas y metacognitivas.'

TEXTO = ('Ayer fui a un lugar muy bonito. El lugar tenía un jardín muy bonito y una casa muy bonita. En el lugar había cosas muy bonitas. '
         'Fue un día muy bueno y muy bonito.')

SEMANA = {
 'num': '31', 'unidad': 'IV',
 'unidadNombre': UNIDAD4,
 'indicadorCorto': 'Indicador 5.2',
 'competencia': {'n': 'Competencia 5 · CNB', 't': COMP5},
 'indicador': {'n': 'Indicador de logro 5.2', 't': IND52},
 'seccion': {
   'unidadCorta': 'Relaciones semánticas',
   'titulo': 'Relaciones semánticas: sinónimos, antónimos, homónimos y parónimos',
   'sub': 'Las palabras se relacionan por su significado. Usa esas relaciones para evitar repeticiones, resolver ambigüedades y escribir con riqueza léxica.',
   'contenidos': 'Competencia 5 · Indicador 5.2. Campos semánticos. Sinónimos, antónimos, homónimos y parónimos. Sustitución léxica para evitar repeticiones. Resolución de ambigüedades.',
   'sincronica': 'Sesión en vivo: reescritura colectiva de un texto repetitivo.',
   'evaluacion': 'Guía en PDF con un texto enriquecido léxicamente (escala de rango). Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Palabras que se parecen y se oponen',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 31 · Cápsula audiovisual', 'sub': 'Relaciones semánticas',
    'l1': 'Palabras', 'l2': 'con parentesco', 'tag': 'Sinónimos, antónimos, homónimos y parónimos', 'emo': '🔁', 'bolas': 7,
    'voz': 'Las palabras tienen familiares por su significado. Hoy aprenderás a usar sinónimos, antónimos, homónimos y parónimos para escribir con más riqueza y precisión.'},
   {'tipo': 'comparar', 'titulo': 'Sinónimos y antónimos', 'sub': 'Se parecen o se oponen.',
    'izq': {'emo': '🤝', 't': 'Sinónimos', 'items': ['Significan casi lo mismo', 'bonito, hermoso', 'Evitan repeticiones']},
    'der': {'emo': '↔️', 't': 'Antónimos', 'items': ['Significan lo contrario', 'alto, bajo', 'Marcan contrastes']}, 'vs': 'VS',
    'voz': 'Los sinónimos significan casi lo mismo, como bonito y hermoso. Sirven para evitar repeticiones. Los antónimos significan lo contrario, como alto y bajo. Sirven para marcar contrastes.'},
   {'tipo': 'comparar', 'titulo': 'Homónimos y parónimos', 'sub': 'Se confunden fácil.',
    'izq': {'emo': '👯', 't': 'Homónimos', 'items': ['Suenan o se escriben igual', 'banco: asiento o entidad', 'Significan distinto']},
    'der': {'emo': '🔍', 't': 'Parónimos', 'items': ['Se parecen en sonido', 'absorber y absolver', 'Significan distinto']}, 'vs': 'VS',
    'voz': 'Los homónimos suenan o se escriben igual, pero significan algo distinto, como banco, el asiento o la entidad. Los parónimos se parecen en el sonido, como absorber y absolver, pero tienen significados diferentes.'},
   {'tipo': 'tarjetas', 'titulo': 'Campo semántico', 'sub': 'Palabras de un mismo tema.',
    'cards': [['🏫', 'Escuela', 'maestra, aula,', 'cuaderno, recreo'], ['🍎', 'Frutas', 'manzana, pera,', 'uva, mango'], ['🚌', 'Transporte', 'bus, moto,', 'tren, avión']],
    'voz': 'Un campo semántico reúne palabras de un mismo tema. Por ejemplo, el campo de la escuela: maestra, aula, cuaderno y recreo. O el campo de las frutas: manzana, pera, uva y mango.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Los sinónimos son idénticos', 'sub': 'Hay matices.', 'emo': '🎨',
    'mito': ['Los sinónimos', 'significan exactamente igual.'],
    'evid': [['🎨', 'Cada uno tiene', 'su matiz y su contexto.'], ['🗣️', 'Gordo, robusto, corpulento:', 'cambian el tono.']],
    'voz': 'Un mito común es creer que los sinónimos significan exactamente lo mismo. Falso. Cada uno tiene su matiz y su contexto. Gordo, robusto y corpulento cambian el tono de lo que dices.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora, a enriquecer tu texto.',
    'ruta': [['💻', 'Guía: sustitución léxica'], ['🔎', 'Resuelve ambigüedades'], ['📥', 'Evidencia: texto enriquecido']],
    'frase': 'Una palabra precisa vale más', 'emo': '🔁',
    'voz': 'Esta semana sustituirás palabras repetidas, resolverás ambigüedades y entregarás un texto enriquecido. Recuerda: una palabra precisa vale más.'},
  ],
  'fuentes': 'Real Academia Española y ASALE (2009). Nueva gramática de la lengua española. Manual; Diccionario de la lengua española (RAE); Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'Cuando las palabras se relacionan',
  'sub': 'Una lectura para enriquecer el vocabulario y evitar confusiones',
  'gancho': 'Observa el texto repetitivo y descubre cómo las relaciones semánticas ayudan a mejorarlo. (Texto inventado con fines didácticos.)',
  'bloques': [
   ['Un texto repetitivo', '<p><i>«%s»</i></p><p>Las palabras «lugar» y «bonito» se repiten demasiado. Con sinónimos y otros recursos puede mejorarse.</p>' % TEXTO],
   ['Sinónimos y antónimos', '<p>Los <b>sinónimos</b> tienen significados muy cercanos: <i>bonito, hermoso, lindo, precioso</i>. Los <b>antónimos</b> tienen significados opuestos: <i>alto / bajo, claro / oscuro</i>. Un buen redactor usa sinónimos para no repetir y antónimos para destacar contrastes.</p>'],
   ['Homónimos y parónimos', '<p>Los <b>homónimos</b> se escriben o suenan igual, pero significan distinto: <i>banco</i> (asiento o entidad), <i>vino</i> (bebida o del verbo venir), <i>cabo</i> (militar, accidente geográfico o verbo caber). Los <b>parónimos</b> se parecen sin ser iguales: <i>absorber / absolver</i>, <i>actitud / aptitud</i>, <i>infligir / infringir</i>.</p>'],
   ['Campos semánticos', '<p>Un <b>campo semántico</b> es un conjunto de palabras relacionadas por su tema: <i>escuela</i> (maestra, aula, pizarra). Saber los campos de un tema te ayuda a hablar y escribir con precisión.</p>'],
  ],
  'bloques2': [
   ['El texto enriquecido', '<p><i>«Ayer visité un rincón hermoso. Tenía un jardín encantador, una casa pintoresca y muchos detalles preciosos. Fue un día excelente»</i>. Observa que se usaron sinónimos (hermoso, encantador, pintoresco, precioso, excelente) y se eliminó la repetición de «lugar».</p>'],
   ['Resolver ambigüedades', '<p>Los homónimos pueden confundir: «Fui al banco» puede ser un asiento o una entidad. Aclara con el contexto: «Fui al banco a depositar dinero» o «Me senté en el banco del parque». También conviene cuidar el uso de parónimos: «El examen evalúa mi aptitud» (capacidad), no «mi actitud» (disposición).</p>'],
   ['Cuidado con los matices', '<p>Los sinónimos no son siempre intercambiables: «pequeño» y «diminuto» no son lo mismo, y «gordo» y «robusto» cambian el tono. Antes de sustituir, comprueba que el sentido y el registro son adecuados.</p>'],
   ['Por qué importa en tu vida', '<p>Un vocabulario preciso hace tus textos más claros, atractivos y profesionales. Es útil en trabajos escritos, cartas de presentación y presentaciones orales.</p>'],
  ],
  'linea': [['Sinónimos', 'Evitan repeticiones'], ['Antónimos', 'Marcan contrastes'], ['Homónimos', 'Mismo sonido o forma, distinto sentido'], ['Parónimos', 'Parecidos, distinto sentido']],
  'preguntas': [
   'Escribe tres sinónimos de «bonito» y una oración con cada uno.',
   'Explica la diferencia entre «actitud» y «aptitud» con una oración para cada palabra.',
   'Escribe dos oraciones donde «banco» tenga significados distintos.',
   'Anota un campo semántico que conozcas bien y diez palabras que lo integran.'],
  'fuentes': 'Texto inventado con fines didácticos. Marco teórico: RAE y ASALE (2009), Nueva gramática de la lengua española. Manual.',
 },

 'guia': {
  'titulo': 'Sustitución léxica y ambigüedades',
  'minProduccion': 60,
  'activacion': {
   'titulo': 'repetir o variar',
   'etiqueta': 'Saberes previos · léxico',
   'html': '<p>Cuando escribes «bonito» cinco veces seguidas, el texto se vuelve monótono. Con [[sinónimos|Palabras con significado muy cercano.]] puedes variar y precisar.</p>'
           '<p>Hoy reescribirás un texto repetitivo y resolverás ambigüedades.</p>',
  },
  'diag': {
   'items': [
    {'t': 'Los sinónimos sirven para evitar repeticiones.', 'v': 'V', 'e': 'Pero hay que cuidar el matiz.'},
    {'t': '«Alto» y «bajo» son sinónimos.', 'v': 'F', 'e': 'Son antónimos.'},
    {'t': '«Actitud» y «aptitud» significan lo mismo.', 'v': 'F', 'e': 'Son parónimos con significados distintos.'},
    {'t': 'Los homónimos se aclaran con el contexto.', 'v': 'V', 'e': 'Por ejemplo, banco.'}],
   'pregunta': 'Antes de estudiar: ¿qué palabras repites demasiado cuando escribes?'},
  'modulos': [
   {'tipo': 'tabla', 'titulo': 'Relaciones semánticas', 'intro': 'Filtra por relación.',
    'cols': ['Relación', 'Idea', 'Ejemplo', 'Uso'], 'filtroCol': 0,
    'filas': [
     ['Sinónimos', 'Significado cercano', 'bonito, hermoso, lindo', 'Evitar repeticiones'],
     ['Antónimos', 'Significado opuesto', 'alto / bajo', 'Contrastar'],
     ['Homónimos', 'Igual forma o sonido, distinto sentido', 'banco, vino, cabo', 'Aclarar con el contexto'],
     ['Parónimos', 'Parecidos', 'actitud / aptitud', 'Evitar confusiones'],
     ['Campo semántico', 'Palabras de un tema', 'escuela: aula, maestra', 'Precisar el vocabulario'],
     ['Familia léxica', 'Misma raíz', 'pan, panadero', 'Ampliar vocabulario']]},
   {'tipo': 'tarjetas', 'titulo': 'Cuatro relaciones', 'intro': 'Toca cada tarjeta.',
    'cards': [
     {'n': 'Sinónimos', 'ico': '🤝', 'html': '<p>bonito, hermoso, precioso.</p>'},
     {'n': 'Antónimos', 'ico': '↔️', 'html': '<p>claro / oscuro, alto / bajo.</p>'},
     {'n': 'Homónimos', 'ico': '👯', 'html': '<p>banco (asiento) y banco (entidad).</p>'},
     {'n': 'Parónimos', 'ico': '🔍', 'html': '<p>actitud / aptitud, absorber / absolver.</p>'}]},
   {'tipo': 'lectura', 'titulo': 'Texto repetitivo para enriquecer',
    'html': '<p><i>«%s»</i></p><p>Reescríbelo con sinónimos y otros recursos, sin repetir «lugar» ni «bonito».</p>' % TEXTO},
   {'tipo': 'acordeon', 'titulo': 'Pasos para enriquecer un texto', 'intro': 'Abre cada paso.',
    'items': [
     {'t': 'Subraya lo repetido', 'html': '<p>Marca las palabras que aparecen muchas veces.</p>'},
     {'t': 'Busca alternativas', 'html': '<p>Piensa en sinónimos y comprueba su matiz.</p>'},
     {'t': 'Relee en voz alta', 'html': '<p>Comprueba que el texto suene natural y sin ambigüedades.</p>'}]},
  ],
  'glosario': [
   ['Sinónimo', 'Palabra de significado cercano a otra.'],
   ['Antónimo', 'Palabra de significado opuesto a otra.'],
   ['Homónimo', 'Palabra igual en forma o sonido, pero de otro significado.'],
   ['Parónimo', 'Palabra parecida a otra, pero de distinto significado.'],
   ['Campo semántico', 'Conjunto de palabras de un mismo tema.'],
   ['Ambigüedad', 'Posibilidad de dos sentidos.'],
   ['Matiz', 'Diferencia sutil de significado o tono.']],
  'pausa': 'escoge una palabra que uses mucho y escribe tres sinónimos con sus matices.',
  'practicaA': {'titulo': 'Actividad A · Relaciones semánticas', 'intro': 'Elige la respuesta correcta.', 'tipo': 'op',
   'items': [
    {'c': 'Un sinónimo de «hermoso» es…', 'o': ['feo', 'bello', 'pequeño', 'oscuro'], 'k': 1, 'e': 'Bello significa casi lo mismo.'},
    {'c': 'Un antónimo de «claro» es…', 'o': ['brillante', 'oscuro', 'blanco', 'luminoso'], 'k': 1, 'e': 'Significa lo contrario.'},
    {'c': '«Vino» (bebida) y «vino» (del verbo venir) son…', 'o': ['sinónimos', 'antónimos', 'homónimos', 'parónimos'], 'k': 2, 'e': 'Misma forma, distinto significado.'},
    {'c': '«Actitud» y «aptitud» son…', 'o': ['sinónimos', 'parónimos', 'antónimos', 'homónimos'], 'k': 1, 'e': 'Se parecen, pero significan distinto.'},
    {'c': '¿Qué palabra pertenece al campo semántico de «escuela»?', 'o': ['aula', 'montaña', 'océano', 'volcán'], 'k': 0, 'e': 'Aula pertenece a la escuela.'},
    {'c': 'En «Fui al banco y me senté», el homónimo «banco» se aclara por…', 'o': ['el contexto', 'la tilde', 'la rima', 'el artículo'], 'k': 0, 'e': 'El contexto indica el sentido.'}]},
  'practicaB': {'titulo': 'Actividad B · ¿Qué relación es?', 'intro': 'Clasifica cada par según la relación entre sus palabras.', 'tipo': 'clasif',
   'categorias': ['Sinónimos', 'Antónimos', 'Parónimos'],
   'items': [
    {'t': 'bonito / hermoso', 'k': 'Sinónimos', 'e': 'Significado cercano.'},
    {'t': 'alto / bajo', 'k': 'Antónimos', 'e': 'Significado opuesto.'},
    {'t': 'actitud / aptitud', 'k': 'Parónimos', 'e': 'Parecidos en sonido.'},
    {'t': 'claro / oscuro', 'k': 'Antónimos', 'e': 'Opuestos.'},
    {'t': 'rápido / veloz', 'k': 'Sinónimos', 'e': 'Cercanos.'},
    {'t': 'absorber / absolver', 'k': 'Parónimos', 'e': 'Parecidos, distinto sentido.'},
    {'t': 'abrir / cerrar', 'k': 'Antónimos', 'e': 'Opuestos.'},
    {'t': 'casa / hogar', 'k': 'Sinónimos', 'e': 'Cercanos.'}]},
  'produccion': [
   'Texto enriquecido: reescribe el texto repetitivo usando al menos cinco sinónimos distintos y sin repetir «lugar» ni «bonito».',
   'Ambigüedades: escribe dos oraciones para «banco», dos para «vino» y una para «actitud» y otra para «aptitud».',
   'Campo semántico: elige un tema y escribe diez palabras de su campo semántico.'],
  'foro': {'intro': 'En el foro <b>Cambio de palabra</b> compartirás una frase mejorada. Prepara aquí tu borrador:', 'pasos': ['Escribe una frase con una palabra repetida.', 'Escribe la frase mejorada.', 'Explica el matiz del sinónimo.', 'Escribe al menos tres líneas.']},
  'metas': ['Uso sinónimos y antónimos.', 'Distingo homónimos y parónimos.', 'Resuelvo ambigüedades con el contexto.', 'Enriquezco mis textos.'],
 },

 'foro': {'titulo': 'Cambio de palabra',
  'pregunta': 'Comparte una frase con una palabra repetida, tu versión mejorada con sinónimos y una explicación del matiz.',
  'pasos': ['Escribe la frase original.', 'Escribe la frase mejorada.', 'Explica el matiz del sinónimo elegido.'],
  'extension': 'Tu aporte debe tener al menos 3 líneas.',
  'despues': 'propón otro sinónimo para la frase de un compañero y comenta su matiz.'},

 'evidencia': {'titulo': 'Evidencia Semana 31', 'puntos': 10, 'tipo': 'Texto enriquecido léxicamente',
  'producto': 'la guía en PDF con tu texto enriquecido, tus oraciones para homónimos y parónimos y tu campo semántico (escala de rango).',
  'rubrica': [['Texto enriquecido sin repeticiones', '4 pts', '2-3 pts', '0-1 pts'], ['Homónimos y parónimos usados correctamente', '3 pts', '2 pts', '0-1 pts'], ['Campo semántico de diez palabras', '2 pts', '1 pt', '0 pts'], ['Prácticas resueltas', '1 pt', '0.5 pts', '0 pts']]},
}
