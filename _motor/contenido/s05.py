UNIDAD1 = 'Comunicación oral, argumentación y semiología'
COMP1 = 'Argumenta sus puntos de vista en una discusión o diálogo guiado.'
IND12 = 'Usa, con un comportamiento asertivo y dentro de una cultura de consenso, argumentos para reforzar sus opiniones.'

SEMANA = {
 'num': '05', 'unidad': 'I',
 'unidadNombre': UNIDAD1,
 'indicadorCorto': 'Indicador 1.2',
 'competencia': {'n': 'Competencia 1 · CNB', 't': COMP1},
 'indicador': {'n': 'Indicador de logro 1.2', 't': IND12},
 'seccion': {
   'unidadCorta': 'Argumentación',
   'titulo': 'Las falacias argumentativas y la cultura de consenso',
   'sub': 'Algunos argumentos parecen buenos, pero tienen trampa. Aprende a detectar las falacias más comunes en las redes y a responder sin caer en una pelea.',
   'contenidos': 'Competencia 1 · Indicador 1.2. Las falacias argumentativas más comunes: ataque a la persona, hombre de paja, falso dilema, generalización apresurada, apelación a la mayoría y pendiente resbaladiza. Identificación y corrección de falacias. Cultura de consenso para resolver conflictos.',
   'sincronica': 'Sesión en vivo: detección de argumentos engañosos en mensajes virales y cómo responder con asertividad.',
   'evaluacion': 'Guía interactiva exportada a PDF más la puntuación del gimnasio mental (clasificación de falacias), con lista de cotejo. Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Argumentos con trampa',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 5 · Cápsula audiovisual', 'sub': 'Cómo detectar argumentos engañosos en redes',
    'l1': 'Argumentos', 'l2': 'con trampa', 'tag': 'Las falacias más comunes', 'emo': '🕵️', 'bolas': 7,
    'voz': 'Llega un mensaje al grupo de la comunidad que suena muy convincente. Pero ¿lo es? Algunos argumentos parecen buenos y tienen trampa. A esas trampas se les llama falacias.'},
   {'tipo': 'tarjetas', 'titulo': 'Atacar en lugar de razonar', 'sub': 'Tres falacias muy frecuentes.',
    'cards': [['🙅', 'Ataque a la persona', 'Se critica a quien', 'habla, no la idea'], ['🎭', 'Hombre de paja', 'Se deforma lo que', 'dijo el otro'], ['✌️', 'Falso dilema', 'Solo dos opciones,', 'cuando hay más']],
    'voz': 'En el ataque a la persona se critica a quien habla y no a su idea. En el hombre de paja se deforma lo que el otro dijo para atacarlo con facilidad. Y en el falso dilema se presentan solo dos opciones, cuando en realidad hay más.'},
   {'tipo': 'tarjetas', 'titulo': 'Concluir sin suficiente base', 'sub': 'Otras tres falacias.',
    'cards': [['🎯', 'Generalización apresurada', 'De un caso a', 'una regla general'], ['👥', 'Apelación a la mayoría', 'Es cierto porque', 'todos lo creen'], ['⛷️', 'Pendiente resbaladiza', 'Un paso lleva a', 'una catástrofe']],
    'voz': 'La generalización apresurada saca una regla de uno o dos casos. La apelación a la mayoría dice que algo es cierto porque todos lo creen. Y la pendiente resbaladiza afirma, sin pruebas, que un pequeño paso llevará a un desastre.'},
   {'tipo': 'tarjetas', 'titulo': 'Tres preguntas antes de creer', 'sub': 'Un filtro rápido para las redes.',
    'cards': [['🧐', '¿Quién lo dice?', 'Y ¿qué sabe', 'del tema?'], ['📊', '¿Con qué prueba?', 'Datos, no solo', 'opiniones'], ['🔀', '¿Hay otra opción?', 'Más allá de', 'dos extremos']],
    'voz': 'Antes de creer o compartir un mensaje, hazte tres preguntas. ¿Quién lo dice y qué sabe del tema? ¿Con qué pruebas lo dice? Y ¿hay otras opciones además de las que presenta?'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Una falacia siempre es mentira', 'sub': 'Puede tener datos verdaderos.', 'emo': '🧩',
    'mito': ['Si usa una falacia,', 'la conclusión es falsa.'],
    'evid': [['🔍', 'La conclusión puede ser cierta,', 'pero el razonamiento no la prueba.'], ['🤝', 'Conviene señalarlo con respeto', 'y pedir mejores razones.']],
    'voz': 'Un mito común es creer que si un argumento usa una falacia, su conclusión es falsa. No necesariamente. La conclusión puede ser cierta, pero ese razonamiento no la prueba. Conviene señalarlo con respeto y pedir mejores razones.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora a cazar falacias.',
    'ruta': [['💻', 'Guía: detecta y corrige falacias'], ['🎮', 'Gimnasio: clasifica falacias'], ['💬', 'Foro: una falacia en tu entorno']],
    'frase': 'Pregunta antes de creer o compartir', 'emo': '🕵️',
    'voz': 'Esta semana detectarás y corregirás falacias, clasificarás ejemplos en el gimnasio mental y compartirás en el foro una falacia que hayas visto. Pregunta antes de creer o compartir.'},
  ],
  'fuentes': 'Weston, A. (2006). Las claves de la argumentación. Ariel; Copi, I. (2013). Introducción a la lógica. Limusa; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'El mensaje viral del grupo de vecinos',
  'sub': 'Una lectura para detectar falacias en un mensaje reenviado',
  'gancho': 'Un mensaje se reenvía en el grupo de WhatsApp de una colonia y todos opinan sin revisarlo. Detecta qué falacias contiene. (Situación ficticia con fines didácticos.)',
  'bloques': [
   ['El mensaje', '<p>En el grupo de vecinos de la colonia Los Pinos circula un mensaje reenviado: <i>«Urgente: la municipalidad quiere poner contadores de agua. Nadie los ha pedido y todos los vecinos están en contra. Si dejamos que instalen uno, pronto nos cobrarán por cada gota y nadie podrá pagar. O defendemos la colonia, o somos cómplices. Además, el que lo propuso es un concejal que nunca ha vivido aquí.»</i></p><p>En minutos, el grupo se llena de enojo. Pero ¿el mensaje argumenta bien?</p>'],
   ['Las falacias del mensaje', '<p>Una <b>falacia</b> es un razonamiento que parece válido, pero no lo es. El mensaje tiene varias:</p><ul><li><b>Apelación a la mayoría:</b> «todos los vecinos están en contra». Que muchos lo crean no prueba que tengan razón.</li><li><b>Pendiente resbaladiza:</b> «si dejamos que instalen uno, pronto nos cobrarán por cada gota». Se afirma un desastre sin pruebas.</li><li><b>Falso dilema:</b> «o defendemos la colonia, o somos cómplices». Hay más opciones, como pedir información o proponer otra solución.</li><li><b>Ataque a la persona:</b> «el que lo propuso es un concejal que nunca ha vivido aquí». Se critica a quien propone, no la propuesta.</li></ul>'],
   ['Otras falacias frecuentes', '<p>Hay otras dos muy comunes en las redes. La <b>generalización apresurada</b> saca una regla general de pocos casos: «una vez me cobraron de más, así que todos los servicios son un robo». El <b>hombre de paja</b> deforma la postura del otro para atacarla con facilidad: si alguien dice «conviene medir el consumo de agua», responder «entonces quieres que nos quiten el agua» es atacar algo que no se dijo.</p>'],
   ['Una falacia no siempre es mentira', '<p>Que un razonamiento sea falaz no significa que la conclusión sea falsa. Tal vez los contadores sí traerían problemas, pero el mensaje no lo prueba. Por eso conviene señalar la falacia con respeto («esa razón no demuestra tu punto») y pedir mejores razones: datos, ejemplos o fuentes.</p>'],
  ],
  'bloques2': [
   ['Cómo responder con asertividad', '<p>Quien detecta una falacia puede reaccionar con enojo, con burla o con calma. La respuesta asertiva reconoce la preocupación, señala el problema del razonamiento y propone un siguiente paso. Por ejemplo: «Entiendo la preocupación por el costo del agua. El mensaje no dice cuánto se cobraría ni quién lo decidió. Propongo pedir esa información a la municipalidad antes de opinar».</p>'],
   ['Corregir una falacia', '<p>Para <b>corregir</b> un argumento falaz, se cambia la razón débil por una más sólida. En lugar de «todos están en contra», se puede decir: «en la reunión de ayer, doce de quince vecinos manifestaron preocupación por el costo». En lugar de «o defendemos la colonia, o somos cómplices», se puede plantear: «podemos pedir una reunión con la municipalidad y estudiar alternativas».</p>'],
   ['Cultura de consenso', '<p>En una <b>cultura de consenso</b> las personas dialogan para encontrar una solución que todos puedan aceptar, aunque cada quien ceda algo. Las falacias dificultan el consenso porque convierten el diálogo en una pelea. Detectarlas y corregirlas con respeto mejora la conversación de la comunidad.</p>'],
   ['Por qué importa en tu vida', '<p>Vemos falacias en la publicidad, en la política, en las noticias y en los mensajes reenviados. Saber detectarlas te protege de la desinformación y te ayuda a decidir mejor qué compartir y qué creer.</p>'],
  ],
  'linea': [['Llega el mensaje', 'Se reenvía sin revisar'], ['Se detectan falacias', 'Cuatro en un solo texto'], ['Se responde', 'Con asertividad y datos'], ['Se busca consenso', 'Reunión con la municipalidad']],
  'preguntas': [
   'Identifica cuatro falacias del mensaje y explica por qué no prueban lo que dicen.',
   '¿Por qué una conclusión puede ser cierta aunque el argumento sea falaz?',
   'Reescribe una de las frases del mensaje para que sea un argumento válido.',
   'Redacta una respuesta asertiva al mensaje, con un siguiente paso concreto.'],
  'fuentes': 'Situación ficticia elaborada con fines didácticos; cualquier parecido con personas, colonias o instituciones reales es coincidencia. Marco teórico: Weston (2006), Las claves de la argumentación; Copi (2013), Introducción a la lógica.',
 },

 'guia': {
  'titulo': 'Detectar y corregir falacias',
  'minProduccion': 60,
  'activacion': {
   'titulo': 'el mensaje que todos reenvían',
   'etiqueta': 'Saberes previos · colonia',
   'html': '<p>«Todos lo dicen, así que debe ser cierto.» Frases así convencen rápido, pero no prueban nada. Son ejemplos de [[falacias|Razonamientos que parecen válidos pero no lo son porque su razón no apoya realmente la conclusión.]]: trampas del razonamiento que aparecen en las redes, la publicidad y las discusiones.</p>'
           '<p>Hoy aprenderás a reconocer seis de las más comunes, a corregirlas y a responder con asertividad, para dialogar sin caer en una pelea.</p>',
  },
  'diag': {
   'items': [
    {'t': 'Si muchas personas creen algo, entonces es verdad.', 'v': 'F', 'e': 'La cantidad de personas no prueba que una idea sea cierta.'},
    {'t': 'Atacar a quien habla no refuta lo que dice.', 'v': 'V', 'e': 'Es la falacia del ataque a la persona.'},
    {'t': 'Un argumento con falacia siempre tiene una conclusión falsa.', 'v': 'F', 'e': 'La conclusión puede ser cierta, pero el razonamiento no la prueba.'},
    {'t': 'Preguntar «¿con qué pruebas?» ayuda a detectar argumentos débiles.', 'v': 'V', 'e': 'Exige razones verificables.'}],
   'pregunta': 'Antes de estudiar: ¿qué mensaje reenviado has visto que te pareció convincente pero luego dudaste de él?'},
  'modulos': [
   {'tipo': 'tarjetas', 'titulo': 'Seis falacias frecuentes', 'intro': 'Toca cada tarjeta para girarla y leer la definición con un ejemplo.',
    'cards': [
     {'n': 'Ataque a la persona', 'ico': '🙅', 'html': '<p>Se critica a quien habla y no a su idea.</p><p><i>«No le hagan caso a Mario: ni terminó la escuela.»</i></p>'},
     {'n': 'Hombre de paja', 'ico': '🎭', 'html': '<p>Se deforma lo que dijo el otro para atacarlo con facilidad.</p><p><i>«Quieres reducir el ruido, entonces quieres prohibir las fiestas.»</i></p>'},
     {'n': 'Falso dilema', 'ico': '✌️', 'html': '<p>Se presentan solo dos opciones cuando hay más.</p><p><i>«O estás conmigo o estás contra mí.»</i></p>'},
     {'n': 'Generalización apresurada', 'ico': '🎯', 'html': '<p>Se saca una regla general de pocos casos.</p><p><i>«Dos vendedores me trataron mal; todos son groseros.»</i></p>'},
     {'n': 'Apelación a la mayoría', 'ico': '👥', 'html': '<p>Se afirma que algo es cierto porque muchos lo creen.</p><p><i>«Todos comparten este mensaje, debe ser verdad.»</i></p>'},
     {'n': 'Pendiente resbaladiza', 'ico': '⛷️', 'html': '<p>Se afirma, sin pruebas, que un paso llevará a un desastre.</p><p><i>«Si hoy permitimos esto, mañana nadie respetará nada.»</i></p>'}]},
   {'tipo': 'tabla', 'titulo': 'Cómo detectar y corregir', 'intro': 'Filtra por tipo y compara la señal de alerta con la forma de corregir.',
    'cols': ['Tipo', 'Falacia', 'Señal de alerta', 'Cómo corregirla'], 'filtroCol': 0,
    'filas': [
     ['Contra la persona', 'Ataque a la persona', 'Se habla de quién es, no de lo que dice', 'Responder a la idea con razones'],
     ['Contra la persona', 'Hombre de paja', 'Se atribuye al otro algo que no dijo', 'Citar con exactitud lo que dijo'],
     ['Falsas opciones', 'Falso dilema', 'Solo se ofrecen dos salidas', 'Buscar una tercera opción'],
     ['Poca base', 'Generalización apresurada', 'Pocos casos y palabras como siempre o todos', 'Pedir más datos o limitar la afirmación'],
     ['Poca base', 'Apelación a la mayoría', 'Todos o la mayoría lo dicen', 'Pedir pruebas, no popularidad'],
     ['Poca base', 'Pendiente resbaladiza', 'Cadena de consecuencias sin pruebas', 'Exigir evidencia de cada paso']]},
   {'tipo': 'lectura', 'titulo': 'Responder con asertividad',
    'html': '<p>Cuando detectes una falacia, responde con tres pasos: <b>1)</b> reconoce la preocupación del otro («entiendo que te preocupa…»); <b>2)</b> señala el problema del razonamiento sin atacar a la persona («esa razón no demuestra tu punto porque…»); <b>3)</b> propón un siguiente paso («podemos revisar los datos…»).</p>'
            '<p>La meta no es ganar, sino mejorar la conversación para llegar a un consenso.</p>'},
   {'tipo': 'acordeon', 'titulo': 'Tres preguntas antes de creer o compartir', 'intro': 'Abre cada pregunta y mira cómo usarla.',
    'items': [
     {'t': '¿Quién lo dice y qué sabe del tema?', 'html': '<p>Revisa la fuente. Si no hay fuente, desconfía.</p>'},
     {'t': '¿Con qué pruebas?', 'html': '<p>Busca datos, ejemplos o documentos, no solo opiniones.</p>'},
     {'t': '¿Hay otras opciones?', 'html': '<p>Si el mensaje dice «solo hay dos caminos», pregúntate cuál falta.</p>'}]},
  ],
  'glosario': [
   ['Falacia', 'Razonamiento que parece válido pero no lo es.'],
   ['Ataque a la persona', 'Falacia que critica a quien habla y no a su idea.'],
   ['Hombre de paja', 'Falacia que deforma la postura del otro para atacarla.'],
   ['Falso dilema', 'Falacia que presenta solo dos opciones cuando hay más.'],
   ['Generalización apresurada', 'Falacia que saca una regla general de pocos casos.'],
   ['Apelación a la mayoría', 'Falacia que da por cierto algo porque muchos lo creen.'],
   ['Pendiente resbaladiza', 'Falacia que anuncia sin pruebas una cadena de desastres.']],
  'pausa': 'piensa en un mensaje o anuncio reciente. ¿Qué falacia contenía y cómo lo habrías corregido?',
  'practicaA': {'titulo': 'Actividad A · ¿Qué falacia es?', 'intro': 'Lee cada frase y elige la falacia que contiene.', 'tipo': 'op',
   'items': [
    {'c': '«No le hagan caso a Mario sobre el presupuesto: ni siquiera terminó la escuela.»', 'o': ['Ataque a la persona', 'Falso dilema', 'Apelación a la mayoría', 'Pendiente resbaladiza'], 'k': 0, 'e': 'Critica a la persona, no a su propuesta.'},
    {'c': '«O apoyas mi propuesta o no te importa la comunidad.»', 'o': ['Hombre de paja', 'Falso dilema', 'Generalización apresurada', 'Ataque a la persona'], 'k': 1, 'e': 'Presenta solo dos opciones.'},
    {'c': '«Dos vendedores del mercado me trataron mal; todos los vendedores son groseros.»', 'o': ['Falso dilema', 'Apelación a la mayoría', 'Generalización apresurada', 'Hombre de paja'], 'k': 2, 'e': 'Saca una regla general de dos casos.'},
    {'c': '«Todos mis vecinos comparten este mensaje, así que debe ser verdad.»', 'o': ['Apelación a la mayoría', 'Ataque a la persona', 'Pendiente resbaladiza', 'Falso dilema'], 'k': 0, 'e': 'Da por cierto algo porque muchos lo creen.'},
    {'c': '«Si permitimos un día sin uniforme, pronto nadie irá a clases y el colegio cerrará.»', 'o': ['Hombre de paja', 'Generalización apresurada', 'Pendiente resbaladiza', 'Ataque a la persona'], 'k': 2, 'e': 'Anuncia sin pruebas una cadena de desastres.'},
    {'c': '«Dices que hay que reducir el ruido de las fiestas; entonces quieres prohibir que nos divirtamos.»', 'o': ['Falso dilema', 'Hombre de paja', 'Apelación a la mayoría', 'Generalización apresurada'], 'k': 1, 'e': 'Deforma lo que dijo el otro.'}]},
  'practicaB': {'titulo': 'Actividad B · Gimnasio mental: clasifica las falacias', 'intro': 'Clasifica cada frase en la falacia que contiene. Tu puntaje cuenta como parte de la evidencia.', 'tipo': 'clasif',
   'categorias': ['Ataque a la persona', 'Falso dilema', 'Generalización apresurada', 'Apelación a la mayoría'],
   'items': [
    {'t': '¿Por qué escucharla si ella ni siquiera vive aquí?', 'k': 'Ataque a la persona', 'e': 'Se critica a quien habla.'},
    {'t': 'Su propuesta no vale: es muy joven para opinar.', 'k': 'Ataque a la persona', 'e': 'Se descalifica a la persona, no la propuesta.'},
    {'t': 'O se cierra la cancha o la usan los vagos; no hay otra opción.', 'k': 'Falso dilema', 'e': 'Presenta solo dos opciones.'},
    {'t': 'Si no apoyas esto, estás contra todos nosotros.', 'k': 'Falso dilema', 'e': 'Reduce la postura a dos extremos.'},
    {'t': 'Esa aplicación falló una vez; todas las aplicaciones son un fraude.', 'k': 'Generalización apresurada', 'e': 'Una regla general a partir de un caso.'},
    {'t': 'Conocí a un empleado impuntual; los jóvenes no saben trabajar.', 'k': 'Generalización apresurada', 'e': 'Generaliza desde un solo caso.'},
    {'t': 'Casi todo el pueblo compra esa marca, así que debe ser la mejor.', 'k': 'Apelación a la mayoría', 'e': 'Usa la popularidad como prueba.'},
    {'t': 'Lo dice todo el grupo de WhatsApp, así que es cierto.', 'k': 'Apelación a la mayoría', 'e': 'La cantidad no prueba la verdad.'}]},
  'produccion': [
   'Detección: elige un mensaje reenviado, un anuncio o un comentario de redes (sin nombres) y subraya al menos dos falacias, indicando el tipo y por qué lo son.',
   'Corrección: reescribe cada frase falaz para que sea un argumento válido, con una razón verificable.',
   'Respuesta asertiva: redacta tres a cinco líneas respondiendo al mensaje con los tres pasos de la lectura.'],
  'foro': {'intro': 'En el foro <b>Una falacia en mi entorno</b> compartirás un ejemplo. Prepara aquí tu borrador:', 'pasos': ['Describe el mensaje o anuncio sin nombres.', 'Indica la falacia y por qué lo es.', 'Escribe cómo lo corregirías.', 'Escribe al menos cuatro líneas.']},
  'metas': ['Reconozco seis falacias frecuentes.', 'Corrijo argumentos falaces.', 'Respondo con asertividad.', 'Pregunto antes de creer o compartir.'],
 },

 'foro': {'titulo': 'Una falacia en mi entorno',
  'pregunta': '¿Qué mensaje, anuncio o comentario reciente contenía una falacia y cómo lo corregirías?',
  'pasos': ['Describe el ejemplo sin nombres ni datos personales.', 'Identifica la falacia y explica por qué lo es.', 'Reescribe la frase como un argumento válido.'],
  'extension': 'Tu respuesta debe tener al menos 4 líneas.',
  'despues': 'comenta la publicación de un compañero y comprueba si identificó bien la falacia, con respeto.'},

 'evidencia': {'titulo': 'Evidencia Semana 5', 'puntos': 10, 'tipo': 'Actividad práctica 3',
  'producto': 'la detección y corrección de falacias, la respuesta asertiva y el resultado del gimnasio mental (Actividad B de la guía).',
  'rubrica': [['Falacias detectadas y explicadas correctamente', '4 pts', '2-3 pts', '0-1 pts'], ['Corrección con razones verificables', '3 pts', '2 pts', '0-1 pts'], ['Respuesta asertiva con tres pasos', '2 pts', '1 pt', '0 pts'], ['Puntuación del gimnasio mental completada', '1 pt', '0.5 pts', '0 pts']]},
}
