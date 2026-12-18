UNIDAD1 = 'Comunicación oral, argumentación y semiología'
COMP1 = 'Argumenta sus puntos de vista en una discusión o diálogo guiado.'
IND11 = 'Pregunta y responde con el tono, timbre e intensidad, haciendo las pausas adecuadas, cuando interactúa oralmente y por escrito con las y los demás.'

SEMANA = {
 'num': '01', 'unidad': 'I',
 'unidadNombre': UNIDAD1,
 'indicadorCorto': 'Indicador 1.1',
 'competencia': {'n': 'Competencia 1 · CNB', 't': COMP1},
 'indicador': {'n': 'Indicador de logro 1.1', 't': IND11},
 'seccion': {
   'unidadCorta': 'Comunicación oral',
   'titulo': 'La comunicación, el acto comunicativo y las funciones del lenguaje',
   'sub': 'Todos los días hablamos, escribimos y escuchamos, pero no siempre decimos lo mismo con las mismas palabras. Descubre las piezas del acto comunicativo y para qué usamos el lenguaje.',
   'contenidos': 'Competencia 1 · Indicador 1.1. La comunicación y sus funciones. Identificación de los elementos del acto comunicativo: emisor, receptor, mensaje, código, canal y contexto. Funciones del lenguaje: referencial, emotiva, apelativa, poética, fática y metalingüística.',
   'sincronica': 'Clase inaugural en vivo: situaciones comunicativas reales y análisis de casos según la intención de quien habla.',
   'evaluacion': 'Guía interactiva exportada a PDF con la tabla de funciones del lenguaje (lista de cotejo). Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Para qué hablamos',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 1 · Cápsula audiovisual', 'sub': 'Situaciones comunicativas reales',
    'l1': 'La comunicación', 'l2': 'y sus funciones', 'tag': 'Elementos del acto comunicativo y funciones del lenguaje', 'emo': '💬', 'bolas': 7,
    'voz': 'Saludas en el mercado, mandas un audio, pides un favor en el trabajo. Todo eso es comunicación. En esta cápsula vas a descubrir qué piezas intervienen y para qué usamos el lenguaje.'},
   {'tipo': 'tarjetas', 'titulo': 'Las piezas del acto comunicativo', 'sub': 'Seis elementos que trabajan juntos.',
    'cards': [['🙋', 'Emisor', 'Quien envía', 'el mensaje'], ['👂', 'Receptor', 'Quien lo recibe', 'e interpreta'], ['✉️', 'Mensaje', 'Lo que se', 'quiere decir']],
    'voz': 'El emisor es quien envía el mensaje. El receptor es quien lo recibe y lo interpreta. Y el mensaje es lo que se quiere decir. Pero faltan tres piezas más.'},
   {'tipo': 'tarjetas', 'titulo': 'Código, canal y contexto', 'sub': 'Lo que hace posible entenderse.',
    'cards': [['🔤', 'Código', 'Idioma y signos', 'que ambos conocen'], ['📡', 'Canal', 'Medio por donde', 'viaja el mensaje'], ['🌎', 'Contexto', 'Situación en la', 'que se comunican']],
    'voz': 'El código es el idioma y los signos que ambos conocen. El canal es el medio por el que viaja el mensaje: el aire, una llamada, un chat. Y el contexto es la situación en la que se comunican. Si cambia el contexto, cambia el sentido de las palabras.'},
   {'tipo': 'tarjetas', 'titulo': 'Para qué usamos el lenguaje', 'sub': 'Seis funciones, según la intención.',
    'cards': [['📰', 'Referencial', 'Informar', 'datos y hechos'], ['❤️', 'Emotiva', 'Expresar', 'lo que se siente'], ['📣', 'Apelativa', 'Pedir o', 'influir en otros']],
    'voz': 'Cuando informamos un precio o una fecha, usamos la función referencial. Cuando expresamos alegría o enojo, la emotiva. Y cuando pedimos algo o tratamos de convencer, la apelativa. Hay tres más: la poética, que cuida la belleza del mensaje; la fática, que sirve para empezar o mantener el contacto, como un hola; y la metalingüística, que explica el propio idioma.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Una frase, una sola función', 'sub': 'Casi siempre se mezclan.', 'emo': '🗨️',
    'mito': ['Cada frase cumple', 'una sola función.'],
    'evid': [['🔀', 'Una misma frase puede informar', 'y también pedir algo.'], ['🎯', 'Se identifica la función dominante,', 'según la intención de quien habla.']],
    'voz': 'Un mito común es pensar que cada frase cumple una sola función. Falso. La frase «ya son las ocho» informa la hora, pero también puede ser un reclamo. Por eso se identifica la función dominante, según la intención de quien habla.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora te toca aplicarla.',
    'ruta': [['📄', 'Lectura: el audio de don Chepe'], ['💻', 'Guía: tabla de funciones'], ['💬', 'Foro: una situación comunicativa']],
    'frase': 'Comunicar es mucho más que hablar', 'emo': '💬',
    'voz': 'Esta semana leerás el caso del audio de don Chepe, armarás tu tabla de funciones con situaciones reales y contarás en el foro una situación comunicativa que hayas vivido.'},
  ],
  'fuentes': 'Jakobson, R. (1984). Ensayos de lingüística general. Ariel; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'El audio de don Chepe: cuando el mensaje se entiende de otra manera',
  'sub': 'Una lectura para identificar los elementos del acto comunicativo y sus funciones',
  'gancho': 'Don Chepe manda un audio a su cuadrilla y cada persona entiende algo distinto. Analiza qué elementos intervinieron y qué función cumplía cada frase. (Situación ficticia con fines didácticos.)',
  'bloques': [
   ['La situación', '<p>Don Chepe, de 48 años, es maestro de obra en Quetzaltenango y está terminando sus estudios por madurez. Un domingo por la noche manda un audio por WhatsApp a su cuadrilla de cinco personas: <i>«Muchachos, mañana temprano en la obra. Traigan lo que ya saben. Ojalá no se atrasen otra vez».</i></p><p>El lunes, dos llegan a las seis de la mañana, uno llega a las ocho porque «temprano» para él es otra hora, y otro trae herramientas cuando se necesitaba el material para fundir. Don Chepe se enoja y la jornada comienza mal.</p>'],
   ['Los elementos del acto comunicativo', '<p>Toda comunicación se puede descomponer en piezas. Don Chepe es el <b>emisor</b>: quien elabora y envía el mensaje. Sus compañeros son los <b>receptores</b>: quienes lo reciben y lo interpretan. El <b>mensaje</b> es el contenido del audio. El <b>código</b> es el español hablado y las expresiones de la obra que todos conocen. El <b>canal</b> es el medio, en este caso la aplicación de mensajería. Y el <b>contexto</b> es la situación: un domingo en la noche, una obra con tareas pendientes y un retraso anterior que todos recuerdan.</p>'],
   ['Dónde apareció el problema', '<p>El mensaje salió completo, pero no quedó claro. «Temprano» no tiene la misma hora para todos: es una palabra imprecisa. «Lo que ya saben» no dice qué herramientas o materiales. Además, el audio es un canal <b>asincrónico</b>: nadie podía preguntar en ese momento «¿a qué hora es temprano?», así que las dudas se descubrieron cuando ya era tarde.</p><p>A esas fallas se les llama <b>ruido</b>: todo lo que impide que el mensaje llegue como fue enviado. Puede ser técnico, como un audio entrecortado, o semántico, como una palabra ambigua.</p>'],
   ['Las funciones del lenguaje', '<p>El lingüista Roman Jakobson explicó que el lenguaje se usa con distintos propósitos. En el audio de don Chepe aparecen varias funciones a la vez. «Mañana temprano en la obra» informa una situación: función <b>referencial</b>. «Traigan lo que ya saben» pide una acción: función <b>apelativa</b>. «Ojalá no se atrasen otra vez» muestra su molestia y su deseo: función <b>emotiva</b>.</p>'],
  ],
  'bloques2': [
   ['Otras funciones del lenguaje', '<p>Hay tres funciones más. La <b>fática</b> sirve para abrir, mantener o cerrar el contacto: «Muchachos» y «¿me escuchan?» cumplen esa tarea. La <b>poética</b> cuida la forma del mensaje, como en un refrán, una canción o un poema. La <b>metalingüística</b> habla del propio idioma: «“temprano” quiere decir las cinco y media» explica una palabra.</p><p>En la vida diaria las funciones se mezclan. Se identifica la <b>función dominante</b>, la que mejor muestra la intención de quien habla en ese momento.</p>'],
   ['La voz también comunica', '<p>En un audio importan el <b>tono</b> (grave o agudo), el <b>volumen</b> o intensidad, la velocidad y las pausas. Don Chepe habló rápido, sin pausas y con un tono molesto en la última frase. Ese tono comunicó enojo antes de que sus compañeros entendieran las instrucciones. Si hubiera hablado más despacio, con una pausa antes de la hora y con un tono tranquilo, el mismo mensaje habría llegado mejor.</p>'],
   ['Lo que hizo la cuadrilla', '<p>Al día siguiente la cuadrilla acuerda reglas simples: dar siempre la <b>hora exacta</b>, escribir la lista de herramientas y materiales, y responder «recibido» para confirmar que se entendió. En una semana nadie llega a otra hora ni con otro material.</p><p>Aprenden que comunicar bien no consiste solo en hablar, sino en <b>asegurarse de que el mensaje llegue como se pensó</b>.</p>'],
   ['Por qué importa en tu vida', '<p>Los mismos elementos aparecen cuando pides un permiso en el trabajo, atiendes a un cliente, escribes a tu docente o participas en una reunión. Reconocerlos te permite explicar qué falló cuando no te entienden y corregirlo. Ese es el punto de partida de esta unidad: hablar, argumentar y leer los signos de la comunicación.</p>'],
  ],
  'linea': [['Domingo', 'Don Chepe envía el audio'], ['Lunes', 'Cada quien llega a una hora distinta'], ['Martes', 'La cuadrilla identifica el ruido'], ['Siguiente semana', 'Aplican reglas de confirmación']],
  'preguntas': [
   'Identifica en la situación el emisor, los receptores, el mensaje, el código, el canal y el contexto.',
   '¿Qué palabra del audio produjo ruido semántico y cómo se habría corregido?',
   '¿Qué función del lenguaje predomina en cada una de las tres frases del audio?',
   'Reescribe el audio de don Chepe para que no admita dos interpretaciones.'],
  'fuentes': 'Situación ficticia elaborada con fines didácticos; cualquier parecido con personas reales es coincidencia. Marco teórico: Jakobson (1984), Ensayos de lingüística general.',
 },

 'guia': {
  'titulo': 'La comunicación y sus funciones',
  'minProduccion': 60,
  'activacion': {
   'titulo': '¿me entendiste o solo me oíste?',
   'etiqueta': 'Saberes previos · Quetzaltenango',
   'html': '<p>Don Chepe dijo «mañana temprano» y cada persona entendió una hora distinta. El mensaje salió completo, pero no llegó igual. Para entender por qué, estudiamos la [[comunicación|Proceso en el que un emisor envía un mensaje a un receptor mediante un código y un canal, dentro de un contexto, con una intención.]] como un acto con varias piezas que deben funcionar juntas.</p>'
           '<p>Hoy conocerás esas piezas y las funciones del lenguaje: los distintos propósitos con que hablamos. Con ellas podrás explicar por qué una conversación funciona o falla, en persona, por teléfono o en un chat.</p>',
  },
  'diag': {
   'items': [
    {'t': 'Para que haya comunicación se necesitan al menos un emisor y un receptor.', 'v': 'V', 'e': 'Son los dos participantes básicos del acto comunicativo.'},
    {'t': 'Si hablo claro, el mensaje siempre se entiende igual.', 'v': 'F', 'e': 'El contexto y el ruido pueden cambiar la interpretación.'},
    {'t': 'Una frase puede cumplir más de una función a la vez.', 'v': 'V', 'e': 'Casi siempre se mezclan, aunque una domina.'},
    {'t': 'Solo comunicamos cuando usamos palabras.', 'v': 'F', 'e': 'Los gestos, el tono y las imágenes también comunican.'}],
   'pregunta': 'Antes de estudiar: recuerda un mensaje tuyo que alguien interpretó distinto de lo que querías decir. ¿Qué crees que falló?'},
  'modulos': [
   {'tipo': 'tabla', 'titulo': 'Los elementos del acto comunicativo', 'intro': 'Filtra por tipo y compara la definición y el ejemplo de cada elemento.',
    'cols': ['Tipo', 'Elemento', 'Qué es', 'Ejemplo en un audio de WhatsApp'], 'filtroCol': 0,
    'filas': [
     ['Participantes', 'Emisor', 'Quien elabora y envía el mensaje', 'Don Chepe, quien graba el audio'],
     ['Participantes', 'Receptor', 'Quien recibe e interpreta el mensaje', 'Cada persona de la cuadrilla'],
     ['Mensaje', 'Mensaje', 'Lo que se quiere comunicar', '«Mañana temprano en la obra»'],
     ['Mensaje', 'Código', 'Idioma y signos que ambos comparten', 'El español hablado y el vocabulario de la obra'],
     ['Medio', 'Canal', 'Medio por el que viaja el mensaje', 'La aplicación de mensajería'],
     ['Entorno', 'Contexto', 'Situación y circunstancias de la comunicación', 'Domingo en la noche, obra con tareas pendientes']]},
   {'tipo': 'pestanas', 'titulo': 'Las funciones del lenguaje', 'intro': 'Abre cada pestaña y fíjate en la intención de quien habla.',
    'tabs': [
     {'t': 'Referencial', 'html': '<p>Sirve para <b>informar</b> datos y hechos: fechas, precios, lugares.</p><p>Ejemplo: «La reunión es el jueves a las 7 de la noche.»</p>'},
     {'t': 'Emotiva', 'html': '<p>Expresa <b>sentimientos y estados de ánimo</b> de quien habla: alegría, enojo, tristeza.</p><p>Ejemplo: «¡Qué alegría verte por aquí!»</p>'},
     {'t': 'Apelativa', 'html': '<p>Busca <b>influir en el receptor</b>: pedir, ordenar, aconsejar o convencer.</p><p>Ejemplo: «Por favor, envíame el informe hoy.»</p>'},
     {'t': 'Poética', 'html': '<p>Cuida la <b>forma del mensaje</b> para que sea bello o memorable: rima, ritmo, imágenes.</p><p>Ejemplo: «Al que madruga, Dios le ayuda.»</p>'},
     {'t': 'Fática', 'html': '<p>Sirve para <b>abrir, mantener o cerrar el contacto</b>, sin dar información nueva.</p><p>Ejemplo: «Buenas tardes, ¿me escucha?»</p>'},
     {'t': 'Metalingüística', 'html': '<p>Usa el lenguaje para <b>hablar del propio lenguaje</b>: explicar una palabra o una regla.</p><p>Ejemplo: «“Temprano” aquí significa antes de las seis.»</p>'}]},
   {'tipo': 'lectura', 'titulo': 'El ruido y los canales sincrónicos y asincrónicos',
    'html': '<p>El <b>ruido</b> es todo lo que interfiere para que el mensaje llegue tal como fue enviado. Puede ser <b>técnico</b> (mala señal, audio cortado, enlace equivocado) o <b>semántico</b> (palabras ambiguas, tecnicismos, frases que se interpretan de otra forma).</p>'
            '<p>En la comunicación <b>sincrónica</b>, como una llamada o una clase en vivo, emisor y receptor interactúan al mismo tiempo y pueden aclarar dudas al instante. En la <b>asincrónica</b>, como un audio, un correo o un foro, hay un intervalo entre el mensaje y la respuesta, y por eso conviene dar datos completos: hora exacta, lista de pasos y una forma de confirmar.</p>'},
   {'tipo': 'acordeon', 'titulo': 'Cómo comunicarte mejor', 'intro': 'Tres hábitos para reducir el ruido.',
    'items': [
     {'t': 'Da datos exactos', 'html': '<p>Evita «temprano», «ya saben» o «lo de siempre». Escribe la hora, el lugar y el material.</p>'},
     {'t': 'Cuida el tono y las pausas', 'html': '<p>Habla despacio, haz una pausa antes de los datos importantes y usa un tono acorde con tu intención.</p>'},
     {'t': 'Confirma que se entendió', 'html': '<p>Pide una respuesta breve o resume lo acordado. Así compruebas que el receptor entendió lo que querías decir.</p>'}]},
  ],
  'glosario': [
   ['Comunicación', 'Proceso en el que un emisor envía un mensaje a un receptor por un canal, usando un código, dentro de un contexto.'],
   ['Emisor', 'Quien elabora y envía el mensaje.'],
   ['Receptor', 'Quien recibe e interpreta el mensaje.'],
   ['Código', 'Conjunto de signos y reglas que comparten emisor y receptor.'],
   ['Canal', 'Medio por el que viaja el mensaje.'],
   ['Contexto', 'Situación y circunstancias en las que ocurre la comunicación.'],
   ['Función del lenguaje', 'Propósito con que se usa el lenguaje en un mensaje.'],
   ['Ruido', 'Interferencia técnica o semántica que impide que el mensaje llegue como fue enviado.']],
  'pausa': 'recuerda el último mensaje que enviaste por chat o audio. ¿Qué dato exacto faltó y cómo lo habrías escrito?',
  'practicaA': {'titulo': 'Actividad A · ¿Qué función predomina?', 'intro': 'Lee cada frase y elige la función del lenguaje que predomina.', 'tipo': 'op',
   'items': [
    {'c': '«El bus sale a las 5 de la mañana desde el parque central.» ¿Qué función predomina?', 'o': ['Emotiva', 'Referencial', 'Fática', 'Poética'], 'k': 1, 'e': 'Informa un dato: la hora y el lugar.'},
    {'c': '«¡Estoy feliz de que hayas venido!» ¿Qué función predomina?', 'o': ['Apelativa', 'Metalingüística', 'Emotiva', 'Referencial'], 'k': 2, 'e': 'Expresa un sentimiento de quien habla.'},
    {'c': '«Por favor, cierren la puerta al salir.» ¿Qué función predomina?', 'o': ['Apelativa', 'Poética', 'Fática', 'Referencial'], 'k': 0, 'e': 'Pide una acción al receptor.'},
    {'c': '«Aló, ¿me escucha bien?» ¿Qué función predomina?', 'o': ['Emotiva', 'Fática', 'Referencial', 'Metalingüística'], 'k': 1, 'e': 'Comprueba que el contacto funcione.'},
    {'c': '«“Pisto” es una palabra que en Guatemala significa dinero.» ¿Qué función predomina?', 'o': ['Poética', 'Apelativa', 'Metalingüística', 'Emotiva'], 'k': 2, 'e': 'Explica una palabra del propio idioma.'},
    {'c': '«Más vale pájaro en mano que cien volando.» ¿Qué función predomina?', 'o': ['Poética', 'Fática', 'Referencial', 'Apelativa'], 'k': 0, 'e': 'Cuida la forma para que el mensaje sea memorable.'}]},
  'practicaB': {'titulo': 'Actividad B · ¿Qué elemento es?', 'intro': 'Clasifica cada ejemplo del acto comunicativo en el elemento que corresponde.', 'tipo': 'clasif',
   'categorias': ['Emisor o receptor', 'Código o canal', 'Contexto o ruido'],
   'items': [
    {'t': 'La persona que escribe un mensaje de texto.', 'k': 'Emisor o receptor', 'e': 'Es quien envía el mensaje.'},
    {'t': 'El idioma español que usan ambas personas.', 'k': 'Código o canal', 'e': 'Es el código compartido.'},
    {'t': 'La señal de internet se corta durante la llamada.', 'k': 'Contexto o ruido', 'e': 'Es ruido técnico.'},
    {'t': 'La llamada telefónica por la que se comunican.', 'k': 'Código o canal', 'e': 'Es el medio por el que viaja el mensaje.'},
    {'t': 'Quien escucha y entiende el aviso.', 'k': 'Emisor o receptor', 'e': 'Es quien recibe e interpreta.'},
    {'t': 'Una reunión de trabajo un lunes a las 7 de la mañana.', 'k': 'Contexto o ruido', 'e': 'Es la situación en que ocurre la comunicación.'}]},
  'produccion': [
   'Tabla de funciones: copia cinco frases reales que hayas oído o leído esta semana y anota la función del lenguaje que predomina en cada una.',
   'Analiza una situación comunicativa de tu trabajo, estudio o comunidad: escribe el emisor, el receptor, el mensaje, el código, el canal y el contexto.',
   'Reescribe un mensaje que haya sido mal interpretado, para que no admita dos lecturas, y explica qué cambiaste.'],
  'foro': {'intro': 'En el foro <b>Una situación comunicativa</b> compartirás una experiencia. Prepara aquí tu borrador:', 'pasos': ['Cuenta qué mensaje fue mal entendido, sin dar nombres.', 'Explica qué elemento del acto comunicativo falló.', 'Indica la función del lenguaje que predominaba.', 'Escribe al menos cuatro líneas.']},
  'metas': ['Identifico los elementos del acto comunicativo.', 'Reconozco las seis funciones del lenguaje.', 'Explico cómo el ruido afecta el mensaje.', 'Aplico hábitos para comunicarme mejor.'],
 },

 'foro': {'titulo': 'Una situación comunicativa',
  'pregunta': '¿Qué mensaje tuyo o de otra persona se interpretó distinto de lo que se quería decir y qué elemento del acto comunicativo falló?',
  'pasos': ['Cuenta la situación sin nombres ni datos personales.', 'Identifica el elemento que falló y la función del lenguaje que predominaba.', 'Propón cómo se habría evitado.'],
  'extension': 'Tu respuesta debe tener al menos 4 líneas.',
  'despues': 'comenta la publicación de un compañero y propón una mejora para su mensaje.'},

 'evidencia': {'titulo': 'Evidencia Semana 1', 'puntos': 10, 'tipo': 'Actividad práctica 1',
  'producto': 'la tabla de funciones del lenguaje con cinco frases reales, el análisis de una situación comunicativa y la reescritura de un mensaje mal interpretado.',
  'rubrica': [['Tabla con cinco frases y su función dominante correcta', '4 pts', '2-3 pts', '0-1 pts'], ['Análisis de los seis elementos de una situación real', '3 pts', '2 pts', '0-1 pts'], ['Reescritura clara del mensaje y explicación del cambio', '2 pts', '1 pt', '0 pts'], ['Redacción propia y prácticas resueltas', '1 pt', '0.5 pts', '0 pts']]},
}
