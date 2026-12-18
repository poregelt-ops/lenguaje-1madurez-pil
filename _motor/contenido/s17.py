UNIDAD2 = 'Estrategias lectoras y literatura hispanoamericana'
COMP3 = 'Desarrolla habilidades lectoras para comprender textos funcionales o literarios.'
IND33 = 'Comprende diferentes textos de literatura hispanoamericana y juvenil.'

CUENTO = ('Dani había vuelto a casa con la cabeza llena de ruido. En el bus nadie hablaba: todos miraban sus teléfonos. '
          'Esa noche recibió un mensaje de voz de su hermana mayor, que trabajaba lejos: «Sé que no te lo digo seguido, pero estoy orgullosa de que sigas estudiando». '
          'Dani lo escuchó cuatro veces. Después apagó el teléfono, abrió su cuaderno y escribió la primera línea de una historia que nunca había contado: la de su familia. '
          'Al día siguiente, en la clase, levantó la mano por primera vez en el año.')

SEMANA = {
 'num': '17', 'unidad': 'II',
 'unidadNombre': UNIDAD2,
 'indicadorCorto': 'Indicador 3.3',
 'competencia': {'n': 'Competencia 3 · CNB', 't': COMP3},
 'indicador': {'n': 'Indicador de logro 3.3', 't': IND33},
 'seccion': {
   'unidadCorta': 'Literatura juvenil',
   'titulo': 'Literatura juvenil hispanoamericana contemporánea y juicio valorativo',
   'sub': 'Hay historias escritas para y sobre jóvenes que hablan de identidad, familia, migración y sueños. Aprende a opinar sobre ellas con razones, no solo con gustos.',
   'contenidos': 'Competencia 3 · Indicador 3.3. Literatura juvenil hispanoamericana contemporánea: temas y rasgos. Análisis crítico de un texto. Juicio valorativo fundamentado: criterios, razones y ejemplos. Ensayo breve de valoración literaria.',
   'sincronica': 'Sesión en vivo: comentario compartido de un cuento juvenil.',
   'evaluacion': 'Ensayo breve de valoración literaria en PDF (rúbrica). Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Opinar con razones sobre lo que lees',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 17 · Cápsula audiovisual', 'sub': 'Literatura juvenil y juicio valorativo',
    'l1': 'Me gustó', 'l2': 'porque…', 'tag': 'Valorar con razones', 'emo': '📖', 'bolas': 7,
    'voz': 'Decir me gustó o no me gustó no es suficiente. Hoy aprenderás a opinar sobre un cuento o una novela juvenil con razones, como lo hace un lector crítico.'},
   {'tipo': 'tarjetas', 'titulo': 'Rasgos de la literatura juvenil', 'sub': 'Historias cercanas a la vida joven.',
    'cards': [['🧑', 'Protagonistas jóvenes', 'Personajes que', 'viven su etapa'], ['💭', 'Temas cercanos', 'Identidad, familia,', 'migración y sueños'], ['🗨️', 'Lenguaje directo', 'Cercano y', 'fácil de seguir']],
    'voz': 'La literatura juvenil suele tener protagonistas jóvenes, temas cercanos como la identidad, la familia, la migración y los sueños, y un lenguaje directo y fácil de seguir. Muchas personas adultas también la disfrutan.'},
   {'tipo': 'comparar', 'titulo': 'Opinión y juicio valorativo', 'sub': 'No es lo mismo.',
    'izq': {'emo': '🙂', 't': 'Opinión simple', 'items': ['Me gustó o no', 'No da razones', 'Es difícil de debatir']},
    'der': {'emo': '⚖️', 't': 'Juicio valorativo', 'items': ['Valora con criterios', 'Da razones y ejemplos', 'Se puede discutir']}, 'vs': 'VS',
    'voz': 'La opinión simple dice me gustó o no me gustó, sin dar razones. El juicio valorativo valora con criterios, da razones y ejemplos del texto, y por eso se puede discutir con respeto.'},
   {'tipo': 'metodo', 'titulo': 'Cómo formular un juicio valorativo', 'sub': 'Cuatro pasos.', 'nota': 'Toda valoración necesita un ejemplo del texto.',
    'pasos': [['📖', 'Describe la obra'], ['🔎', 'Elige criterios'], ['⚖️', 'Valora con razones'], ['🏁', 'Concluye']],
    'voz': 'Para formular un juicio valorativo, primero describe la obra brevemente. Segundo, elige criterios, como la trama, los personajes, el lenguaje y el mensaje. Tercero, valora cada criterio con razones y ejemplos del texto. Y cuarto, concluye con una recomendación.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Criticar es hablar mal de una obra', 'sub': 'La crítica también reconoce lo bueno.', 'emo': '🔎',
    'mito': ['Criticar es', 'hablar mal de la obra.'],
    'evid': [['⚖️', 'Una crítica equilibrada', 'reconoce virtudes y límites.'], ['🎯', 'Se apoya en razones', 'y en ejemplos del texto.']],
    'voz': 'Un mito común es creer que criticar es hablar mal de una obra. Falso. Una crítica equilibrada reconoce virtudes y límites, y se apoya en razones y en ejemplos del texto.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora, a escribir tu ensayo.',
    'ruta': [['📄', 'Lectura: un cuento juvenil'], ['💻', 'Guía: tu juicio valorativo'], ['✍️', 'Evidencia: ensayo breve']],
    'frase': 'Opina con razones y ejemplos', 'emo': '📖',
    'voz': 'Esta semana leerás un cuento juvenil, formularás tu juicio valorativo y escribirás un ensayo breve. Opina con razones y ejemplos.'},
  ],
  'fuentes': 'Cassany, D. (2006). Tras las líneas. Anagrama; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'Un cuento juvenil para valorar',
  'sub': 'Una lectura para analizar un cuento juvenil y practicar el juicio valorativo',
  'gancho': 'Lee el cuento breve «El mensaje de voz» y luego descubre cómo se valora una obra con razones. (Cuento inventado con fines didácticos.)',
  'bloques': [
   ['El cuento: «El mensaje de voz»', '<p><i>%s</i></p>' % CUENTO],
   ['La literatura juvenil', '<p>La <b>literatura juvenil hispanoamericana</b> reúne novelas, cuentos y poemas con personajes jóvenes y temas cercanos a esa etapa: la identidad, la amistad, la familia, la migración, los estudios, el trabajo y los sueños. Autores y autoras de distintos países la han cultivado; por ejemplo, la chilena Isabel Allende escribió una trilogía de aventuras para jóvenes. Aunque se escribe pensando en un público joven, la disfrutan lectores de todas las edades.</p>'],
   ['Análisis crítico del cuento', '<p>Al analizar «El mensaje de voz» podemos fijarnos en: <b>trama</b> (un mensaje de la hermana cambia la actitud de Dani); <b>personajes</b> (Dani, tímido, y su hermana, que lo apoya a distancia); <b>lenguaje</b> (sencillo y cercano); y <b>mensaje</b> (las palabras de apoyo pueden dar valor para empezar). El cuento termina con un gesto pequeño pero significativo: Dani levanta la mano.</p>'],
   ['Qué es un juicio valorativo', '<p>Un <b>juicio valorativo</b> es una opinión razonada sobre una obra. Se apoya en <b>criterios</b> (trama, personajes, lenguaje, mensaje, originalidad), expresa una <b>valoración</b> (fortalezas y debilidades) y la sostiene con <b>razones y ejemplos</b> del texto. Se diferencia de «me gustó» porque se puede discutir y comprobar.</p>'],
  ],
  'bloques2': [
   ['Ejemplo de juicio valorativo', '<p>«“El mensaje de voz” logra emocionar con muy pocos elementos. El personaje de Dani resulta creíble, porque su cambio ocurre en un gesto simple: levantar la mano en clase. El lenguaje sencillo ayuda a que el lector se identifique. Sin embargo, el cuento es tan breve que no explica por qué Dani estaba tan callado antes. Recomiendo leerlo a quienes buscan historias cortas sobre la familia y el estudio.»</p><p>Observa que el juicio tiene criterios (personaje, lenguaje), razones, ejemplos del texto, una debilidad y una recomendación.</p>'],
   ['Cómo estructurar el ensayo breve', '<p>Un <b>ensayo breve de valoración literaria</b> puede tener cuatro párrafos: <b>1) introducción</b> con título, tema y tu tesis (por ejemplo, «la obra logra… pero…»); <b>2) desarrollo con criterios</b>, un párrafo por criterio con razones y ejemplos; <b>3) debilidad o límite</b> de la obra; y <b>4) conclusión</b> con una recomendación.</p>'],
   ['Frases útiles', '<p>«Destaca por…», «resulta convincente porque…», «el ejemplo de… muestra que…», «sin embargo, falta…», «recomiendo esta obra a…». Evita expresiones vagas como «es muy bueno» o «está aburrido» sin explicar por qué.</p>'],
   ['Por qué importa en tu vida', '<p>Valorar con razones sirve para elegir qué leer, para participar en clubes de lectura y foros, para escribir reseñas y para argumentar en cualquier situación. Un lector crítico no acepta ni rechaza algo sin pensarlo.</p>'],
  ],
  'linea': [['Leo', 'Comprendo la historia'], ['Analizo', 'Trama, personajes, lenguaje y mensaje'], ['Valoro', 'Fortalezas y límites con razones'], ['Escribo', 'Ensayo breve con recomendación']],
  'preguntas': [
   '¿Cuál es el tema de «El mensaje de voz» y qué hace cambiar a Dani?',
   'Menciona un criterio de valoración y escribe una razón con un ejemplo del cuento.',
   '¿Qué diferencia hay entre «me gustó» y un juicio valorativo?',
   'Escribe una frase de recomendación del cuento para un compañero.'],
  'fuentes': 'Cuento inventado con fines didácticos. Marco teórico: Cassany (2006), Tras las líneas.',
 },

 'guia': {
  'titulo': 'Tu juicio valorativo',
  'minProduccion': 60,
  'activacion': {
   'titulo': 'más que me gustó o no me gustó',
   'etiqueta': 'Saberes previos · lecturas',
   'html': '<p>Piensa en una película, una canción o un libro que te marcó. Seguro dijiste que te gustó, pero ¿por qué? Cuando das razones y ejemplos, ya estás haciendo un [[juicio valorativo|Opinión razonada sobre una obra, apoyada en criterios, razones y ejemplos del texto.]].</p>'
           '<p>Hoy leerás un cuento juvenil, aprenderás a valorarlo con criterios y prepararás tu ensayo breve.</p>',
  },
  'diag': {
   'items': [
    {'t': 'Un juicio valorativo se apoya en razones y ejemplos del texto.', 'v': 'V', 'e': 'Por eso se puede discutir.'},
    {'t': 'Decir «es muy bueno» sin explicar es un juicio valorativo completo.', 'v': 'F', 'e': 'Falta justificar con razones.'},
    {'t': 'La literatura juvenil trata temas cercanos a la vida joven.', 'v': 'V', 'e': 'Identidad, familia, migración, sueños.'},
    {'t': 'Una crítica solo señala defectos.', 'v': 'F', 'e': 'Reconoce virtudes y límites.'}],
   'pregunta': 'Antes de estudiar: ¿qué libro, película o canción recomendarías a alguien y por qué?'},
  'modulos': [
   {'tipo': 'lectura', 'titulo': 'El cuento: «El mensaje de voz»',
    'html': '<p><i>%s</i></p><p>Léelo dos veces. En la segunda lectura, fíjate en la trama, los personajes, el lenguaje y el mensaje.</p>' % CUENTO},
   {'tipo': 'tabla', 'titulo': 'Criterios para valorar', 'intro': 'Filtra por criterio y mira cómo formular una valoración.',
    'cols': ['Criterio', 'Pregunta guía', 'Frase de valoración', 'Ejemplo con el cuento'], 'filtroCol': 0,
    'filas': [
     ['Trama', '¿Es interesante y coherente?', 'La trama logra… porque…', 'Un mensaje de voz cambia a Dani'],
     ['Personajes', '¿Son creíbles?', 'El personaje resulta convincente porque…', 'Dani cambia con un gesto simple'],
     ['Lenguaje', '¿Es claro y adecuado?', 'El lenguaje sencillo permite…', 'Frases cortas y cercanas'],
     ['Mensaje', '¿Deja una idea valiosa?', 'El mensaje de… se muestra en…', 'El apoyo puede dar valor'],
     ['Originalidad', '¿Aporta algo nuevo?', 'Destaca por…', 'Un final pequeño pero significativo'],
     ['Límites', '¿Qué le falta?', 'Sin embargo, falta…', 'No explica por qué Dani era callado']]},
   {'tipo': 'acordeon', 'titulo': 'Estructura de tu ensayo breve', 'intro': 'Abre cada parte.',
    'items': [
     {'t': 'Introducción', 'html': '<p>Título de la obra, tema y tu tesis: qué valoras en conjunto.</p>'},
     {'t': 'Desarrollo con criterios', 'html': '<p>Un párrafo por criterio, con razones y ejemplos del texto.</p>'},
     {'t': 'Límites y conclusión', 'html': '<p>Una debilidad de la obra y una recomendación final.</p>'}]},
   {'tipo': 'lectura', 'titulo': 'Un ejemplo de juicio valorativo',
    'html': '<p><i>«“El mensaje de voz” logra emocionar con pocos elementos. El personaje de Dani resulta creíble porque su cambio ocurre en un gesto simple: levantar la mano en clase. Sin embargo, el cuento es tan breve que no explica por qué estaba tan callado antes. Recomiendo leerlo a quienes buscan historias cortas sobre la familia y el estudio.»</i></p>'},
  ],
  'glosario': [
   ['Literatura juvenil', 'Obras con temas y personajes cercanos a la juventud.'],
   ['Juicio valorativo', 'Opinión razonada sobre una obra.'],
   ['Criterio', 'Aspecto que se usa para valorar una obra.'],
   ['Tesis', 'Idea central que se defiende en el ensayo.'],
   ['Recomendación', 'Sugerencia final sobre a quién le puede interesar la obra.'],
   ['Ensayo breve', 'Texto corto que expone y defiende una opinión.'],
   ['Lector crítico', 'Quien lee, analiza y valora con razones.']],
  'pausa': 'recuerda el cuento. ¿Qué criterio te parece más fuerte: la trama, el personaje, el lenguaje o el mensaje?',
  'practicaA': {'titulo': 'Actividad A · Literatura juvenil y valoración', 'intro': 'Lee cada pregunta y elige la respuesta correcta.', 'tipo': 'op',
   'items': [
    {'c': 'La literatura juvenil se caracteriza por…', 'o': ['personajes y temas cercanos a la juventud', 'tratar solo temas científicos', 'usar siempre verso', 'no tener personajes'], 'k': 0, 'e': 'Trata temas y personajes cercanos.'},
    {'c': 'Un juicio valorativo debe incluir…', 'o': ['solo «me gustó»', 'criterios, razones y ejemplos', 'solo el resumen', 'solo la biografía del autor'], 'k': 1, 'e': 'Se apoya en razones.'},
    {'c': '«El personaje resulta creíble porque su cambio ocurre en un gesto simple» valora…', 'o': ['la trama', 'los personajes', 'la rima', 'el título'], 'k': 1, 'e': 'Valora al personaje.'},
    {'c': '¿Cuál es una frase vaga que conviene evitar?', 'o': ['«Resulta convincente porque…»', '«Es muy bueno»', '«Sin embargo, falta…»', '«Recomiendo esta obra a…»'], 'k': 1, 'e': 'No da razones.'},
    {'c': 'Una crítica equilibrada…', 'o': ['solo señala defectos', 'reconoce virtudes y límites', 'solo elogia', 'evita opinar'], 'k': 1, 'e': 'Considera ambos aspectos.'},
    {'c': 'La conclusión de un ensayo de valoración suele incluir…', 'o': ['una recomendación', 'una receta', 'una canción', 'una cifra'], 'k': 0, 'e': 'Recomienda la obra.'}]},
  'practicaB': {'titulo': 'Actividad B · ¿Descripción, juicio con razón u opinión sin razón?', 'intro': 'Clasifica cada frase sobre el cuento según su tipo.', 'tipo': 'clasif',
   'categorias': ['Descripción de la obra', 'Juicio con razón', 'Opinión sin razón'],
   'items': [
    {'t': 'Dani recibe un mensaje de voz de su hermana.', 'k': 'Descripción de la obra', 'e': 'Cuenta un hecho.'},
    {'t': 'El cuento es muy bueno.', 'k': 'Opinión sin razón', 'e': 'No explica por qué.'},
    {'t': 'El lenguaje sencillo permite que el lector se identifique con Dani.', 'k': 'Juicio con razón', 'e': 'Valora el lenguaje con una razón.'},
    {'t': 'Al final Dani levanta la mano en clase.', 'k': 'Descripción de la obra', 'e': 'Cuenta un hecho.'},
    {'t': 'No me gustó, me aburrió.', 'k': 'Opinión sin razón', 'e': 'Es una preferencia sin razones.'},
    {'t': 'El cambio de Dani resulta creíble porque ocurre en un gesto simple.', 'k': 'Juicio con razón', 'e': 'Valora un personaje con razón y ejemplo.'},
    {'t': 'La historia es de una familia.', 'k': 'Descripción de la obra', 'e': 'Describe el tema.'},
    {'t': 'Falta explicar por qué Dani estaba callado; eso debilita el cuento.', 'k': 'Juicio con razón', 'e': 'Señala un límite con razón.'}]},
  'produccion': [
   'Ensayo breve de valoración literaria: escribe un ensayo de cuatro párrafos sobre «El mensaje de voz» o sobre otro cuento, novela o canción juvenil que conozcas. Incluye tesis, dos criterios con razones y ejemplos, un límite y una recomendación.',
   'Revisión: marca en tu ensayo dos frases con razones y una frase con ejemplo del texto.',
   'Mini juicio: escribe en tres líneas un juicio valorativo de una película o serie que hayas visto esta semana.'],
  'foro': {'intro': 'En el foro <b>Recomiendo esta obra</b> compartirás una recomendación razonada. Prepara aquí tu borrador:', 'pasos': ['Escribe el título de la obra.', 'Da una razón con un ejemplo.', 'Menciona un límite.', 'Escribe al menos cuatro líneas.']},
  'metas': ['Identifico rasgos de la literatura juvenil.', 'Valoro una obra con criterios.', 'Doy razones y ejemplos.', 'Escribo un ensayo breve de valoración.'],
 },

 'foro': {'titulo': 'Recomiendo esta obra',
  'pregunta': '¿Qué cuento, novela, película o canción juvenil recomendarías a tus compañeros? Fundamenta tu recomendación con razones y un ejemplo.',
  'pasos': ['Indica la obra y su tema.', 'Da una razón con un ejemplo.', 'Menciona un límite y cierra con tu recomendación.'],
  'extension': 'Tu respuesta debe tener al menos 4 líneas.',
  'despues': 'comenta la recomendación de un compañero y dile si te dieron ganas de conocer la obra, explicando por qué.'},

 'evidencia': {'titulo': 'Evidencia Semana 17', 'puntos': 10, 'tipo': 'Ensayo breve',
  'producto': 'el ensayo breve de valoración literaria en PDF, con tesis, criterios, razones, ejemplos, límite y recomendación.',
  'rubrica': [['Tesis clara y criterios de valoración', '3 pts', '2 pts', '0-1 pts'], ['Razones y ejemplos del texto', '3 pts', '2 pts', '0-1 pts'], ['Límite y recomendación', '2 pts', '1 pt', '0 pts'], ['Redacción propia, ortografía y prácticas resueltas', '2 pts', '1 pt', '0 pts']]},
}
