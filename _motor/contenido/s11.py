UNIDAD2 = 'Estrategias lectoras y literatura hispanoamericana'
COMP3 = 'Desarrolla habilidades lectoras para comprender textos funcionales o literarios.'
IND31 = 'Utiliza destrezas de lectura que le facilitan la comprensión de lo que lee.'

# Texto de práctica para medir velocidad (ficticio)
TEXTO = ('Cada sábado, doña Marta abre su puesto en el mercado antes de que salga el sol. '
         'Primero acomoda las verduras en cajas de madera y coloca los tomates al frente, porque son lo que más se vende. '
         'Después enciende una radio pequeña y prepara el café para los vecinos que llegan temprano. '
         'A las siete de la mañana comienzan las compras: unos buscan cebolla, otros piden chile y algunos solo vienen a platicar. '
         'Cerca del mediodía, cuando el sol calienta fuerte, ella reparte las verduras que sobraron entre las familias que más lo necesitan. '
         'Por la tarde cuenta las ganancias, limpia el puesto y se va a casa. '
         'Aunque termina cansada, dice que lo mejor del día es saludar a la gente y sentirse parte de la comunidad.')
NPAL = len(TEXTO.split())


def bloques(txt, n=4):
    p = txt.split()
    return ' | '.join(' '.join(p[i:i + n]) for i in range(0, len(p), n))


SEMANA = {
 'num': '11', 'unidad': 'II',
 'unidadNombre': UNIDAD2,
 'indicadorCorto': 'Indicador 3.1',
 'competencia': {'n': 'Competencia 3 · CNB', 't': COMP3},
 'indicador': {'n': 'Indicador de logro 3.1', 't': IND31},
 'seccion': {
   'unidadCorta': 'Estrategias lectoras',
   'titulo': 'Secuencia de eventos, detalles relevantes y lectura rápida',
   'sub': 'Leer más rápido solo sirve si sigues entendiendo. Aprende a ordenar los hechos de un texto, distinguir los detalles que importan y entrenar tu vista con fijaciones.',
   'contenidos': 'Competencia 3 · Indicador 3.1. Secuencia de eventos (primero, luego, después, finalmente). Detalles relevantes e irrelevantes. Lectura rápida: fijaciones, sacadas y regresiones. Velocidad lectora y comprensión.',
   'sincronica': 'Sesión en vivo: lectura cronometrada en grupo y comparación de estrategias.',
   'evaluacion': 'Registro de velocidad y comprensión más la guía en PDF (escala de rango). Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Leer rápido sin perder el sentido',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 11 · Cápsula audiovisual', 'sub': 'Secuencia, detalles y lectura rápida',
    'l1': 'Leer más rápido', 'l2': 'y entender mejor', 'tag': 'Fijaciones, secuencia y detalles', 'emo': '⏱️', 'bolas': 7,
    'voz': 'Leer más rápido no sirve de nada si no entiendes. Hoy aprenderás a ordenar los hechos de un texto, a separar los detalles importantes y a entrenar la vista para leer con más fluidez.'},
   {'tipo': 'tarjetas', 'titulo': 'Cómo se mueven los ojos', 'sub': 'Tres conceptos.',
    'cards': [['👁️', 'Fijación', 'Pausa breve para', 'captar palabras'], ['➡️', 'Sacada', 'Salto del ojo', 'a la siguiente fijación'], ['↩️', 'Regresión', 'Volver atrás sin', 'necesidad']],
    'voz': 'Al leer, los ojos no avanzan de forma continua. Se detienen en pequeñas pausas llamadas fijaciones, para captar un grupo de palabras. Luego saltan a la siguiente fijación, y ese salto se llama sacada. Cuando se vuelve atrás sin necesidad, se produce una regresión.'},
   {'tipo': 'comparar', 'titulo': 'Palabra por palabra o en bloques', 'sub': 'Entrena tu vista.',
    'izq': {'emo': '🐢', 't': 'Palabra por palabra', 'items': ['Muchas fijaciones', 'Lectura lenta', 'Se pierde el sentido']},
    'der': {'emo': '🚀', 't': 'En bloques de palabras', 'items': ['Menos fijaciones', 'Más fluidez', 'Se capta la idea']}, 'vs': 'VS',
    'voz': 'Quien lee palabra por palabra hace muchas fijaciones y lee más lento. Quien lee en bloques de tres o cuatro palabras hace menos fijaciones y capta la idea con más fluidez. Es una habilidad que se entrena con práctica.'},
   {'tipo': 'metodo', 'titulo': 'Cómo ordenar los hechos', 'sub': 'La secuencia de eventos.', 'nota': 'Busca palabras que marquen el orden.',
    'pasos': [['1️⃣', 'Primero'], ['2️⃣', 'Luego'], ['3️⃣', 'Después'], ['🏁', 'Finalmente']],
    'voz': 'Para ordenar los hechos de un texto, busca palabras que marquen el orden: primero, luego, después y finalmente. Con ellas puedes reconstruir la secuencia de eventos aunque el texto los presente mezclados.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Leer rápido es leer mejor', 'sub': 'Primero entender.', 'emo': '🧠',
    'mito': ['Leer más rápido', 'siempre es mejor.'],
    'evid': [['🎯', 'La velocidad sirve', 'solo si comprendes.'], ['⚖️', 'Ajusta la velocidad', 'al tipo de texto.']],
    'voz': 'Un mito común es creer que leer más rápido siempre es mejor. Falso. La velocidad solo sirve si comprendes. Un contrato o un texto de estudio requiere ir más despacio que una noticia ligera.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora, a entrenar.',
    'ruta': [['💻', 'Guía: ordena y selecciona'], ['⏱️', 'Gimnasio: fijaciones y cronómetro'], ['📊', 'Evidencia: registro de lectura']],
    'frase': 'Más fluidez, la misma comprensión', 'emo': '⏱️',
    'voz': 'Esta semana ordenarás eventos, entrenarás tus fijaciones con el cronómetro lector y registrarás tu velocidad y tu comprensión. Más fluidez, la misma comprensión.'},
  ],
  'fuentes': 'Cassany, D. (2006). Tras las líneas. Anagrama; Solé, I. (1992). Estrategias de lectura. Graó; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'El sábado de doña Marta: secuencia y detalles',
  'sub': 'Una lectura para ordenar hechos, elegir detalles relevantes y medir tu velocidad',
  'gancho': 'Leerás un texto breve y ficticio sobre una vendedora de un mercado. Úsalo para ordenar la secuencia y para medir tu velocidad de lectura. (Texto ficticio con fines didácticos.)',
  'bloques': [
   ['El texto de práctica', '<p><i>%s</i></p><p>Este texto tiene <b>%d palabras</b>. Más adelante lo usarás con el cronómetro lector.</p>' % (TEXTO, NPAL)],
   ['La secuencia de eventos', '<p>La <b>secuencia de eventos</b> es el orden en que ocurren los hechos. En el texto, doña Marta <b>primero</b> acomoda las verduras; <b>después</b> enciende la radio y prepara el café; <b>a las siete</b> empiezan las compras; <b>cerca del mediodía</b> reparte lo que sobró; y <b>por la tarde</b> cuenta las ganancias y se va a casa. Palabras como primero, luego, después, mientras, al final y expresiones de tiempo señalan el orden.</p>'],
   ['Detalles relevantes e irrelevantes', '<p>No todos los datos de un texto pesan igual. Los <b>detalles relevantes</b> sirven para entender las ideas principales: que doña Marta reparte las verduras sobrantes explica su vínculo con la comunidad. Los <b>detalles irrelevantes</b> adornan, pero no son necesarios: la marca de la radio o el color de las cajas. Pregúntate: «¿si quito este dato, cambia la idea del texto?». Si no cambia, es poco relevante.</p>'],
   ['Cómo se mueven los ojos al leer', '<p>Al leer, los ojos avanzan a saltos. En cada <b>fijación</b> captan un grupo de palabras; después dan una <b>sacada</b>, que es el salto hasta la siguiente fijación. Los lectores poco entrenados hacen muchas fijaciones (casi palabra por palabra) y suelen hacer <b>regresiones</b>, es decir, vuelven atrás sin necesidad.</p>'],
  ],
  'bloques2': [
   ['Entrenar las fijaciones', '<p>Se puede entrenar la vista para captar bloques de <b>tres o cuatro palabras</b> en cada fijación. En la guía encontrarás el mismo texto dividido en bloques con líneas verticales. Mueve los ojos de bloque en bloque, sin regresar, y sin pronunciar mentalmente cada palabra. Al principio parecerá extraño; con práctica, la lectura se vuelve más fluida.</p>'],
   ['El cronómetro lector', '<p>Para medir tu velocidad, cronometra cuánto tardas en leer el texto en silencio. Divide el número de palabras entre los minutos. Por ejemplo, si lees %d palabras en 1 minuto y medio (1.5), tu velocidad es de unas %d palabras por minuto. Después contesta preguntas de comprensión: si fallas muchas, vas demasiado rápido. Muchas personas adultas leen alrededor de 200 a 250 palabras por minuto en textos sencillos, pero esto varía mucho según el texto y el lector.</p>' % (NPAL, round(NPAL / 1.5))],
   ['Comprensión primero', '<p>El objetivo no es batir un récord, sino leer con fluidez <b>entendiendo</b>. Una buena práctica es registrar cada vez tu velocidad y tu porcentaje de comprensión. Si la velocidad sube y la comprensión se mantiene, estás mejorando. Si la comprensión baja, conviene reducir un poco el ritmo.</p>'],
   ['Por qué importa en tu vida', '<p>Leer con fluidez te ahorra tiempo al estudiar, al revisar documentos o al informarte. Y saber ordenar los hechos y distinguir lo relevante te ayuda a explicar lo leído con claridad.</p>'],
  ],
  'linea': [['Primero', 'Acomoda las verduras'], ['Después', 'Enciende la radio y prepara el café'], ['Cerca del mediodía', 'Reparte lo que sobró'], ['Por la tarde', 'Cuenta ganancias y se va a casa']],
  'preguntas': [
   'Ordena en cinco pasos lo que hace doña Marta durante el día.',
   'Menciona un detalle relevante y uno irrelevante del texto, y explica por qué.',
   'Explica con tus palabras qué son una fijación, una sacada y una regresión.',
   'Si lees el texto en 1 minuto y 30 segundos, ¿cuántas palabras por minuto lees?'],
  'fuentes': 'Texto ficticio elaborado con fines didácticos. Marco teórico: Cassany (2006), Tras las líneas; Solé (1992), Estrategias de lectura. Las velocidades citadas son referenciales y varían con el texto y el lector.',
 },

 'guia': {
  'titulo': 'Ordena, selecciona y entrena tu vista',
  'minProduccion': 60,
  'activacion': {
   'titulo': 'leer con fluidez',
   'etiqueta': 'Saberes previos · lectura',
   'html': '<p>Algunas personas terminan un texto muy rápido y no recuerdan nada; otras lo leen muy despacio y se cansan. La [[lectura fluida|Lectura que avanza a buen ritmo, en bloques de palabras, sin perder la comprensión.]] busca un equilibrio: buen ritmo y buena comprensión.</p>'
           '<p>Hoy ordenarás los hechos de un texto, elegirás los detalles relevantes, entrenarás tus fijaciones y medirás tu velocidad con un cronómetro lector.</p>',
  },
  'diag': {
   'items': [
    {'t': 'Los ojos avanzan de forma continua sobre las líneas.', 'v': 'F', 'e': 'Avanzan por fijaciones y sacadas.'},
    {'t': 'Leer en bloques de palabras puede aumentar la fluidez.', 'v': 'V', 'e': 'Se hacen menos fijaciones.'},
    {'t': 'Volver atrás sin necesidad se llama regresión.', 'v': 'V', 'e': 'Es un hábito que conviene reducir.'},
    {'t': 'Leer rápido siempre es mejor que leer despacio.', 'v': 'F', 'e': 'Lo importante es comprender; la velocidad se ajusta al texto.'}],
   'pregunta': 'Antes de estudiar: ¿cuánto tiempo crees que tardas en leer una página? ¿Qué tanto recuerdas después?'},
  'modulos': [
   {'tipo': 'linea', 'titulo': 'Cómo se mueve la vista al leer', 'intro': 'Recorre cada paso para entender los movimientos de los ojos.',
    'eventos': [
     {'f': 'Paso 1', 't': 'Fijación', 'html': 'Los ojos se detienen un instante y captan un grupo de palabras.'},
     {'f': 'Paso 2', 't': 'Sacada', 'html': 'Los ojos saltan hasta la siguiente fijación. Durante el salto casi no se capta información.'},
     {'f': 'Paso 3', 't': 'Regresión', 'html': 'A veces los ojos vuelven atrás. Conviene reducir las regresiones innecesarias.'},
     {'f': 'Paso 4', 't': 'Entrenamiento', 'html': 'Con práctica se amplían las fijaciones a tres o cuatro palabras y se reduce el número de pausas.'}]},
   {'tipo': 'lectura', 'titulo': 'Gimnasio mental · Entrenamiento de fijaciones',
    'html': '<p>Lee el texto en bloques. Fija la vista en cada grupo de palabras, salta al siguiente y <b>no regreses</b>. Cada línea vertical marca el siguiente bloque.</p><p style="line-height:2;"><i>%s</i></p>' % bloques(TEXTO)},
   {'tipo': 'tabla', 'titulo': 'Cronómetro lector y registro', 'intro': 'Esta tabla muestra cómo calcular tu velocidad; usa los datos de tu lectura en tu evidencia.',
    'cols': ['Paso', 'Qué haces', 'Cómo se calcula', 'Ejemplo con %d palabras' % NPAL], 'filtroCol': 0,
    'filas': [
     ['1', 'Cronometra la lectura en silencio', 'Anota los segundos', '90 segundos'],
     ['2', 'Convierte a minutos', 'Segundos ÷ 60', '90 ÷ 60 = 1.5 minutos'],
     ['3', 'Calcula la velocidad', 'Palabras ÷ minutos', '%d ÷ 1.5 = %d palabras por minuto' % (NPAL, round(NPAL / 1.5))],
     ['4', 'Responde 5 preguntas de comprensión', 'Aciertos ÷ 5 × 100', '4 aciertos = 80 por ciento'],
     ['5', 'Registra los dos datos', 'Velocidad y comprensión', '%d ppm · 80 por ciento' % round(NPAL / 1.5)],
     ['6', 'Compara con tu lectura anterior', 'Si sube la velocidad y se mantiene la comprensión, mejoras', 'Meta: mantener 80 por ciento o más']]},
   {'tipo': 'acordeon', 'titulo': 'Cómo ordenar un texto cronológicamente', 'intro': 'Abre cada consejo.',
    'items': [
     {'t': 'Busca palabras de orden', 'html': '<p>Primero, luego, después, mientras, al final, antes de, finalmente.</p>'},
     {'t': 'Busca expresiones de tiempo', 'html': '<p>A las siete, por la tarde, cerca del mediodía, al día siguiente.</p>'},
     {'t': 'Numera los hechos', 'html': '<p>Escribe 1, 2, 3… junto a cada hecho antes de ordenarlos en tu cuaderno.</p>'}]},
  ],
  'glosario': [
   ['Secuencia de eventos', 'Orden en que ocurren los hechos de un texto.'],
   ['Detalle relevante', 'Dato necesario para entender las ideas principales.'],
   ['Fijación', 'Pausa breve de los ojos para captar un grupo de palabras.'],
   ['Sacada', 'Salto de los ojos hacia la siguiente fijación.'],
   ['Regresión', 'Volver atrás al leer sin necesidad.'],
   ['Velocidad lectora', 'Cantidad de palabras que se leen por minuto.'],
   ['Comprensión lectora', 'Capacidad de entender lo que se lee.']],
  'pausa': 'repite el entrenamiento de bloques una vez más. ¿Notas que tu vista avanza con menos pausas?',
  'practicaA': {'titulo': 'Actividad A · Conceptos de lectura rápida', 'intro': 'Lee cada pregunta y elige la respuesta correcta.', 'tipo': 'op',
   'items': [
    {'c': 'La pausa breve de los ojos para captar palabras se llama…', 'o': ['sacada', 'fijación', 'regresión', 'síntesis'], 'k': 1, 'e': 'Es la fijación.'},
    {'c': 'El salto de los ojos hacia la siguiente fijación es la…', 'o': ['sacada', 'fijación', 'idea principal', 'regresión'], 'k': 0, 'e': 'Es la sacada.'},
    {'c': 'Volver atrás sin necesidad mientras se lee es una…', 'o': ['fijación', 'regresión', 'síntesis', 'predicción'], 'k': 1, 'e': 'Es una regresión.'},
    {'c': 'Para calcular palabras por minuto se divide…', 'o': ['minutos entre palabras', 'palabras entre minutos', 'segundos entre palabras', 'aciertos entre minutos'], 'k': 1, 'e': 'Palabras ÷ minutos.'},
    {'c': '«Primero, luego, después y finalmente» sirven para marcar…', 'o': ['la idea principal', 'la secuencia de eventos', 'el tema', 'las regresiones'], 'k': 1, 'e': 'Señalan el orden de los hechos.'},
    {'c': 'Un detalle irrelevante es el que…', 'o': ['cambia la idea del texto', 'se puede quitar sin cambiar la idea principal', 'es siempre una cifra', 'es la conclusión'], 'k': 1, 'e': 'No afecta las ideas principales.'}]},
  'practicaB': {'titulo': 'Actividad B · Ordena la secuencia', 'intro': 'Clasifica cada hecho del texto de doña Marta en el momento del día en que ocurre.', 'tipo': 'clasif',
   'categorias': ['Al amanecer', 'Durante la mañana', 'Por la tarde'],
   'items': [
    {'t': 'Acomoda las verduras en cajas de madera', 'k': 'Al amanecer', 'e': 'Lo hace antes de que salga el sol.'},
    {'t': 'Coloca los tomates al frente', 'k': 'Al amanecer', 'e': 'Parte del acomodo inicial.'},
    {'t': 'Enciende la radio y prepara el café', 'k': 'Al amanecer', 'e': 'Ocurre antes de las primeras compras.'},
    {'t': 'A las siete empiezan las compras', 'k': 'Durante la mañana', 'e': 'Es una hora de la mañana.'},
    {'t': 'Cerca del mediodía reparte las verduras sobrantes', 'k': 'Durante la mañana', 'e': 'Es antes del mediodía.'},
    {'t': 'Cuenta las ganancias', 'k': 'Por la tarde', 'e': 'Lo hace por la tarde.'},
    {'t': 'Limpia el puesto y se va a casa', 'k': 'Por la tarde', 'e': 'Es el cierre del día.'}]},
  'produccion': [
   'Cronómetro lector: lee el texto de doña Marta en silencio, cronométrate, calcula tus palabras por minuto y responde cinco preguntas de comprensión que inventes sobre el texto.',
   'Registro: repite la lectura con el entrenamiento en bloques y anota de nuevo velocidad y comprensión. Compara los dos resultados.',
   'Secuencia y detalles: ordena en seis pasos los hechos del texto y elige dos detalles relevantes y uno irrelevante, explicando tu criterio.'],
  'foro': {'intro': 'En el foro <b>Mi lectura cronometrada</b> compartirás tus resultados. Prepara aquí tu borrador:', 'pasos': ['Escribe tu velocidad y tu comprensión en la primera lectura.', 'Escribe tus resultados después del entrenamiento.', 'Explica qué cambió.', 'Escribe al menos cuatro líneas.']},
  'metas': ['Ordeno la secuencia de eventos.', 'Distingo detalles relevantes.', 'Entreno mis fijaciones.', 'Registro velocidad y comprensión.'],
 },

 'foro': {'titulo': 'Mi lectura cronometrada',
  'pregunta': '¿Cuál fue tu velocidad lectora y tu comprensión antes y después del entrenamiento de fijaciones? ¿Qué notaste?',
  'pasos': ['Escribe tus palabras por minuto y tu porcentaje de comprensión en la primera lectura.', 'Escribe los resultados de la segunda lectura.', 'Explica qué cambió y qué harás para mejorar.'],
  'extension': 'Tu respuesta debe tener al menos 4 líneas.',
  'despues': 'comenta los resultados de un compañero y comparte un consejo.'},

 'evidencia': {'titulo': 'Evidencia Semana 11', 'puntos': 10, 'tipo': 'Registro de lectura',
  'producto': 'el registro de velocidad y comprensión (dos lecturas), la secuencia de eventos y la guía en PDF.',
  'rubrica': [['Registro de velocidad y comprensión completo y coherente', '3 pts', '2 pts', '0-1 pts'], ['Secuencia ordenada correctamente', '3 pts', '2 pts', '0-1 pts'], ['Detalles relevantes seleccionados con criterio', '2 pts', '1 pt', '0 pts'], ['Prácticas resueltas y reflexión propia', '2 pts', '1 pt', '0 pts']]},
}
