UNIDAD3 = 'Normativa ortográfica y proceso de redacción'
COMP4 = 'Elabora diferentes tipos de textos, siguiendo la normativa del idioma, para los que selecciona la estructura adecuada a sus intenciones comunicativas.'
IND44 = 'Tilda las palabras que así lo requieren en los textos que escribe.'

SINTILDE = ('Tu amigo dijo que el vendria si tu lo invitabas. No se que quieres, pero si vienes, trae te para todos. Mi hermano comio con la familia del pais vecino.')

SEMANA = {
 'num': '26', 'unidad': 'III',
 'unidadNombre': UNIDAD3,
 'indicadorCorto': 'Indicador 4.4',
 'competencia': {'n': 'Competencia 4 · CNB', 't': COMP4},
 'indicador': {'n': 'Indicador de logro 4.4', 't': IND44},
 'seccion': {
   'unidadCorta': 'Casos especiales',
   'titulo': 'Diptongos, triptongos, hiatos, tilde diacrítica y tilde enfática',
   'sub': 'Hay vocales que comparten sílaba y vocales que se separan; hay palabras iguales que solo se distinguen por la tilde. Aprende los casos especiales y resuelve el desafío.',
   'contenidos': 'Competencia 4 · Indicador 4.4. Diptongos, triptongos e hiatos. Tilde diacrítica en monosílabos (tú/tu, él/el, mí/mi, sí/si, té/te, sé/se, más/mas). Tilde enfática en interrogativos y exclamativos.',
   'sincronica': 'Sesión en vivo: desafío de hiatos y diacríticos por equipos.',
   'evaluacion': 'Guía en PDF con el desafío completado (escala de rango). Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Vocales juntas y tildes que distinguen',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 26 · Cápsula audiovisual', 'sub': 'Casos especiales de acentuación',
    'l1': 'Vocales juntas,', 'l2': 'tildes que distinguen', 'tag': 'Diptongo · Hiato · Diacrítica', 'emo': '🔤', 'bolas': 7,
    'voz': 'Hay vocales que viajan juntas en una sola sílaba y otras que se separan. Y hay palabras iguales que solo se distinguen por una tilde. Hoy aprenderás estos casos especiales.'},
   {'tipo': 'tarjetas', 'titulo': 'Vocales juntas', 'sub': 'Tres casos.',
    'cards': [['🤝', 'Diptongo', 'Dos vocales en una', 'sílaba: aire, cielo'], ['👥', 'Triptongo', 'Tres vocales en una', 'sílaba: estudiáis'], ['✂️', 'Hiato', 'Dos vocales en', 'sílabas: poeta, día']],
    'voz': 'En el diptongo, dos vocales forman una sola sílaba, como aire y cielo. En el triptongo, tres vocales forman una sílaba, como estudiáis. En el hiato, dos vocales se separan en sílabas distintas, como poeta y día.'},
   {'tipo': 'comparar', 'titulo': 'Diptongo y hiato con tilde', 'sub': 'La vocal cerrada tónica rompe el diptongo.',
    'izq': {'emo': '🤝', 't': 'Diptongo', 'items': ['cuidado', 'cielo', 'Se lee en una sílaba']},
    'der': {'emo': '✂️', 't': 'Hiato con tilde', 'items': ['día, río, país', 'La tilde rompe el diptongo', 'Siempre lleva tilde']}, 'vs': 'VS',
    'voz': 'Cuando una vocal cerrada, la i o la u, es la que suena más fuerte junto a una vocal abierta, se rompe el diptongo y se forma un hiato. Ese hiato siempre lleva tilde, como en día, río y país.'},
   {'tipo': 'tarjetas', 'titulo': 'Tilde diacrítica', 'sub': 'Distingue palabras iguales.',
    'cards': [['🙋', 'tú / tu', 'Tú eres amable.', 'Tu casa es linda.'], ['👤', 'él / el', 'Él canta.', 'El perro corre.'], ['☕', 'té / te', 'Tomo té.', 'Te llamo.'], ['✅', 'sí / si', 'Sí, voy.', 'Si llueve, nos vamos.']],
    'voz': 'La tilde diacrítica distingue palabras que se escriben igual. Tú con tilde es pronombre, tu sin tilde indica posesión. Él con tilde es pronombre, el sin tilde es artículo. Té con tilde es la bebida, te sin tilde es pronombre. Sí con tilde afirma, si sin tilde condiciona.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Qué y que se escriben igual', 'sub': 'La tilde enfática marca preguntas y exclamaciones.', 'emo': '❓',
    'mito': ['Qué y que', 'son la misma palabra.'],
    'evid': [['❓', 'Con tilde: preguntas', 'y exclamaciones.'], ['🔗', 'Sin tilde: une', 'ideas en la oración.']],
    'voz': 'Un mito común es creer que qué y que son la misma palabra. Falso. Con tilde se usa en preguntas y exclamaciones, como en qué quieres. Sin tilde une ideas en la oración, como en dijo que vendría.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora, a resolver el desafío.',
    'ruta': [['📄', 'Lectura: casos especiales'], ['💻', 'Guía: pares con tilde'], ['🎮', 'Gimnasio: hiatos y diacríticos']],
    'frase': 'Distingue con una tilde', 'emo': '🔤',
    'voz': 'Esta semana leerás los casos especiales, resolverás pares con tilde y completarás el desafío del gimnasio mental. Distingue con una tilde.'},
  ],
  'fuentes': 'Real Academia Española y ASALE (2010). Ortografía de la lengua española; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'Casos especiales de acentuación',
  'sub': 'Una lectura sobre diptongos, hiatos y tildes que distinguen palabras',
  'gancho': 'Además de las reglas generales, hay casos especiales de tildación que conviene dominar. (Según la Ortografía de la RAE.)',
  'bloques': [
   ['Diptongo', '<p>El <b>diptongo</b> es la unión de dos vocales en una sola sílaba. Se forma con una abierta (a, e, o) y una cerrada (i, u), o con dos cerradas distintas: <b>ai</b>re, <b>cie</b>lo, <b>cui</b>dado, <b>bue</b>no, <b>ciu</b>dad. Se tilda según las reglas generales, y la tilde va sobre la vocal abierta: camión, también, después.</p>'],
   ['Triptongo', '<p>El <b>triptongo</b> es la unión de tres vocales en una sílaba: cerrada + abierta + cerrada. Ejemplos: <b>estudiáis</b>, <b>buey</b>, <b>Uruguay</b>. La tilde, si corresponde, va sobre la vocal abierta: estudiáis.</p>'],
   ['Hiato', '<p>El <b>hiato</b> es la unión de dos vocales en sílabas distintas. Hay dos clases: <b>vocal abierta + vocal abierta</b> (po-e-ta, le-er, ca-os), que se tildan por las reglas generales; y <b>vocal cerrada tónica + abierta</b> (o al revés), como dí-a, rí-o, pa-ís, ma-íz, ba-úl, que <b>siempre llevan tilde</b>.</p>'],
   ['Tilde diacrítica', '<p>La <b>tilde diacrítica</b> distingue palabras iguales de distinto significado: <b>tú</b> (pronombre) / <b>tu</b> (posesivo); <b>él</b> / <b>el</b> (artículo); <b>mí</b> / <b>mi</b>; <b>sí</b> (afirmación) / <b>si</b> (condición); <b>té</b> (bebida) / <b>te</b>; <b>sé</b> (saber o ser) / <b>se</b>; <b>dé</b> (verbo dar) / <b>de</b>; <b>más</b> / <b>mas</b>.</p>'],
  ],
  'bloques2': [
   ['Tilde enfática', '<p>La <b>tilde enfática</b> se usa en las palabras <b>qué, cómo, dónde, cuándo, quién, cuál, cuánto</b> cuando son interrogativas o exclamativas, directas o indirectas: «¿Qué quieres?», «¡Cómo llueve!», «No sé dónde vive». Sin tilde, esas palabras unen ideas: «Dijo que vendría», «Vive donde nació».</p>'],
   ['Un texto sin tildes', '<p>Observa: <i>%s</i> Versión corregida: «Tu amigo dijo que él vendría si tú lo invitabas. No sé qué quieres, pero si vienes, trae té para todos. Mi hermano comió con la familia del país vecino».</p>' % SINTILDE],
   ['Errores frecuentes', '<p>Escribir «dia» por «día», «pais» por «país», «tu» por «tú», «mas» por «más», «que» por «qué» en una pregunta, o poner tilde en «solo» y «este» (la RAE ya no lo exige). Revisa cada palabra con la pregunta: ¿qué significa aquí?</p>'],
   ['Por qué importa en tu vida', '<p>«Tu» y «tú», «sé» y «se» cambian el sentido de una frase. Una tilde bien puesta evita malentendidos en mensajes, solicitudes y trabajos.</p>'],
  ],
  'linea': [['Diptongo', 'Dos vocales, una sílaba'], ['Triptongo', 'Tres vocales, una sílaba'], ['Hiato', 'Dos vocales, dos sílabas'], ['Diacrítica', 'Distingue palabras iguales']],
  'preguntas': [
   'Explica la diferencia entre diptongo y hiato con dos ejemplos de cada uno.',
   'Escribe una oración con «tú» y otra con «tu».',
   'Corrige y justifica: «No se que quieres».',
   'Explica por qué «día» lleva tilde y «cielo» no.'],
  'fuentes': 'Ejemplos elaborados con fines didácticos. Marco teórico: RAE y ASALE (2010), Ortografía de la lengua española.',
 },

 'guia': {
  'titulo': 'Contraste de pares con tilde',
  'minProduccion': 60,
  'activacion': {
   'titulo': 'una tilde que cambia el sentido',
   'etiqueta': 'Saberes previos · acentuación',
   'html': '<p>«Tú sabes» y «tu sabes» no significan lo mismo, aunque suenen igual. La [[tilde diacrítica|Tilde que distingue palabras iguales que tienen significados o funciones distintas.]] es una de las formas más eficaces de evitar malentendidos.</p>'
           '<p>Hoy contrastarás pares de palabras y practicarás los hiatos en un desafío.</p>',
  },
  'diag': {
   'items': [
    {'t': '«Día» es un hiato y siempre lleva tilde.', 'v': 'V', 'e': 'La i tónica rompe el diptongo.'},
    {'t': '«Cielo» es un hiato.', 'v': 'F', 'e': 'Es un diptongo: cie-lo.'},
    {'t': '«Te» con tilde es la bebida.', 'v': 'F', 'e': 'La bebida es «té»; «te» es pronombre.'},
    {'t': '«Qué» lleva tilde en las preguntas.', 'v': 'V', 'e': 'Es una tilde enfática.'}],
   'pregunta': 'Antes de estudiar: ¿qué par de palabras (tú y tu, sí y si…) te confunde más?'},
  'modulos': [
   {'tipo': 'tabla', 'titulo': 'Pares con tilde diacrítica', 'intro': 'Filtra por palabra.',
    'cols': ['Par', 'Con tilde', 'Sin tilde', 'Ejemplo'], 'filtroCol': 0,
    'filas': [
     ['tú / tu', 'Pronombre personal', 'Posesivo', 'Tú cantas. Tu voz es bonita.'],
     ['él / el', 'Pronombre', 'Artículo', 'Él llegó. El libro es nuevo.'],
     ['mí / mi', 'Pronombre', 'Posesivo', 'Es para mí. Mi casa está lejos.'],
     ['sí / si', 'Afirmación o pronombre', 'Condición', 'Sí, voy. Si llueve, no salgo.'],
     ['té / te', 'Bebida', 'Pronombre', 'Tomo té. Te espero.'],
     ['sé / se', 'Verbo saber o ser', 'Pronombre', 'Yo sé. Ella se fue.'],
     ['dé / de', 'Verbo dar', 'Preposición', 'Que dé gracias. Libro de Ana.'],
     ['más / mas', 'Cantidad', 'Pero (poco usada)', 'Quiero más. Lo intenté, mas no pude.']]},
   {'tipo': 'tarjetas', 'titulo': 'Diptongo, triptongo e hiato', 'intro': 'Toca cada tarjeta.',
    'cards': [
     {'n': 'Diptongo', 'ico': '🤝', 'html': '<p>Dos vocales en una sílaba: aire, cielo, cuidado.</p>'},
     {'n': 'Triptongo', 'ico': '👥', 'html': '<p>Tres vocales en una sílaba: estudiáis, Uruguay.</p>'},
     {'n': 'Hiato', 'ico': '✂️', 'html': '<p>Dos vocales en sílabas distintas: poeta, día, país.</p>'},
     {'n': 'Tilde enfática', 'ico': '❓', 'html': '<p>En qué, cómo, dónde, cuándo, quién, cuál en preguntas y exclamaciones.</p>'}]},
   {'tipo': 'lectura', 'titulo': 'Texto sin tildes para corregir',
    'html': '<p><i>%s</i></p><p>Tilda lo que corresponda. Versión posible: «Tu amigo dijo que él vendría si tú lo invitabas. No sé qué quieres, pero si vienes, trae té para todos. Mi hermano comió con la familia del país vecino».</p>' % SINTILDE},
   {'tipo': 'acordeon', 'titulo': 'Trucos', 'intro': 'Abre cada truco.',
    'items': [
     {'t': 'Reemplaza la palabra', 'html': '<p>Si puedes cambiar «tu» por «mi», no lleva tilde. Si es el sujeto («tú cantas»), sí.</p>'},
     {'t': 'Hiato con i o u tónica', 'html': '<p>Si la i o la u suena fuerte junto a otra vocal, siempre lleva tilde: día, baúl.</p>'},
     {'t': 'Pregunta o exclamación', 'html': '<p>Si preguntas o exclamas con qué, cómo, dónde…, lleva tilde.</p>'}]},
  ],
  'glosario': [
   ['Diptongo', 'Dos vocales en una sola sílaba.'],
   ['Triptongo', 'Tres vocales en una sola sílaba.'],
   ['Hiato', 'Dos vocales en sílabas distintas.'],
   ['Tilde diacrítica', 'Tilde que distingue palabras iguales.'],
   ['Tilde enfática', 'Tilde en interrogativos y exclamativos.'],
   ['Vocal abierta', 'a, e, o.'],
   ['Vocal cerrada', 'i, u.']],
  'pausa': 'escribe una oración con «sé» y otra con «se». ¿Qué cambia entre ellas?',
  'practicaA': {'titulo': 'Actividad A · Pares con tilde', 'intro': 'Elige la palabra que completa cada oración.', 'tipo': 'op',
   'items': [
    {'c': '___ casa es grande. (posesivo)', 'o': ['Tú', 'Tu', 'Tù', 'Tuh'], 'k': 1, 'e': 'Posesivo, sin tilde.'},
    {'c': '¿___ vienes? (pregunta sobre el tiempo)', 'o': ['Cuando', 'Cuándo', 'Cúando', 'Cuandó'], 'k': 1, 'e': 'Interrogativo con tilde enfática.'},
    {'c': 'Yo ___ la respuesta. (verbo saber)', 'o': ['se', 'sé', 'sè', 'sée'], 'k': 1, 'e': 'Verbo saber lleva tilde.'},
    {'c': 'Quiero una taza de ___. (bebida)', 'o': ['te', 'té', 'tè', 'thé'], 'k': 1, 'e': 'La bebida lleva tilde.'},
    {'c': '___ llueve, no salimos. (condición)', 'o': ['Sí', 'Si', 'Sì', 'Sii'], 'k': 1, 'e': 'Condición sin tilde.'},
    {'c': '¿Qué palabra lleva tilde por hiato?', 'o': ['vais', 'día', 'cuota', 'aire'], 'k': 1, 'e': 'La i tónica rompe el diptongo.'}]},
  'practicaB': {'titulo': 'Gimnasio mental · Desafío de hiatos y diptongos', 'intro': 'Clasifica cada palabra como diptongo, triptongo o hiato.', 'tipo': 'clasif',
   'categorias': ['Diptongo', 'Triptongo', 'Hiato'],
   'items': [
    {'t': 'aire', 'k': 'Diptongo', 'e': 'ai en una sílaba.'},
    {'t': 'poeta', 'k': 'Hiato', 'e': 'po-e-ta: dos vocales abiertas.'},
    {'t': 'estudiáis', 'k': 'Triptongo', 'e': 'iái en una sílaba.'},
    {'t': 'día', 'k': 'Hiato', 'e': 'dí-a: i tónica y a.'},
    {'t': 'cielo', 'k': 'Diptongo', 'e': 'cie-lo.'},
    {'t': 'país', 'k': 'Hiato', 'e': 'pa-ís: i tónica.'},
    {'t': 'Uruguay', 'k': 'Triptongo', 'e': 'uay en una sílaba.'},
    {'t': 'cuidado', 'k': 'Diptongo', 'e': 'cui-da-do.'}]},
  'produccion': [
   'Texto tildado: reescribe el texto sin tildes del módulo 3 con las tildes correctas.',
   'Pares: escribe cinco pares de oraciones que contrasten «tú/tu», «él/el», «sí/si», «té/te» y «sé/se».',
   'Desafío: anota tu puntaje del gimnasio mental y escribe tres palabras con hiato que debes recordar.'],
  'foro': {'intro': 'En el foro <b>Tilde detective</b> compartirás un par de oraciones. Prepara aquí tu borrador:', 'pasos': ['Escribe un par de palabras iguales con y sin tilde.', 'Escribe una oración con cada una.', 'Explica la diferencia.', 'Escribe al menos tres líneas.']},
  'metas': ['Distingo diptongos, triptongos e hiatos.', 'Uso la tilde diacrítica en monosílabos.', 'Uso la tilde enfática en preguntas.', 'Completo el desafío con buen puntaje.'],
 },

 'foro': {'titulo': 'Tilde detective',
  'pregunta': 'Elige un par de palabras como tú/tu, sé/se o té/te. Escribe una oración con cada una y explica la diferencia.',
  'pasos': ['Escribe el par de palabras.', 'Escribe una oración con cada una.', 'Explica por qué una lleva tilde y la otra no.'],
  'extension': 'Tu aporte debe tener al menos 3 líneas.',
  'despues': 'propón un par distinto a un compañero y escribe una oración de ejemplo.'},

 'evidencia': {'titulo': 'Evidencia Semana 26', 'puntos': 10, 'tipo': 'Desafío completado',
  'producto': 'la guía en PDF con el texto tildado, los cinco pares de oraciones y el desafío del gimnasio mental completado (escala de rango).',
  'rubrica': [['Texto tildado correctamente', '3 pts', '2 pts', '0-1 pts'], ['Pares de oraciones con tilde diacrítica', '3 pts', '2 pts', '0-1 pts'], ['Desafío de hiatos y diptongos completado', '3 pts', '2 pts', '0-1 pts'], ['Prácticas resueltas', '1 pt', '0.5 pts', '0 pts']]},
}
