UNIDAD1 = 'Comunicación oral, argumentación y semiología'
COMP2 = 'Utiliza códigos gestuales e iconográficos de otras culturas del país y del contexto americano.'
IND21 = 'Utiliza en forma asertiva códigos gestuales e iconográficos de otras culturas del país y del contexto americano.'


def vf(q, v, ok, mal):
    return {'t': 'vf', 'q': q, 'v': v, 'fb': (ok, mal)}


def op(q, ops):
    return {'t': 'op', 'q': q, 'ops': ops}


def mc(q, ok_txt, ok_fb, malas, pos):
    ops = [(t, False, f) for t, f in malas]
    ops.insert(pos, (ok_txt, True, ok_fb))
    return op(q, ops)


SEMANA = {
 'num': '09', 'unidad': 'I',
 'unidadNombre': UNIDAD1,
 'indicadorCorto': 'Indicador 2.1',
 'competencia': {'n': 'Competencia 2 · CNB', 't': COMP2},
 'indicador': {'n': 'Indicador de logro 2.1', 't': IND21},
 'seccion': {
   'unidadCorta': 'Códigos culturales',
   'titulo': 'Códigos gestuales e iconográficos de Guatemala y América · Evaluación de la Unidad I',
   'sub': 'Los gestos, los colores y las imágenes cambian de significado según la cultura. Conoce códigos de los pueblos maya, garífuna, xinka y ladino, y cierra la Unidad I con tu infografía y tu prueba.',
   'contenidos': 'Competencia 2 · Indicador 2.1. Códigos gestuales e iconográficos de las culturas de Guatemala (maya, garífuna, xinka y ladina) y de América. Pautas de comportamiento cultural. Uso asertivo y respetuoso de los códigos. Evaluación de la Unidad I.',
   'sincronica': 'Sesión en vivo: repaso de la Unidad I y muestra de infografías.',
   'evaluacion': 'Infografía digital de códigos iconográficos (lista de cotejo) más la Evaluación de la Unidad I en Moodle (prueba objetiva de 20 preguntas). Valores en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Códigos que hablan de nuestra cultura',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 9 · Cápsula audiovisual', 'sub': 'Códigos gestuales e iconográficos de Guatemala y América',
    'l1': 'Gestos e imágenes', 'l2': 'con identidad', 'tag': 'Maya, garífuna, xinka y ladina', 'emo': '🌎', 'bolas': 7,
    'voz': 'Un huipil, un tambor, una marimba, un saludo con respeto. Cada pueblo tiene gestos, imágenes y sonidos que comunican su identidad. Hoy los conoceremos y aprenderemos a usarlos con respeto.'},
   {'tipo': 'dato', 'titulo': 'Un país con muchos idiomas', 'sub': 'Guatemala es diversa.', 'cifra': '22',
    'lineas': ['idiomas mayas reconocidos en Guatemala,', 'más el garífuna y el xinka'], 'emo': '🗣️',
    'voz': 'En Guatemala se hablan veintidós idiomas mayas, además del garífuna, el xinka y el español. Cada pueblo también tiene sus propios códigos de gestos, imágenes y costumbres.'},
   {'tipo': 'tarjetas', 'titulo': 'Cuatro pueblos, cuatro mundos', 'sub': 'Ejemplos de códigos culturales.',
    'cards': [['🧵', 'Pueblo maya', 'La indumentaria', 'comunica identidad'], ['🥁', 'Pueblo garífuna', 'El tambor y la danza', 'cuentan su historia'], ['🏞️', 'Pueblo xinka', 'Idioma y territorio', 'en el oriente'], ['🎶', 'Pueblo ladino', 'La marimba como', 'símbolo nacional']],
    'voz': 'En el pueblo maya, la indumentaria, como el huipil, comunica identidad y comunidad. En el pueblo garífuna, el tambor y la danza cuentan su historia. El pueblo xinka vive en el oriente del país y trabaja por recuperar su idioma. Y en la cultura ladina, la marimba es un símbolo nacional.'},
   {'tipo': 'tarjetas', 'titulo': 'Símbolos de América', 'sub': 'Imágenes que identifican pueblos.',
    'cards': [['🦅', 'El cóndor', 'Símbolo andino', 'de fuerza'], ['🏳️', 'La wiphala', 'Bandera de los', 'pueblos andinos'], ['🌼', 'La cempasúchil', 'Flor del Día de', 'Muertos en México']],
    'voz': 'En América hay muchos símbolos. El cóndor es un símbolo de fuerza en los Andes. La wiphala es la bandera de pueblos andinos. Y la flor de cempasúchil se usa en el Día de Muertos en México.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Un gesto significa lo mismo en todos lados', 'sub': 'Depende de la cultura.', 'emo': '🤝',
    'mito': ['Un gesto significa', 'lo mismo en todos lados.'],
    'evid': [['🙆', 'El gesto de aprobación con el dedo y el pulgar', 'es ofensivo en algunos países.'], ['❓', 'Ante la duda, pregunta', 'y observa cómo saludan.']],
    'voz': 'Un mito común es creer que un gesto significa lo mismo en todos lados. Falso. El gesto de formar un círculo con el pulgar y el índice significa que todo está bien en muchos lugares, pero en algunos países es ofensivo. Ante la duda, pregunta y observa cómo saludan.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Cierra la Unidad I.',
    'ruta': [['📄', 'Lectura: iconografía y códigos'], ['💻', 'Guía: interpreta códigos'], ['🖼️', 'Infografía y prueba de la Unidad I']],
    'frase': 'Respetar los códigos es respetar a las personas', 'emo': '🌎',
    'voz': 'Esta semana leerás sobre los códigos de los pueblos de Guatemala, interpretarás ejemplos, harás tu infografía y presentarás la prueba de la Unidad I. Respetar los códigos es respetar a las personas.'},
  ],
  'fuentes': 'Ley de Idiomas Nacionales, Decreto 19-2003; Academia de Lenguas Mayas de Guatemala (ALMG); UNESCO, patrimonio cultural inmaterial; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'Iconografía maya, garífuna, xinka y ladina',
  'sub': 'Una lectura para conocer códigos gestuales e iconográficos de Guatemala y América',
  'gancho': 'Lucía debe preparar una infografía para la feria cultural del colegio. Su investigación la lleva a conversar con personas de distintos pueblos y a descubrir que un mismo código puede significar cosas distintas. (Situación ficticia; los datos culturales son generales y deben verificarse con fuentes de cada comunidad.)',
  'bloques': [
   ['Una feria cultural', '<p>Lucía estudia por madurez y trabaja en una librería. Para la feria cultural del colegio le piden una infografía sobre códigos gestuales e iconográficos de las culturas de Guatemala. Decide investigar con libros, con el sitio de la Academia de Lenguas Mayas y, sobre todo, conversando con personas de su comunidad.</p><p>Aprende que ningún código se entiende bien sin quien lo vive, así que anota sus fuentes y pide permiso antes de citar a alguien.</p>'],
   ['Códigos del pueblo maya', '<p>En Guatemala hay veintidós idiomas mayas y muchas comunidades. En varias de ellas la <b>indumentaria</b> comunica identidad: los colores y los diseños del huipil o del corte suelen indicar de qué comunidad es la persona. Otro código es el <b>respeto a las personas mayores</b>, que se expresa al saludar con cortesía y, en muchos lugares, con una leve inclinación de la cabeza.</p><p>La <b>ceiba</b> es un árbol con significado especial en la cosmovisión maya, y es el árbol nacional de Guatemala. Los colores rojo, negro, blanco y amarillo se relacionan, en muchas comunidades, con los cuatro rumbos; su significado puede variar según la comunidad.</p>'],
   ['Códigos del pueblo garífuna', '<p>El pueblo garífuna vive principalmente en la costa del Caribe, en Livingston y Puerto Barrios. Su <b>música y danza</b>, con tambores como los usados en la punta, son códigos de identidad y memoria. La UNESCO reconoció el idioma, la danza y la música garífuna como patrimonio oral e inmaterial de la humanidad.</p><p>La <b>gastronomía</b> también comunica cultura: el pan de yuca, llamado <i>ereba</i>, es parte de su identidad.</p>'],
   ['Códigos del pueblo xinka', '<p>El pueblo xinka habita en el sureste de Guatemala, en departamentos como Santa Rosa, Jutiapa y Jalapa. Su idioma está en proceso de revitalización, y su relación con el territorio y los ríos es parte de su identidad. Para conocer sus códigos de manera respetuosa, lo mejor es consultar a organizaciones del propio pueblo xinka y a sus guías.</p>'],
  ],
  'bloques2': [
   ['Códigos de la cultura ladina', '<p>La cultura ladina de Guatemala comparte símbolos que se consideran nacionales: el <b>quetzal</b>, ave nacional, simboliza la libertad; la <b>monja blanca</b>, flor nacional, simboliza la paz y la belleza; y la <b>marimba</b> es el instrumento nacional, presente en fiestas y celebraciones. Los saludos con un apretón de manos, un abrazo o un beso en la mejilla (según el país y la confianza) son gestos frecuentes.</p>'],
   ['Códigos de América', '<p>En América hay códigos muy variados. En los Andes, la <b>wiphala</b> es una bandera de colores que identifica a pueblos andinos, y el <b>cóndor</b> simboliza fuerza. En México, la <b>flor de cempasúchil</b> y las calaveras decoradas son parte del Día de Muertos. En varios países, el saludo con beso en la mejilla es común, mientras que en otros se prefiere el apretón de manos.</p>'],
   ['Pautas de comportamiento asertivo', '<p>Usar códigos de otras culturas con asertividad significa: <b>observar</b> antes de actuar, <b>preguntar</b> con respeto, <b>no burlarse</b>, <b>no usar</b> trajes o símbolos sagrados como disfraz, <b>reconocer</b> la fuente de lo que se aprende y <b>aceptar</b> que un mismo gesto puede significar cosas distintas. Por ejemplo, el gesto de formar un círculo con el pulgar y el índice significa «todo bien» en muchos lugares, pero en algunos países, como Brasil, es ofensivo.</p>'],
   ['Por qué importa en tu vida', '<p>Conocer los códigos culturales ayuda a convivir con respeto en una comunidad diversa, a trabajar con personas de otros pueblos y a evitar malentendidos. También valora la identidad de cada cultura como parte de la riqueza del país.</p>'],
  ],
  'linea': [['Observar', 'Qué hace y qué usa la comunidad'], ['Preguntar', 'Con respeto, a quien lo vive'], ['Citar', 'Reconocer la fuente'], ['Respetar', 'Sin burla ni disfraz']],
  'preguntas': [
   'Menciona un código del pueblo maya, uno garífuna y uno ladino de la lectura.',
   '¿Por qué Lucía consultó a personas de la comunidad y no solo libros?',
   '¿Qué significa usar un código cultural con asertividad? Da dos pautas.',
   'Elige dos símbolos de América de la lectura y explica qué representan.'],
  'fuentes': 'Situación ficticia con fines didácticos. Datos generales: Ley de Idiomas Nacionales (Decreto 19-2003), Academia de Lenguas Mayas de Guatemala, UNESCO. Los significados varían según la comunidad: consulta siempre fuentes de cada pueblo.',
 },

 'guia': {
  'titulo': 'Interpretar códigos culturales',
  'minProduccion': 60,
  'activacion': {
   'titulo': 'gestos e imágenes con identidad',
   'etiqueta': 'Saberes previos · comunidad',
   'html': '<p>Piensa en un saludo que usas en tu comunidad, un color que se usa en las fiestas o un traje con un significado especial. Son [[códigos culturales|Gestos, imágenes, colores, sonidos o costumbres que comunican significados propios de una cultura.]]: comunican sin palabras quién eres y a qué pueblo perteneces.</p>'
           '<p>Hoy interpretarás ejemplos de los pueblos de Guatemala y de América, aprenderás pautas para usarlos con respeto y prepararás tu infografía para cerrar la Unidad I.</p>',
  },
  'diag': {
   'items': [
    {'t': 'Un mismo gesto puede significar cosas distintas en culturas distintas.', 'v': 'V', 'e': 'El significado depende de la cultura.'},
    {'t': 'Está bien usar un traje sagrado como disfraz.', 'v': 'F', 'e': 'Los trajes y símbolos sagrados se respetan; no son disfraces.'},
    {'t': 'Ante la duda sobre un gesto, conviene preguntar y observar.', 'v': 'V', 'e': 'Así se evitan malentendidos.'},
    {'t': 'El quetzal es el ave nacional de Guatemala.', 'v': 'V', 'e': 'Simboliza la libertad.'}],
   'pregunta': 'Antes de estudiar: ¿qué código de tu comunidad te gustaría que más personas conocieran?'},
  'modulos': [
   {'tipo': 'tarjetas', 'titulo': 'Cuatro culturas de Guatemala', 'intro': 'Toca cada tarjeta para girarla y ver ejemplos. Son datos generales: consulta fuentes de cada comunidad.',
    'cards': [
     {'n': 'Pueblo maya', 'ico': '🧵', 'html': '<p>22 idiomas; la indumentaria comunica identidad; respeto a las personas mayores.</p><p><i>Ejemplo: los diseños del huipil identifican la comunidad.</i></p>'},
     {'n': 'Pueblo garífuna', 'ico': '🥁', 'html': '<p>Costa del Caribe: música, danza y tambores; ereba (pan de yuca).</p><p><i>Ejemplo: la punta, con tambores.</i></p>'},
     {'n': 'Pueblo xinka', 'ico': '🏞️', 'html': '<p>Sureste del país; revitalización del idioma; relación con el territorio.</p><p><i>Consulta a organizaciones del propio pueblo.</i></p>'},
     {'n': 'Cultura ladina', 'ico': '🎶', 'html': '<p>Símbolos nacionales compartidos: quetzal, monja blanca, marimba.</p><p><i>Ejemplo: la marimba en las fiestas.</i></p>'}]},
   {'tipo': 'tabla', 'titulo': 'Códigos gestuales e iconográficos', 'intro': 'Filtra por tipo de código y compara.',
    'cols': ['Tipo', 'Código', 'Dónde / quién', 'Qué comunica'], 'filtroCol': 0,
    'filas': [
     ['Gestual', 'Saludo con respeto a las personas mayores', 'Muchas comunidades', 'Cortesía y respeto'],
     ['Gestual', 'Beso en la mejilla al saludar', 'Varios países de América', 'Cercanía y confianza'],
     ['Gestual', 'Círculo con pulgar e índice', 'Muchos países; ofensivo en algunos', 'Todo bien, o una ofensa, según el lugar'],
     ['Iconográfico', 'Huipil y corte', 'Pueblo maya', 'Identidad de la comunidad'],
     ['Iconográfico', 'Quetzal y monja blanca', 'Guatemala', 'Libertad y paz'],
     ['Iconográfico', 'Wiphala y cóndor', 'Pueblos andinos', 'Identidad y fuerza']]},
   {'tipo': 'lectura', 'titulo': 'Cómo usar los códigos con asertividad',
    'html': '<p>Para usar o mencionar códigos de otras culturas con respeto: <b>observa</b> antes de actuar; <b>pregunta</b> a quien lo vive; <b>cita</b> tus fuentes; <b>no te burles</b>; <b>no uses</b> trajes o símbolos sagrados como disfraz; y <b>acepta</b> que un mismo gesto puede significar cosas distintas.</p>'
            '<p>La asertividad también significa explicar con respeto cuando algo te incomoda, sin agredir.</p>'},
   {'tipo': 'acordeon', 'titulo': 'Cómo preparar tu infografía', 'intro': 'Abre cada paso.',
    'items': [
     {'t': 'Elige un tema', 'html': '<p>Por ejemplo: códigos de saludo, indumentaria, música o símbolos de un pueblo o de un país de América.</p>'},
     {'t': 'Investiga con fuentes confiables', 'html': '<p>Libros, instituciones y, sobre todo, personas de la comunidad. Anota quién te lo dijo y pide permiso para citarlo.</p>'},
     {'t': 'Diseña con claridad', 'html': '<p>Usa un título, cuatro a seis códigos con imagen o dibujo, una breve explicación de cada uno y un cuadro de fuentes. Puedes usar Canva, PowerPoint o hacerla a mano y fotografiarla.</p>'}]},
  ],
  'glosario': [
   ['Código cultural', 'Gesto, imagen, color, sonido o costumbre con significado propio de una cultura.'],
   ['Código gestual', 'Gesto o movimiento con un significado cultural.'],
   ['Código iconográfico', 'Imagen o símbolo visual con un significado cultural.'],
   ['Indumentaria', 'Conjunto de prendas de vestir.'],
   ['Cosmovisión', 'Manera en que un pueblo entiende el mundo.'],
   ['Patrimonio inmaterial', 'Tradiciones, música, danza y saberes que una comunidad hereda.'],
   ['Asertividad cultural', 'Usar códigos de otras culturas con respeto y reconocimiento.']],
  'pausa': 'piensa en un gesto que usas sin darte cuenta. ¿Podría significar algo distinto en otro lugar?',
  'practicaA': {'titulo': 'Actividad A · Interpreta códigos', 'intro': 'Lee cada situación y elige la respuesta correcta.', 'tipo': 'op',
   'items': [
    {'c': 'El quetzal, ave nacional de Guatemala, simboliza…', 'o': ['la riqueza', 'la libertad', 'la guerra', 'el comercio'], 'k': 1, 'e': 'El quetzal es símbolo de libertad.'},
    {'c': 'La indumentaria maya, como el huipil, suele comunicar…', 'o': ['solo moda', 'identidad de la comunidad', 'la edad exacta', 'nada'], 'k': 1, 'e': 'Los diseños suelen identificar la comunidad.'},
    {'c': 'El idioma, la danza y la música garífuna fueron reconocidos por la UNESCO como…', 'o': ['patrimonio oral e inmaterial', 'monumento natural', 'ruta turística', 'deporte'], 'k': 0, 'e': 'Son patrimonio cultural inmaterial.'},
    {'c': 'Antes de interpretar un gesto de otra cultura, lo mejor es…', 'o': ['burlarte', 'observar y preguntar con respeto', 'copiarlo sin saber', 'ignorarlo'], 'k': 1, 'e': 'Observar y preguntar evita malentendidos.'},
    {'c': 'Usar un traje sagrado como disfraz es…', 'o': ['respetuoso', 'una falta de respeto', 'obligatorio', 'una moda'], 'k': 1, 'e': 'Los símbolos sagrados se respetan.'},
    {'c': 'La wiphala es…', 'o': ['un instrumento musical', 'una bandera de pueblos andinos', 'un plato típico', 'una moneda'], 'k': 1, 'e': 'Identifica a pueblos andinos.'}]},
  'practicaB': {'titulo': 'Actividad B · Gesto, imagen o sonido', 'intro': 'Clasifica cada código según el medio por el que comunica.', 'tipo': 'clasif',
   'categorias': ['Gesto o saludo', 'Imagen o símbolo', 'Sonido o música'],
   'items': [
    {'t': 'Inclinar la cabeza al saludar a una persona mayor', 'k': 'Gesto o saludo', 'e': 'Es un gesto de respeto.'},
    {'t': 'Los diseños del huipil de una comunidad', 'k': 'Imagen o símbolo', 'e': 'Comunican por imágenes y colores.'},
    {'t': 'La marimba en una fiesta', 'k': 'Sonido o música', 'e': 'Comunica por medio del sonido.'},
    {'t': 'Los tambores de la punta garífuna', 'k': 'Sonido o música', 'e': 'Son sonidos con significado cultural.'},
    {'t': 'El quetzal en un escudo', 'k': 'Imagen o símbolo', 'e': 'Es un símbolo visual.'},
    {'t': 'Un beso en la mejilla al saludar', 'k': 'Gesto o saludo', 'e': 'Es un gesto de saludo.'},
    {'t': 'La wiphala en un desfile', 'k': 'Imagen o símbolo', 'e': 'Es un símbolo visual andino.'},
    {'t': 'Formar un círculo con pulgar e índice', 'k': 'Gesto o saludo', 'e': 'Es un gesto con significados distintos según el país.'}]},
  'produccion': [
   'Infografía digital: elige un tema de códigos culturales de Guatemala o América y crea una infografía con título, cuatro a seis códigos con imagen, explicación breve y fuentes.',
   'Interpretación: explica en cuatro líneas cómo un mismo código puede significar cosas distintas en dos culturas.',
   'Pautas: escribe tres normas personales para usar códigos de otras culturas con respeto.'],
  'foro': {'intro': 'En el foro <b>Un código de mi comunidad</b> compartirás un ejemplo. Prepara aquí tu borrador:', 'pasos': ['Describe el código (gesto, imagen o sonido).', 'Explica qué significa y para quién.', 'Indica cómo lo aprendiste.', 'Escribe al menos cuatro líneas.']},
  'metas': ['Reconozco códigos de varias culturas de Guatemala.', 'Interpreto gestos e imágenes con respeto.', 'Elaboro una infografía con fuentes.', 'Me preparo para la prueba de la Unidad I.'],
 },

 'foro': {'titulo': 'Un código de mi comunidad',
  'pregunta': '¿Qué gesto, imagen, color o sonido tiene un significado especial en tu comunidad o familia? Explícalo con respeto.',
  'pasos': ['Describe el código.', 'Explica qué significa y para quién.', 'Cuenta cómo lo aprendiste o quién te lo enseñó.'],
  'extension': 'Tu respuesta debe tener al menos 4 líneas.',
  'despues': 'responde a un compañero con una pregunta respetuosa sobre su código.'},

 'evidencia': {'titulo': 'Evidencia Semana 9', 'puntos': 10, 'tipo': 'Infografía digital',
  'encabezado': 'Infografía digital de códigos iconográficos',
  'vista': 'infografía digital de códigos culturales de Guatemala y América',
  'html': '<ol>\n  <li>Completa la <strong>Guía Interactiva Semana 9</strong> y descarga su PDF.</li>\n'
          '  <li>Elabora tu <strong>infografía</strong> con título, cuatro a seis códigos con imagen, explicación breve y fuentes.</li>\n'
          '  <li>Sube a esta tarea tu <strong>infografía</strong> (PDF, PNG o JPG) y el <strong>PDF de tu guía</strong>.</li>\n</ol>\n'
          '<p><strong>Producto que se evalúa:</strong> la infografía digital de códigos culturales, con fuentes y respeto a las culturas.</p>\n',
  'rubrica': [['Cuatro a seis códigos correctos, con imagen', '4 pts', '2-3 pts', '0-1 pts'], ['Explicación clara y respetuosa del significado', '3 pts', '2 pts', '0-1 pts'], ['Fuentes citadas y diseño claro', '2 pts', '1 pt', '0 pts'], ['Guía completa y redacción propia', '1 pt', '0.5 pts', '0 pts']]},

 'quiz': {'nombre': 'Evaluación Unidad I · Prueba objetiva', 'puntos': 20,
  'nota': '20 preguntas, 1 punto cada una, un solo intento. Vale 20 puntos (valor provisional).',
  'preguntas': [
   mc('En el proceso comunicativo, ¿cómo se llama quien recibe e interpreta el mensaje?', 'Receptor', 'Correcto.', [('Emisor', 'El emisor elabora y envía el mensaje.'), ('Canal', 'El canal es el medio por el que viaja el mensaje.')], 0),
   mc('Decir «¿me escuchas?» al iniciar una videollamada cumple principalmente la función…', 'Fática', 'Correcto: comprueba que el canal funcione.', [('Referencial', 'La referencial informa sobre hechos.'), ('Poética', 'La poética cuida la belleza del mensaje.')], 1),
   mc('Un anuncio que dice «¡Compra hoy!» tiene función predominante…', 'Apelativa', 'Correcto: busca que el receptor actúe.', [('Emotiva', 'La emotiva expresa sentimientos del emisor.'), ('Referencial', 'La referencial informa.')], 2),
   vf('El tono, el volumen y las pausas forman parte de los elementos paralingüísticos.', True, 'Correcto.', 'Incorrecto: son elementos paralingüísticos de la voz.'),
   mc('Hablar demasiado rápido y sin pausas perjudica principalmente…', 'La claridad del mensaje', 'Correcto.', [('El color de la voz', 'El timbre no depende de la velocidad.'), ('La ortografía', 'La ortografía es escrita.')], 0),
   mc('En un argumento, la idea que se defiende se llama…', 'Tesis', 'Correcto.', [('Premisa', 'Las premisas son las razones que la apoyan.'), ('Conclusión', 'La conclusión se deduce de las premisas.')], 1),
   mc('¿Qué palabra introduce habitualmente una conclusión?', 'Por lo tanto', 'Correcto.', [('Porque', 'Introduce una razón.'), ('Ya que', 'También introduce una razón.')], 2),
   vf('Argumentar es lo mismo que discutir para ganar.', False, 'Correcto: argumentar es dar razones y escuchar al otro.', 'Incorrecto: argumentar busca convencer con razones y, a veces, llegar a consensos.'),
   mc('Decir «Según la doctora del puesto de salud, caminar media hora protege el corazón» es una…', 'Cita de autoridad', 'Correcto.', [('Analogía', 'La analogía compara.'), ('Pregunta retórica', 'La retórica no espera respuesta.')], 0),
   mc('«Estudiar sin repasar es como regar una planta una sola vez» es una…', 'Analogía', 'Correcto.', [('Cita de autoridad', 'Esta cita a una persona experta.'), ('Objeción', 'La objeción plantea una duda.')], 1),
   mc('«Todos lo comparten, así que debe ser verdad» es la falacia de…', 'Apelación a la mayoría', 'Correcto.', [('Ataque a la persona', 'Esa critica a quien habla.'), ('Falso dilema', 'Esa presenta solo dos opciones.')], 2),
   mc('«O estás conmigo o estás contra mí» es un…', 'Falso dilema', 'Correcto.', [('Hombre de paja', 'Esa deforma lo que dijo el otro.'), ('Argumento sólido', 'Reduce a dos opciones cuando hay más.')], 0),
   mc('Una pregunta que se responde con sí, no o un dato breve es…', 'Cerrada', 'Correcto.', [('Abierta', 'La abierta invita a explicar.'), ('Retórica', 'La retórica no espera respuesta.')], 1),
   mc('En una entrevista, agradecer y resumir corresponde a la fase de…', 'Cierre', 'Correcto.', [('Preparación', 'En esa se define el objetivo y las preguntas.'), ('Desarrollo', 'En ese se pregunta y se escucha.')], 2),
   vf('El moderador de una mesa redonda decide quién tiene la razón.', False, 'Correcto: reparte la palabra y cuida el tiempo.', 'Incorrecto: el moderador se mantiene neutral.'),
   mc('La técnica en la que el público opina después de una exposición se llama…', 'Foro', 'Correcto.', [('Panel', 'En el panel dialogan expertos.'), ('Simposio', 'En el simposio hay exposiciones breves.')], 0),
   mc('El lenguaje que usa gestos, imágenes y colores es el…', 'No verbal', 'Correcto.', [('Verbal', 'El verbal usa palabras.'), ('Oral', 'El oral se habla.')], 1),
   mc('El humo que indica que hay fuego es un…', 'Signo', 'Correcto: indica algo sin haber sido creado para comunicar.', [('Símbolo', 'El símbolo representa una idea por convención.'), ('Señal de alto', 'Una señal ordena una acción.')], 2),
   mc('Un semáforo en rojo es una…', 'Señal', 'Correcto: indica detenerse.', [('Metáfora', 'Es una figura literaria.'), ('Carta', 'Es un texto escrito.')], 0),
   mc('Antes de usar un código de otra cultura, lo más adecuado es…', 'Observar y preguntar con respeto', 'Correcto.', [('Burlarse para ver la reacción', 'La burla es irrespetuosa.'), ('Usarlo como disfraz', 'Los símbolos sagrados no son disfraces.')], 0),
  ]},
}
