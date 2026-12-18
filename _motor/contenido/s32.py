UNIDAD4 = 'Gramática, léxico, sociolingüística y producción de recursos'
COMP5 = 'Utiliza conceptos elementales de orden fonético, morfológico, semántico y sintáctico en su comunicación oral y escrita.'
IND53 = 'Reconoce el origen de los préstamos lingüísticos usados en su idioma.'

SEMANA = {
 'num': '32', 'unidad': 'IV',
 'unidadNombre': UNIDAD4,
 'indicadorCorto': 'Indicador 5.3',
 'competencia': {'n': 'Competencia 5 · CNB', 't': COMP5},
 'indicador': {'n': 'Indicador de logro 5.3', 't': IND53},
 'seccion': {
   'unidadCorta': 'Historia del español',
   'titulo': 'Historia del español, variedades dialectales y préstamos lingüísticos',
   'sub': 'El español que hablas tiene una historia larga y está lleno de palabras de otros idiomas. Descubre de dónde vienen y cómo cambia de región en región.',
   'contenidos': 'Competencia 5 · Indicador 5.3. Historia del español: del latín al castellano y su llegada a América. Dialecto, sustrato, estrato (adstrato), superestrato y pidgin. Variedades dialectales en Guatemala y América. Préstamos lingüísticos.',
   'sincronica': 'Sesión en vivo: palabras de la comunidad y su origen.',
   'evaluacion': 'Guía en PDF con un glosario de préstamos lingüísticos (lista de cotejo). Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Cómo evolucionó nuestro español',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 32 · Cápsula audiovisual', 'sub': 'Historia del español',
    'l1': 'De dónde viene', 'l2': 'lo que hablas', 'tag': 'Historia, dialectos y préstamos', 'emo': '🗺️', 'bolas': 7,
    'voz': 'El español que hablas tiene una historia larga y está lleno de palabras de otros idiomas. Hoy descubrirás de dónde vienen y cómo cambia de región en región.'},
   {'tipo': 'tarjetas', 'titulo': 'Una historia en cuatro pasos', 'sub': 'De Roma a América.',
    'cards': [['🏛️', 'Latín', 'Llega a la península', 'con Roma'], ['🏰', 'Castellano', 'Surge en Castilla', 'en la Edad Media'], ['⛵', 'América', 'Llega en el siglo', 'quince'], ['🌎', 'Hoy', 'Se habla en muchos', 'países']],
    'voz': 'El español viene del latín, que llegó a la península ibérica con los romanos. En la Edad Media nació el castellano. A finales del siglo quince llegó a América, y hoy se habla en muchos países.'},
   {'tipo': 'tarjetas', 'titulo': 'Palabras de otros idiomas', 'sub': 'Préstamos lingüísticos.',
    'cards': [['🌽', 'Náhuatl', 'chocolate, tomate,', 'aguacate, chile'], ['🕌', 'Árabe', 'aceite, azúcar,', 'almohada, ojalá'], ['🌴', 'Taíno', 'hamaca, huracán,', 'canoa, maíz'], ['💻', 'Inglés', 'fútbol, internet,', 'clic']],
    'voz': 'Del náhuatl vienen chocolate, tomate, aguacate y chile. Del árabe, aceite, azúcar y ojalá. Del taíno, hamaca, huracán y maíz. Y del inglés, fútbol e internet. Esas palabras se llaman préstamos lingüísticos.'},
   {'tipo': 'comparar', 'titulo': 'Sustrato y superestrato', 'sub': 'Cuando las lenguas se encuentran.',
    'izq': {'emo': '⬇️', 't': 'Sustrato', 'items': ['Lengua anterior', 'Deja huellas en la nueva', 'Ejemplo: lenguas indígenas']},
    'der': {'emo': '⬆️', 't': 'Superestrato', 'items': ['Lengua de un grupo invasor', 'Influye pero no se impone', 'Ejemplo: el árabe']}, 'vs': 'VS',
    'voz': 'El sustrato es una lengua anterior que deja huellas en la que se impone. El superestrato es la lengua de un grupo que llega, influye, pero finalmente no se impone, como el árabe en la península.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Hay una sola forma correcta de hablar', 'sub': 'Hay variedades.', 'emo': '🗣️',
    'mito': ['Solo hay una forma', 'correcta de hablar español.'],
    'evid': [['🌎', 'Cada región tiene', 'su variedad.'], ['🤝', 'Todas son válidas', 'en su contexto.']],
    'voz': 'Un mito común es creer que hay una sola forma correcta de hablar español. Falso. Cada región tiene su variedad, y todas son válidas en su contexto.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora, a investigar palabras.',
    'ruta': [['📄', 'Lectura: mapa lingüístico'], ['💻', 'Guía: regionalismos y préstamos'], ['📥', 'Evidencia: glosario']],
    'frase': 'Cada palabra guarda una historia', 'emo': '🗺️',
    'voz': 'Esta semana leerás el mapa lingüístico de Mesoamérica, identificarás regionalismos y préstamos, y entregarás tu glosario. Recuerda: cada palabra guarda una historia.'},
  ],
  'fuentes': 'Real Academia Española, Diccionario de la lengua española; Academia de Lenguas Mayas de Guatemala; Ley de Idiomas Nacionales, Decreto 19-2003; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'Mapa lingüístico de Mesoamérica',
  'sub': 'Una lectura sobre el origen del español y las lenguas que conviven en Guatemala',
  'gancho': 'El español se ha formado durante siglos en contacto con otras lenguas. Conoce su historia y las lenguas de Guatemala. (Panorama didáctico; datos generales.)',
  'bloques': [
   ['Del latín al castellano', '<p>El español viene del <b>latín</b>, que los romanos llevaron a la península ibérica desde hace más de dos mil años. Con el tiempo, el latín hablado cambió y se formaron lenguas distintas; en la región de Castilla surgió el <b>castellano</b>. En 1492 se publicó la <i>Gramática de la lengua castellana</i> de Antonio de Nebrija, una de las primeras gramáticas de una lengua moderna.</p>'],
   ['El español llega a América', '<p>Desde finales del siglo XV, el castellano llegó a América y entró en contacto con muchísimas lenguas indígenas. De ese contacto salieron palabras nuevas: del <b>náhuatl</b> (chocolate, tomate, aguacate, chile, milpa), del <b>taíno</b> (hamaca, huracán, canoa, maíz) y del <b>quechua</b> (papa, puma, cóndor). También el español dejó palabras en esas lenguas.</p>'],
   ['Lenguas de Guatemala', '<p>En Guatemala se hablan <b>22 idiomas mayas</b>, además del <b>garífuna</b>, el <b>xinka</b> y el <b>español</b>. La Ley de Idiomas Nacionales (2003) reconoce esta diversidad. Las lenguas mayas pertenecen a una misma familia lingüística; el xinka y el garífuna son lenguas de otras familias. Para conocer cada idioma con precisión, consulta a las comunidades y a la Academia de Lenguas Mayas de Guatemala.</p>'],
   ['Conceptos clave', '<p>Un <b>dialecto</b> es una variedad regional de una lengua. El <b>sustrato</b> es la lengua anterior que influye en la que se impone. El <b>superestrato</b> es la lengua de un grupo que llega y influye, pero no se impone. El <b>estrato</b> o adstrato es la lengua vecina que convive y se influyen mutuamente. Un <b>pidgin</b> es una lengua simplificada que se forma para comunicar a grupos sin lengua común.</p>'],
  ],
  'bloques2': [
   ['Variedades del español en Guatemala', '<p>En Guatemala, como en otras regiones de América, es frecuente el <b>voseo</b> (el uso de «vos» en lugar de «tú») y existen <b>regionalismos</b>: palabras propias de la región. Algunos ejemplos que se escuchan: «patojo» (muchacho), «pisto» (dinero) y «chucho» (perro). Algunas de ellas se usan en registro informal y varían entre localidades.</p>'],
   ['Préstamos lingüísticos', '<p>Un <b>préstamo lingüístico</b> es una palabra que una lengua toma de otra. Se clasifican por su origen: <b>náhuatl</b> (tomate, chocolate), <b>árabe</b> (aceite, azúcar, ojalá), <b>taíno</b> (hamaca, huracán) e <b>inglés</b> (fútbol, internet). Muchas se adaptan a la forma del español; otras se mantienen casi igual.</p>'],
   ['Cómo investigar el origen de una palabra', '<p>Busca la palabra en el <i>Diccionario de la lengua española</i> (RAE): después de la palabra aparece su origen entre corchetes, por ejemplo «del náhuatl tomatl». También puedes preguntar a personas mayores de tu comunidad.</p>'],
   ['Por qué importa en tu vida', '<p>Conocer el origen de las palabras te ayuda a valorar la riqueza cultural del español y de las lenguas del país, y a respetar la diversidad de formas de hablar.</p>'],
  ],
  'linea': [['Latín', 'Origen del español'], ['Castellano', 'Surge en Castilla'], ['América', 'Contacto con lenguas indígenas'], ['Préstamos', 'Palabras que viajan entre lenguas']],
  'preguntas': [
   'Explica con tus palabras qué es un préstamo lingüístico y da tres ejemplos.',
   'Menciona dos palabras del náhuatl que uses a diario.',
   'Explica la diferencia entre sustrato y superestrato.',
   'Pregunta a un mayor de tu comunidad por tres palabras propias de tu región y su significado.'],
  'fuentes': 'Panorama didáctico. Fuentes generales: RAE, Diccionario de la lengua española; Academia de Lenguas Mayas de Guatemala; Ley de Idiomas Nacionales (Decreto 19-2003).',
 },

 'guia': {
  'titulo': 'Regionalismos y préstamos lingüísticos',
  'minProduccion': 60,
  'activacion': {
   'titulo': 'palabras con historia',
   'etiqueta': 'Saberes previos · lenguas',
   'html': '<p>Cuando dices «chocolate» o «tomate», hablas náhuatl sin saberlo. Esas palabras son [[préstamos lingüísticos|Palabras que una lengua toma de otra.]] que llegaron hace siglos y ya forman parte del español.</p>'
           '<p>Hoy investigarás de dónde vienen las palabras y armarás un glosario.</p>',
  },
  'diag': {
   'items': [
    {'t': '«Chocolate» viene del náhuatl.', 'v': 'V', 'e': 'Es un préstamo del náhuatl.'},
    {'t': 'El español viene del griego.', 'v': 'F', 'e': 'Viene del latín.'},
    {'t': 'En Guatemala se hablan 22 idiomas mayas.', 'v': 'V', 'e': 'Además del xinka, el garífuna y el español.'},
    {'t': 'Una sola variedad del español es la correcta.', 'v': 'F', 'e': 'Cada región tiene su variedad válida.'}],
   'pregunta': 'Antes de estudiar: ¿qué palabra de tu región no se usa en otras partes?'},
  'modulos': [
   {'tipo': 'tabla', 'titulo': 'Mapa de préstamos', 'intro': 'Filtra por origen.',
    'cols': ['Origen', 'Palabras', 'Significado', 'Dato'], 'filtroCol': 0,
    'filas': [
     ['Náhuatl', 'chocolate, tomate', 'Alimentos', 'Llegaron a América y al mundo'],
     ['Náhuatl', 'aguacate, chile', 'Alimentos', 'De uso diario en Guatemala'],
     ['Árabe', 'aceite, azúcar', 'Alimentos', 'Llegaron en la Edad Media'],
     ['Árabe', 'ojalá, almohada', 'Expresión y objeto', 'Hoy parte del español'],
     ['Taíno', 'hamaca, huracán', 'Objeto y fenómeno', 'De las islas del Caribe'],
     ['Inglés', 'fútbol, internet', 'Deporte y tecnología', 'Préstamo reciente']]},
   {'tipo': 'tarjetas', 'titulo': 'Conceptos clave', 'intro': 'Toca cada tarjeta.',
    'cards': [
     {'n': 'Dialecto', 'ico': '🗣️', 'html': '<p>Variedad regional de una lengua.</p>'},
     {'n': 'Sustrato', 'ico': '⬇️', 'html': '<p>Lengua anterior que influye en la que se impone.</p>'},
     {'n': 'Superestrato', 'ico': '⬆️', 'html': '<p>Lengua de un grupo que llega y influye, pero no se impone.</p>'},
     {'n': 'Pidgin', 'ico': '🤝', 'html': '<p>Lengua simplificada para comunicar a grupos sin lengua común.</p>'}]},
   {'tipo': 'lectura', 'titulo': 'Cómo armar tu glosario',
    'html': '<p>Elige ocho palabras que uses a diario. Para cada una, escribe: (1) la palabra, (2) su significado, (3) su origen (consulta el diccionario o a un mayor) y (4) una oración.</p><p><i>Ejemplo: aguacate. Fruto de pulpa verde. Del náhuatl ahuacatl. «Me gusta el aguacate en el desayuno».</i></p>'},
   {'tipo': 'acordeon', 'titulo': 'Dónde buscar', 'intro': 'Abre cada fuente.',
    'items': [
     {'t': 'Diccionario de la RAE', 'html': '<p>Indica el origen de cada palabra, entre corchetes.</p>'},
     {'t': 'Personas mayores', 'html': '<p>Conocen palabras y usos propios de tu comunidad.</p>'},
     {'t': 'Academia de Lenguas Mayas', 'html': '<p>Información sobre los idiomas mayas de Guatemala.</p>'}]},
  ],
  'glosario': [
   ['Préstamo lingüístico', 'Palabra tomada de otra lengua.'],
   ['Dialecto', 'Variedad regional de una lengua.'],
   ['Sustrato', 'Lengua anterior que influye en otra.'],
   ['Superestrato', 'Lengua de un grupo que llega y no se impone.'],
   ['Pidgin', 'Lengua simplificada de contacto.'],
   ['Regionalismo', 'Palabra propia de una región.'],
   ['Voseo', 'Uso de «vos» en lugar de «tú».']],
  'pausa': 'piensa en una palabra de tu región que no se use en otras partes. ¿Qué significa?',
  'practicaA': {'titulo': 'Actividad A · Historia y préstamos', 'intro': 'Elige la respuesta correcta.', 'tipo': 'op',
   'items': [
    {'c': 'El español viene del…', 'o': ['griego', 'latín', 'árabe', 'náhuatl'], 'k': 1, 'e': 'Del latín.'},
    {'c': '«Chocolate» es un préstamo del…', 'o': ['inglés', 'árabe', 'náhuatl', 'francés'], 'k': 2, 'e': 'Del náhuatl.'},
    {'c': '«Azúcar» es un préstamo del…', 'o': ['árabe', 'náhuatl', 'inglés', 'quechua'], 'k': 0, 'e': 'Del árabe.'},
    {'c': 'Una variedad regional de una lengua se llama…', 'o': ['pidgin', 'dialecto', 'sustrato', 'préstamo'], 'k': 1, 'e': 'Dialecto.'},
    {'c': 'El voseo consiste en…', 'o': ['usar «vos» en lugar de «tú»', 'hablar náhuatl', 'escribir con v', 'cantar'], 'k': 0, 'e': 'Es frecuente en Guatemala.'},
    {'c': 'En Guatemala se hablan…', 'o': ['solo español', '22 idiomas mayas, garífuna, xinka y español', 'solo idiomas mayas', 'inglés y francés'], 'k': 1, 'e': 'Según la Ley de Idiomas Nacionales.'}]},
  'practicaB': {'titulo': 'Actividad B · ¿De qué idioma viene?', 'intro': 'Clasifica cada palabra según el idioma de origen.', 'tipo': 'clasif',
   'categorias': ['Náhuatl', 'Árabe', 'Taíno', 'Inglés'],
   'items': [
    {'t': 'chocolate', 'k': 'Náhuatl', 'e': 'Del náhuatl.'},
    {'t': 'aceite', 'k': 'Árabe', 'e': 'Del árabe.'},
    {'t': 'hamaca', 'k': 'Taíno', 'e': 'Del taíno.'},
    {'t': 'fútbol', 'k': 'Inglés', 'e': 'Del inglés.'},
    {'t': 'tomate', 'k': 'Náhuatl', 'e': 'Del náhuatl.'},
    {'t': 'azúcar', 'k': 'Árabe', 'e': 'Del árabe.'},
    {'t': 'huracán', 'k': 'Taíno', 'e': 'Del taíno.'},
    {'t': 'internet', 'k': 'Inglés', 'e': 'Del inglés.'}]},
  'produccion': [
   'Glosario: arma un glosario de ocho palabras con su significado, su origen y una oración.',
   'Regionalismos: escribe tres palabras propias de tu región, su significado y una oración con cada una.',
   'Reflexión: escribe un párrafo de cinco líneas sobre la importancia de valorar todas las variedades del idioma.'],
  'foro': {'intro': 'En el foro <b>Palabras con historia</b> compartirás una palabra y su origen. Prepara aquí tu borrador:', 'pasos': ['Escribe la palabra.', 'Indica su origen y significado.', 'Escribe una oración.', 'Escribe al menos tres líneas.']},
  'metas': ['Reconozco el origen del español.', 'Identifico préstamos lingüísticos.', 'Valoro las variedades dialectales.', 'Elaboro un glosario con fuentes.'],
 },

 'foro': {'titulo': 'Palabras con historia',
  'pregunta': 'Comparte una palabra que usas a diario, su origen y una oración con ella. Si es regional, cuéntanos dónde se usa.',
  'pasos': ['Escribe la palabra.', 'Indica su origen y significado.', 'Escribe una oración con ella.'],
  'extension': 'Tu aporte debe tener al menos 3 líneas.',
  'despues': 'comenta la palabra de un compañero y comparte si tú la usas igual.'},

 'evidencia': {'titulo': 'Evidencia Semana 32', 'puntos': 10, 'tipo': 'Glosario de préstamos lingüísticos',
  'producto': 'la guía en PDF con tu glosario de ocho palabras, tus tres regionalismos y tu reflexión (lista de cotejo).',
  'rubrica': [['Glosario de ocho palabras con significado y origen', '4 pts', '2-3 pts', '0-1 pts'], ['Regionalismos explicados con oración', '3 pts', '2 pts', '0-1 pts'], ['Reflexión sobre las variedades del idioma', '2 pts', '1 pt', '0 pts'], ['Prácticas resueltas', '1 pt', '0.5 pts', '0 pts']]},
}
