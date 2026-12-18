UNIDAD2 = 'Estrategias lectoras y literatura hispanoamericana'
COMP3 = 'Desarrolla habilidades lectoras para comprender textos funcionales o literarios.'
IND3 = 'Indicadores 3.1, 3.2 y 3.3: utiliza destrezas de lectura, habilidades lectoras apropiadas para textos de diversa índole y comprende textos de literatura hispanoamericana y juvenil.'


def vf(q, v, ok, mal):
    return {'t': 'vf', 'q': q, 'v': v, 'fb': (ok, mal)}


def op(q, ops):
    return {'t': 'op', 'q': q, 'ops': ops}


def mc(q, ok_txt, ok_fb, malas, pos):
    ops = [(t, False, f) for t, f in malas]
    ops.insert(pos, (ok_txt, True, ok_fb))
    return op(q, ops)


def tx(t, q):
    return 'Lee el texto: «%s» Pregunta: %s' % (t, q)


T1 = ('El mercado de la colonia abrirá desde las seis de la mañana, en lugar de las ocho, a partir de la próxima semana. '
      'La alcaldía explicó que cambió el horario porque muchos comerciantes llegan temprano para recibir sus productos. '
      'Algunos vecinos temen que el ruido afecte su descanso. La alcaldía aseguró que revisará el cambio después de un mes.')
T2 = ('El agua canta en la piedra / y la montaña la escucha; / yo, sentado en la orilla, / aprendo a ser como ella.')
T3 = ('Marta llegó a la estación a las cinco. Primero compró su boleto; después buscó un asiento junto a la ventana. '
      'Al final, cuando el bus arrancó, se dio cuenta de que había olvidado su bolsa en la sala de espera.')
T4 = ('Informe de lectura, abril. De 30 estudiantes, 24 completaron el cuestionario (80 por ciento). '
      'La causa principal de no completarlo fue la falta de conexión a internet. Se recomienda entregar versiones impresas.')

SEMANA = {
 'num': '18', 'unidad': 'II',
 'unidadNombre': UNIDAD2,
 'indicadorCorto': 'Indicadores 3.1 a 3.3',
 'competencia': {'n': 'Competencia 3 · CNB', 't': COMP3},
 'indicador': {'n': 'Indicadores de logro 3.1, 3.2 y 3.3', 't': 'Utiliza destrezas de lectura, habilidades lectoras apropiadas para textos de diversa índole y comprende textos de literatura hispanoamericana y juvenil.'},
 'seccion': {
   'unidadCorta': 'Integración',
   'titulo': 'Integración de comprensión lectora y análisis literario · Evaluación de la Unidad II',
   'sub': 'Repasa lo que aprendiste en la Unidad II: estrategias lectoras, niveles de comprensión, tipos de texto, géneros y épocas literarias. Cierra la unidad con tu síntesis y tu prueba.',
   'contenidos': 'Competencia 3 · Indicadores 3.1 a 3.3. Síntesis de estrategias lectoras, niveles de comprensión, tipos de texto, géneros literarios y épocas de la literatura de América y Guatemala. Evaluación de la Unidad II.',
   'sincronica': 'Sesión en vivo: repaso guiado y resolución de dudas antes de la prueba.',
   'evaluacion': 'Síntesis integradora en la guía en PDF más la Evaluación de la Unidad II en Moodle (prueba de comprensión lectora de 20 preguntas). Valores en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Repaso de la Unidad II',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 18 · Cápsula audiovisual', 'sub': 'Repaso de la Unidad II',
    'l1': 'Lo que ya', 'l2': 'sabes leer', 'tag': 'Estrategias, niveles, géneros y épocas', 'emo': '🏁', 'bolas': 7,
    'voz': 'Llegaste al final de la Unidad II. Hoy repasaremos lo esencial para que presentes tu prueba con confianza.'},
   {'tipo': 'tarjetas', 'titulo': 'Estrategias y niveles', 'sub': 'Leer para comprender.',
    'cards': [['🔮', 'Antes de leer', 'Predice a partir', 'del título'], ['🔍', 'Durante', 'Confirma y subraya', 'lo esencial'], ['🧾', 'Después', 'Sintetiza y haz', 'un mapa de ideas'], ['🪜', 'Niveles', 'Literal, argumentativo', 'e inferencial']],
    'voz': 'Recuerda: antes de leer, predice. Durante la lectura, confirma y subraya lo esencial. Después, sintetiza y haz un mapa de ideas. Y comprende en tres niveles: literal e interpretativo, argumentativo, e inferencial y propositivo.'},
   {'tipo': 'tarjetas', 'titulo': 'Textos, géneros y épocas', 'sub': 'Lo que vimos.',
    'cards': [['🧾', 'Textos funcionales', 'Informe, reseña,', 'ensayo y artículo'], ['🎭', 'Géneros', 'Lírico, narrativo', 'y dramático'], ['⏳', 'Épocas', 'Prehispánica, colonial,', 'siglo diecinueve y actual'], ['🇬🇹', 'Cuatro pueblos', 'Maya, ladino,', 'garífuna y xinka']],
    'voz': 'También viste los textos funcionales, como el informe, la reseña, el ensayo y el artículo; los tres géneros literarios; las cuatro épocas de la literatura de América; y las voces de los cuatro pueblos de Guatemala.'},
   {'tipo': 'metodo', 'titulo': 'Cómo prepararte para la prueba', 'sub': 'Cuatro pasos.', 'nota': 'La prueba tiene textos cortos: lee con calma.',
    'pasos': [['📖', 'Lee el texto'], ['❓', 'Lee la pregunta'], ['🔎', 'Busca la pista'], ['✅', 'Elige y revisa']],
    'voz': 'En la prueba habrá textos cortos con preguntas. Primero lee el texto con calma. Luego lee la pregunta. Busca la pista en el texto. Y finalmente elige tu respuesta y revísala antes de continuar.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Para la prueba hay que memorizar', 'sub': 'Se trata de comprender.', 'emo': '🧠',
    'mito': ['Para la prueba', 'hay que memorizar todo.'],
    'evid': [['🧩', 'Se evalúa la comprensión', 'con textos nuevos.'], ['🗺️', 'Un mapa de ideas ayuda', 'más que repetir de memoria.']],
    'voz': 'Un mito común es creer que para la prueba hay que memorizar todo. Falso. Se evalúa la comprensión con textos nuevos, y un mapa de ideas ayuda más que repetir de memoria.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Cierra la Unidad II.',
    'ruta': [['📄', 'Lectura: un día de lectura'], ['💻', 'Guía: síntesis integradora'], ['📝', 'Prueba de la Unidad II']],
    'frase': 'Lee con calma y confía en lo que sabes', 'emo': '🏁',
    'voz': 'Esta semana leerás un texto integrador, harás tu síntesis y presentarás la prueba de la Unidad II. Lee con calma y confía en lo que sabes.'},
  ],
  'fuentes': 'Solé, I. (1992). Estrategias de lectura. Graó; Cassany, D. (2006). Tras las líneas. Anagrama; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'Un día de lectura: texto integrador',
  'sub': 'Una lectura que reúne las estrategias, los niveles y los géneros de la unidad',
  'gancho': 'Sigue a Camila durante un día lleno de lecturas y descubre cuántas destrezas de la Unidad II usa sin darse cuenta. (Situación ficticia con fines didácticos.)',
  'bloques': [
   ['Por la mañana: un aviso', '<p>Camila ve un aviso en la tienda: «Desde mañana, la panadería abrirá a las cinco». Antes de leerlo completo, <b>predice</b> que hablará de un horario. Al leerlo, <b>confirma</b> su predicción y subraya el dato clave. En el <b>nivel literal</b>, identifica la hora; en el <b>interpretativo</b>, explica que significa que habrá pan más temprano; en el <b>inferencial</b>, deduce que probablemente muchos trabajadores compran pan antes de irse a laborar.</p>'],
   ['Al mediodía: un informe', '<p>En su trabajo debe leer un <b>informe</b> de ventas. Sabe que es un texto funcional: presenta datos y resultados con lenguaje objetivo. Subraya las cifras, anota las conclusiones y hace un <b>mapa de ideas</b> para explicarlo a su jefe en pocos minutos. Identifica el <b>tema</b> (las ventas del mes), la <b>idea principal</b> (las ventas subieron) y las <b>ideas secundarias</b> (por producto y por semana).</p>'],
   ['Por la tarde: una canción y un poema', '<p>De regreso a casa escucha una canción cuya letra habla de una madre que espera. Reconoce el <b>género lírico</b>: se expresa un sentimiento en verso, con una <b>metáfora</b> («tus manos son nido»). En su casa, su hija le lee un cuento en el que un narrador cuenta las aventuras de un gato: es el <b>género narrativo</b>.</p>'],
   ['Por la noche: una leyenda familiar', '<p>Su abuelo le cuenta una leyenda sobre el cerro de la comunidad. Camila comprende que la <b>tradición oral</b> es literatura, aunque no esté escrita, y que transmite valores y memoria. Decide anotarla con permiso de su abuelo para compartirla en el foro del curso.</p>'],
  ],
  'bloques2': [
   ['Lo que Camila aplicó', '<p>En un solo día, Camila usó la <b>predicción</b> y la <b>confirmación</b>, el <b>subrayado</b> y el <b>mapa de ideas</b>, los <b>tres niveles</b> de comprensión, la distinción entre textos <b>funcionales</b> y <b>literarios</b>, y el reconocimiento de <b>géneros</b> y de <b>tradición oral</b>. Todo eso es lo que has practicado en la Unidad II.</p>'],
   ['Cómo repasar', '<p>Para repasar, no releas todo: haz un <b>cuadro de síntesis</b> con cinco columnas (estrategias, niveles, tipos de texto, géneros, épocas), escribe en cada una lo más importante con tus palabras y ponte ejemplos. Después, practica con textos breves: lee, predice, busca la idea principal, responde preguntas de los tres niveles y valora con razones.</p>'],
   ['Consejos para la prueba', '<p>1) Lee el texto completo antes de las preguntas. 2) Busca la pista en el texto antes de elegir. 3) Descarta las opciones que contradicen el texto. 4) Si dudas, marca y vuelve después. 5) Revisa tus respuestas al final. Respira y administra tu tiempo.</p>'],
   ['Por qué importa en tu vida', '<p>Leer con estrategia y criterio te ayuda en el estudio, el trabajo y la vida diaria. Lo que aprendiste en esta unidad te servirá cada vez que leas un aviso, un contrato, una noticia o un cuento.</p>'],
  ],
  'linea': [['Antes de leer', 'Predice'], ['Mientras lees', 'Confirma y subraya'], ['Después', 'Sintetiza y valora'], ['Prueba', 'Aplica con textos nuevos']],
  'preguntas': [
   'Menciona tres destrezas lectoras que usó Camila durante su día.',
   '¿Qué diferencia hay entre un informe y una canción?',
   'Explica cómo harías un cuadro de síntesis de la Unidad II.',
   'Escribe una duda que quieras resolver antes de la prueba.'],
  'fuentes': 'Situación ficticia elaborada con fines didácticos. Marco teórico: Solé (1992), Estrategias de lectura; Cassany (2006), Tras las líneas.',
 },

 'guia': {
  'titulo': 'Síntesis integradora de la Unidad II',
  'minProduccion': 60,
  'activacion': {
   'titulo': 'lo que ya sabes leer',
   'etiqueta': 'Repaso · Unidad II',
   'html': '<p>En las últimas semanas aprendiste a leer con estrategia, a comprender en tres niveles, a distinguir tipos de texto y géneros literarios, y a recorrer la literatura de América y de Guatemala. Hoy reunirás todo en una [[síntesis integradora|Resumen que reúne y relaciona los conceptos principales de una unidad.]] para prepararte con calma.</p>'
           '<p>Completa las actividades, arma tu cuadro de síntesis y luego presenta la prueba de la unidad en Moodle.</p>',
  },
  'diag': {
   'items': [
    {'t': 'Predecir antes de leer ayuda a comprender mejor.', 'v': 'V', 'e': 'Activa los saberes previos.'},
    {'t': 'Un informe es un texto literario.', 'v': 'F', 'e': 'Es un texto funcional.'},
    {'t': 'La tradición oral no es literatura porque no está escrita.', 'v': 'F', 'e': 'Es literatura oral.'},
    {'t': 'Una inferencia se apoya en pistas del texto.', 'v': 'V', 'e': 'No es adivinar.'}],
   'pregunta': 'Antes de repasar: ¿qué tema de la Unidad II sientes que dominas más y cuál menos?'},
  'modulos': [
   {'tipo': 'tabla', 'titulo': 'Cuadro de síntesis de la Unidad II', 'intro': 'Filtra por tema y repasa lo esencial.',
    'cols': ['Tema', 'Concepto clave', 'Lo más importante', 'Ejemplo'], 'filtroCol': 0,
    'filas': [
     ['Estrategias', 'Predicción y confirmación', 'Antes, durante y después de leer', 'Predecir a partir del título'],
     ['Estrategias', 'Tema e idea principal', 'El tema es de qué trata; la idea principal es lo central', 'Reciclaje en el hogar'],
     ['Niveles', 'Literal, argumentativo e inferencial', 'Del dato escrito a la propuesta', 'Qué pasaría si…'],
     ['Textos', 'Funcionales y literarios', 'Cada uno tiene un propósito', 'Informe y poema'],
     ['Géneros', 'Lírico, narrativo y dramático', 'Cada uno cuenta de forma distinta', 'Poema, cuento y teatro'],
     ['Épocas', 'Prehispánica a contemporánea', 'El contexto influye en la intención', 'Popol Vuh y Asturias']]},
   {'tipo': 'tarjetas', 'titulo': 'Repaso rápido', 'intro': 'Toca cada tarjeta para repasar.',
    'cards': [
     {'n': 'Estrategias lectoras', 'ico': '🔮', 'html': '<p>Predecir, confirmar, subrayar, sintetizar y hacer un mapa de ideas.</p>'},
     {'n': 'Niveles de comprensión', 'ico': '🪜', 'html': '<p>Literal e interpretativo, argumentativo, inferencial y propositivo.</p>'},
     {'n': 'Géneros y figuras', 'ico': '🎭', 'html': '<p>Lírico, narrativo y dramático. Comparación, metáfora, personificación e hipérbole.</p>'},
     {'n': 'Literatura de Guatemala', 'ico': '🇬🇹', 'html': '<p>Cuatro pueblos: maya, ladino, garífuna y xinka. La tradición oral es literatura.</p>'}]},
   {'tipo': 'lectura', 'titulo': 'Texto de práctica',
    'html': '<p><i>%s</i></p><p>Léelo y responde: ¿cuál es el tema? ¿Qué se puede inferir? ¿Qué propondrías?</p>' % T1},
   {'tipo': 'acordeon', 'titulo': 'Consejos para la prueba', 'intro': 'Abre cada consejo.',
    'items': [
     {'t': 'Lee el texto antes de las preguntas', 'html': '<p>Así sabes de qué trata y evitas confundirte.</p>'},
     {'t': 'Busca la pista en el texto', 'html': '<p>Cada respuesta se apoya en algo que el texto dice o sugiere.</p>'},
     {'t': 'Revisa y administra tu tiempo', 'html': '<p>Si dudas, marca la pregunta y vuelve al final. Revisa antes de enviar.</p>'}]},
  ],
  'glosario': [
   ['Predicción', 'Anticipar de qué tratará un texto.'],
   ['Idea principal', 'Lo más importante que dice el texto sobre el tema.'],
   ['Inferencia', 'Conclusión probable deducida de pistas.'],
   ['Texto funcional', 'Texto que informa, explica o persuade.'],
   ['Género lírico', 'Género que expresa sentimientos, generalmente en verso.'],
   ['Tradición oral', 'Relatos y saberes transmitidos hablando.'],
   ['Síntesis', 'Resumen con las propias palabras.']],
  'pausa': 'elige un tema de la Unidad II que te cueste. ¿Cómo lo explicarías con un ejemplo de tu vida?',
  'practicaA': {'titulo': 'Actividad A · Repaso con el texto de práctica', 'intro': 'Lee el texto del mercado y responde.', 'tipo': 'op',
   'items': [
    {'c': '¿A partir de cuándo abrirá el mercado desde las seis?', 'o': ['Desde la próxima semana', 'Desde el próximo año', 'Desde mañana', 'No lo dice'], 'k': 0, 'e': 'Dato literal.'},
    {'c': '¿Por qué cambió la alcaldía el horario?', 'o': ['Porque faltaba mercadería', 'Porque los comerciantes llegan temprano a recibir productos', 'Por una multa', 'Por el clima'], 'k': 1, 'e': 'Dato literal.'},
    {'c': 'El tema del texto es…', 'o': ['el cambio de horario del mercado', 'una receta', 'un poema', 'el clima'], 'k': 0, 'e': 'Trata de un cambio de horario.'},
    {'c': 'Una inferencia posible es que…', 'o': ['la alcaldía está dispuesta a revisar la medida', 'el mercado cerrará para siempre', 'nadie vive cerca', 'los comerciantes están de vacaciones'], 'k': 0, 'e': 'Dice que revisará el cambio después de un mes.'},
    {'c': 'El texto es de tipo…', 'o': ['literario', 'funcional', 'dramático', 'lírico'], 'k': 1, 'e': 'Informa un cambio.'},
    {'c': 'Opinar «el cambio es injusto porque afecta el descanso de los vecinos» corresponde al nivel…', 'o': ['literal', 'argumentativo', 'ortográfico', 'descriptivo'], 'k': 1, 'e': 'Opina con razones.'}]},
  'practicaB': {'titulo': 'Actividad B · Repaso de conceptos', 'intro': 'Clasifica cada ejemplo en el tema de la unidad al que pertenece.', 'tipo': 'clasif',
   'categorias': ['Estrategia lectora', 'Tipo de texto o género', 'Época o pueblo'],
   'items': [
    {'t': 'Predecir de qué tratará un texto', 'k': 'Estrategia lectora', 'e': 'Es una estrategia.'},
    {'t': 'Hacer un mapa de ideas', 'k': 'Estrategia lectora', 'e': 'Es una forma de sintetizar.'},
    {'t': 'Informe', 'k': 'Tipo de texto o género', 'e': 'Texto funcional.'},
    {'t': 'Género narrativo', 'k': 'Tipo de texto o género', 'e': 'Es un género literario.'},
    {'t': 'Reseña', 'k': 'Tipo de texto o género', 'e': 'Texto funcional.'},
    {'t': 'Época colonial', 'k': 'Época o pueblo', 'e': 'Es una época literaria.'},
    {'t': 'Pueblo garífuna', 'k': 'Época o pueblo', 'e': 'Es uno de los cuatro pueblos de Guatemala.'},
    {'t': 'Subrayado estructural', 'k': 'Estrategia lectora', 'e': 'Es una técnica de lectura.'}]},
  'produccion': [
   'Cuadro de síntesis: completa un cuadro con cinco columnas (estrategias, niveles, tipos de texto, géneros y épocas) con lo más importante de cada una, en tus palabras.',
   'Texto de práctica: escribe el tema, la idea principal, dos ideas secundarias, una inferencia y una propuesta sobre el texto del mercado.',
   'Autoevaluación: escribe tres líneas sobre lo que mejor dominas y lo que repasarás antes de la prueba.'],
  'foro': {'intro': 'En el foro <b>Dudas e ideas clave de la Unidad II</b> compartirás tu duda o tu truco. Prepara aquí tu borrador:', 'pasos': ['Escribe la idea clave o la duda.', 'Explica con qué tema se relaciona.', 'Propón cómo la aclararías.', 'Escribe al menos cuatro líneas.']},
  'metas': ['Integro estrategias, niveles, géneros y épocas.', 'Armo una síntesis con mis palabras.', 'Practico con textos breves.', 'Me preparo para la prueba.'],
 },

 'foro': {'titulo': 'Dudas e ideas clave de la Unidad II',
  'pregunta': '¿Qué idea clave de la Unidad II te parece más importante y qué duda quieres resolver antes de la prueba?',
  'pasos': ['Escribe la idea o la duda.', 'Explica con qué tema se relaciona.', 'Propón cómo podrías aclararla.'],
  'extension': 'Tu respuesta debe tener al menos 4 líneas.',
  'despues': 'responde la duda de un compañero con tus propias palabras.'},

 'evidencia': {'titulo': 'Evidencia Semana 18', 'puntos': 10, 'tipo': 'Síntesis integradora',
  'producto': 'la síntesis integradora de la Unidad II (cuadro de cinco columnas, análisis del texto de práctica y autoevaluación), que vale 10 puntos; la prueba de la unidad en Moodle vale 20.',
  'rubrica': [['Cuadro de síntesis completo y correcto', '4 pts', '2-3 pts', '0-1 pts'], ['Análisis del texto de práctica (tema, idea, inferencia y propuesta)', '3 pts', '2 pts', '0-1 pts'], ['Autoevaluación honesta con plan de repaso', '2 pts', '1 pt', '0 pts'], ['Redacción propia y prácticas resueltas', '1 pt', '0.5 pts', '0 pts']]},

 'quiz': {'nombre': 'Evaluación Unidad II · Prueba de comprensión lectora', 'puntos': 20,
  'nota': '20 preguntas, 1 punto cada una, un solo intento. Vale 20 puntos (valor provisional).',
  'preguntas': [
   mc(tx(T1, '¿A partir de cuándo abrirá el mercado desde las seis de la mañana?'), 'A partir de la próxima semana', 'Correcto: dato literal.', [('A partir del próximo mes', 'El texto dice «la próxima semana».'), ('Desde hoy', 'El texto dice que será desde la próxima semana.')], 0),
   mc(tx(T1, '¿Qué idea expresa mejor el tema principal del texto?'), 'El cambio de horario del mercado y sus razones', 'Correcto.', [('La historia del mercado', 'No se cuenta la historia del mercado.'), ('Las ventas del mercado', 'No se hablan de ventas.')], 1),
   mc(tx(T1, 'Una inferencia razonable a partir del texto es que…'), 'La alcaldía está dispuesta a revisar la medida', 'Correcto: dice que revisará el cambio después de un mes.', [('El mercado cerrará definitivamente', 'El texto no dice eso.'), ('Nadie vive cerca del mercado', 'Algunos vecinos opinan, por lo que hay vecinos.')], 2),
   mc(tx(T1, '¿Cuál de las siguientes frases es un juicio valorativo con razón?'), 'Creo que el cambio es razonable porque ayuda a los comerciantes, aunque debe cuidarse el descanso de los vecinos', 'Correcto: valora con razones.', [('El mercado es bonito', 'Es una opinión sin razones.'), ('Abrirá a las seis', 'Es un dato, no una valoración.')], 0),
   mc(tx(T2, '¿A qué género literario pertenece el texto?'), 'Lírico', 'Correcto: expresa un sentimiento en verso.', [('Narrativo', 'No cuenta una historia con narrador y personajes.'), ('Dramático', 'No está escrito para representarse.')], 1),
   mc(tx(T2, '«El agua canta en la piedra» es un ejemplo de…'), 'Personificación', 'Correcto: el agua «canta» como una persona.', [('Hipérbole', 'No exagera.'), ('Comparación', 'No usa «como» para comparar.')], 2),
   mc(tx(T2, '¿Cuál es el tema del poema?'), 'La naturaleza y lo que enseña', 'Correcto.', [('Un viaje en bus', 'No habla de un viaje.'), ('Un informe de ventas', 'No es un informe.')], 0),
   mc(tx(T3, '¿Qué hizo Marta después de comprar su boleto?'), 'Buscó un asiento junto a la ventana', 'Correcto: secuencia de eventos.', [('Olvidó su bolsa', 'Eso ocurrió al final.'), ('Llegó a la estación', 'Eso ocurrió antes de comprar el boleto.')], 1),
   mc(tx(T3, 'Es probable que Marta, al darse cuenta de que olvidó su bolsa, se sienta…'), 'Preocupada', 'Correcto: es una inferencia razonable.', [('Muy tranquila', 'No hay pistas de tranquilidad.'), ('Aburrida', 'No hay pistas de aburrimiento.')], 2),
   mc(tx(T3, '¿A qué género pertenece el texto?'), 'Narrativo', 'Correcto: tiene narrador y personaje.', [('Lírico', 'No expresa un sentimiento en verso.'), ('Dramático', 'No está en diálogos.')], 0),
   mc(tx(T4, '¿Qué tipo de texto es?'), 'Informe', 'Correcto: presenta datos y resultados.', [('Poema', 'No busca belleza.'), ('Reseña', 'No valora una obra.')], 0),
   mc(tx(T4, '¿Qué porcentaje de estudiantes completó el cuestionario?'), '80 por ciento', 'Correcto: dato literal.', [('24 por ciento', '24 es el número de estudiantes.'), ('30 por ciento', '30 es el total de estudiantes.')], 1),
   mc(tx(T4, '¿Cuál fue la principal causa de que no lo completaran?'), 'La falta de conexión a internet', 'Correcto.', [('La falta de tiempo', 'El texto no lo dice.'), ('La dificultad del cuestionario', 'El texto no lo dice.')], 2),
   mc('Anticipar de qué tratará un texto antes de leerlo, a partir del título y las imágenes, se llama…', 'Predicción', 'Correcto.', [('Síntesis', 'La síntesis resume después de leer.'), ('Regresión', 'La regresión es volver atrás al leer.')], 0),
   mc('La idea principal de un texto es…', 'Lo más importante que dice sobre el tema', 'Correcto.', [('El título del texto', 'El título no siempre expresa la idea principal.'), ('Un ejemplo que apoya el texto', 'Eso es una idea secundaria.')], 1),
   mc('Opinar con razones sobre lo que dice un texto corresponde al nivel…', 'Argumentativo', 'Correcto.', [('Literal', 'El literal localiza datos escritos.'), ('Ortográfico', 'No es un nivel de comprensión.')], 2),
   mc('Un texto que resume y valora una obra es una…', 'Reseña', 'Correcto.', [('Descripción científica', 'Esta explica un fenómeno.'), ('Acotación', 'Es una indicación teatral.')], 0),
   mc('El Popol Vuh pertenece a la época…', 'Prehispánica', 'Correcto: recoge una tradición anterior a la colonia.', [('Contemporánea', 'No es del siglo XX.'), ('Colonial', 'Recoge una tradición anterior.')], 0),
   vf('La tradición oral, aunque no esté escrita, es literatura.', True, 'Correcto.', 'Incorrecto: la tradición oral es una forma de literatura.'),
   vf('Leer más rápido siempre mejora la comprensión.', False, 'Correcto: lo importante es comprender; la velocidad se ajusta al texto.', 'Incorrecto: leer rápido no siempre mejora la comprensión.'),
  ]},
}
