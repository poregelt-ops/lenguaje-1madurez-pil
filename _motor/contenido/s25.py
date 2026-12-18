UNIDAD3 = 'Normativa ortográfica y proceso de redacción'
COMP4 = 'Elabora diferentes tipos de textos, siguiendo la normativa del idioma, para los que selecciona la estructura adecuada a sus intenciones comunicativas.'
IND44 = 'Tilda las palabras que así lo requieren en los textos que escribe.'

SINTILDE = ('El murcielago volo sobre el arbol cerca del lago. Mi papa compro un telefono y un cafe en la estacion.')

SEMANA = {
 'num': '25', 'unidad': 'III',
 'unidadNombre': UNIDAD3,
 'indicadorCorto': 'Indicador 4.4',
 'competencia': {'n': 'Competencia 4 · CNB', 't': COMP4},
 'indicador': {'n': 'Indicador de logro 4.4', 't': IND44},
 'seccion': {
   'unidadCorta': 'Acentuación',
   'titulo': 'Acentuación: sílaba tónica, palabras agudas, graves y esdrújulas',
   'sub': 'Toda palabra tiene una sílaba que se pronuncia con más fuerza. Aprende a encontrarla y a decidir cuándo lleva tilde.',
   'contenidos': 'Competencia 4 · Indicador 4.4. Sílaba tónica y átona. Acento prosódico y acento ortográfico. Reglas generales de acentuación: palabras agudas, graves, esdrújulas y sobresdrújulas.',
   'sincronica': 'Sesión en vivo: taller de tildación de un texto sin tildes.',
   'evaluacion': 'Guía en PDF con un texto tildado correctamente (lista de cotejo). Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'El mapa del acento en español',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 25 · Cápsula audiovisual', 'sub': 'Acentuación',
    'l1': 'Dónde cae', 'l2': 'la fuerza', 'tag': 'Agudas, graves y esdrújulas', 'emo': '🗺️', 'bolas': 7,
    'voz': 'Toda palabra tiene una sílaba que suena más fuerte que las demás. Hoy aprenderás a encontrarla y a saber cuándo la palabra lleva tilde.'},
   {'tipo': 'comparar', 'titulo': 'Acento prosódico y ortográfico', 'sub': 'No es lo mismo.',
    'izq': {'emo': '🔊', 't': 'Acento prosódico', 'items': ['Fuerza al pronunciar', 'Toda palabra lo tiene', 'No siempre se escribe']},
    'der': {'emo': '✍️', 't': 'Acento ortográfico', 'items': ['Es la tilde escrita', 'Solo algunas palabras', 'Sigue reglas']}, 'vs': 'VS',
    'voz': 'El acento prosódico es la fuerza con que pronunciamos una sílaba, y toda palabra lo tiene. El acento ortográfico es la tilde escrita, y solo algunas palabras la llevan, según unas reglas.'},
   {'tipo': 'tarjetas', 'titulo': 'Tres tipos de palabras', 'sub': 'Según dónde cae la fuerza.',
    'cards': [['🔚', 'Aguda', 'Fuerza en la', 'última sílaba'], ['🔙', 'Grave', 'Fuerza en la', 'penúltima sílaba'], ['⏪', 'Esdrújula', 'Fuerza en la', 'antepenúltima']],
    'voz': 'La palabra aguda tiene la fuerza en la última sílaba, como canción. La grave, en la penúltima, como árbol. Y la esdrújula, en la antepenúltima, como teléfono.'},
   {'tipo': 'tarjetas', 'titulo': 'Cuándo llevan tilde', 'sub': 'Reglas generales.',
    'cards': [['🔚', 'Agudas', 'Tilde si terminan en', 'n, s o vocal'], ['🔙', 'Graves', 'Tilde si no terminan en', 'n, s ni vocal'], ['⏪', 'Esdrújulas', 'Siempre llevan', 'tilde']],
    'voz': 'Las agudas llevan tilde si terminan en ene, ese o vocal, como canción y café. Las graves llevan tilde si no terminan en ene, ese ni vocal, como árbol y lápiz. Y las esdrújulas siempre llevan tilde, como teléfono.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · La tilde es decoración', 'sub': 'Puede cambiar el significado.', 'emo': '✒️',
    'mito': ['La tilde es solo', 'un adorno.'],
    'evid': [['🔀', 'Cambia el significado:', 'papa y papá.'], ['⏱️', 'Y el tiempo verbal:', 'canto y cantó.']],
    'voz': 'Un mito común es creer que la tilde es solo un adorno. Falso. Puede cambiar el significado, como papa y papá, o el tiempo del verbo, como canto y cantó.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora, a tildar.',
    'ruta': [['📄', 'Lectura: reglas de acentuación'], ['💻', 'Guía: taller de tildación'], ['📥', 'Evidencia: texto tildado']],
    'frase': 'Separa, ubica y decide', 'emo': '🗺️',
    'voz': 'Esta semana leerás las reglas, tildarás un texto en la guía y entregarás tu texto en PDF. Recuerda: separa en sílabas, ubica la fuerza y decide.'},
  ],
  'fuentes': 'Real Academia Española y ASALE (2010). Ortografía de la lengua española; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'El mapa del acento: reglas generales de tildación',
  'sub': 'Una lectura para decidir cuándo una palabra lleva tilde',
  'gancho': 'Con tres pasos puedes saber si una palabra lleva tilde: separar en sílabas, ubicar la sílaba tónica y aplicar la regla. (Según la Ortografía de la RAE.)',
  'bloques': [
   ['Sílaba tónica y sílaba átona', '<p>La <b>sílaba tónica</b> es la que se pronuncia con más fuerza (en «ca-NCIÓN», es «ción»). Las demás son <b>átonas</b>. Esa fuerza es el <b>acento prosódico</b>. La <b>tilde</b> (´) es el acento ortográfico: la marca escrita que ponemos cuando la regla lo exige.</p>'],
   ['Palabras agudas', '<p>Son <b>agudas</b> las palabras cuya sílaba tónica es la <b>última</b>: can-<b>ción</b>, ca-<b>fé</b>, re-<b>loj</b>. Llevan tilde solo si terminan en <b>n, s o vocal</b>: canción, café, jamás. No la llevan reloj, papel ni ciudad.</p>'],
   ['Palabras graves', '<p>Son <b>graves</b> las que tienen la tónica en la <b>penúltima</b> sílaba: <b>ár</b>-bol, <b>mesa</b>, <b>lá</b>-piz. Llevan tilde si <b>no</b> terminan en n, s o vocal: árbol, lápiz, cárcel. No la llevan mesa, joven ni cantan.</p>'],
   ['Esdrújulas y sobresdrújulas', '<p>Son <b>esdrújulas</b> las que tienen la tónica en la <b>antepenúltima</b>: <b>te</b>-lé-fo-no, <b>mur</b>-cié-la-go, <b>pá</b>-ja-ro. <b>Siempre</b> llevan tilde. Las <b>sobresdrújulas</b>, con la tónica antes de la antepenúltima, como «cómpramelo» o «llévatelo», también siempre la llevan.</p>'],
  ],
  'bloques2': [
   ['Los tres pasos', '<p><b>1)</b> Separa la palabra en sílabas. <b>2)</b> Ubica la sílaba tónica (di la palabra en voz alta, alargándola). <b>3)</b> Clasifícala como aguda, grave o esdrújula y aplica la regla. Ejemplo: «lápiz» → lá-piz → tónica en lá → grave → termina en z (no n, s ni vocal) → lleva tilde.</p>'],
   ['Un texto para tildar', '<p>Observa el texto sin tildes: <i>%s</i> Las palabras que necesitan tilde son: murciélago, voló, árbol, papá, compró, teléfono, café y estación.</p>' % SINTILDE],
   ['Errores frecuentes', '<p>Poner tilde a todas las agudas («reló»), olvidar la tilde en las esdrújulas («telefono»), creer que la tilde cambia la pronunciación en lugar de marcarla, o tildar palabras de una sola sílaba sin necesidad.</p>'],
   ['Por qué importa en tu vida', '<p>La tilde evita confusiones («esta» y «está» ya se verán la próxima semana) y muestra cuidado en tus escritos, sobre todo en medios digitales, donde es fácil omitirla.</p>'],
  ],
  'linea': [['Separa', 'En sílabas'], ['Ubica', 'La sílaba tónica'], ['Clasifica', 'Aguda, grave o esdrújula'], ['Aplica', 'La regla de la tilde']],
  'preguntas': [
   'Explica la diferencia entre acento prosódico y acento ortográfico.',
   'Separa en sílabas y clasifica: ventana, canción, teléfono, árbol.',
   'Explica por qué «lápiz» lleva tilde y «mesa» no.',
   'Escribe tres palabras esdrújulas que uses a diario.'],
  'fuentes': 'Ejemplos elaborados con fines didácticos. Marco teórico: RAE y ASALE (2010), Ortografía de la lengua española.',
 },

 'guia': {
  'titulo': 'Taller de tildación',
  'minProduccion': 60,
  'activacion': {
   'titulo': 'sentir la fuerza de las palabras',
   'etiqueta': 'Saberes previos · acentuación',
   'html': '<p>Di en voz alta «papá» y «papa». ¿Notas dónde cae la fuerza? Esa fuerza se llama [[sílaba tónica|Sílaba de la palabra que se pronuncia con más intensidad.]] y es la clave para saber si lleva tilde.</p>'
           '<p>Hoy aprenderás a separar, ubicar y decidir, y tildarás un texto completo.</p>',
  },
  'diag': {
   'items': [
    {'t': 'Toda palabra tiene una sílaba tónica.', 'v': 'V', 'e': 'Aunque no siempre lleve tilde.'},
    {'t': 'Las esdrújulas siempre llevan tilde.', 'v': 'V', 'e': 'Sin excepción.'},
    {'t': 'Todas las palabras agudas llevan tilde.', 'v': 'F', 'e': 'Solo las que terminan en n, s o vocal.'},
    {'t': '«Mesa» es una palabra grave.', 'v': 'V', 'e': 'La fuerza cae en la penúltima sílaba.'}],
   'pregunta': 'Antes de estudiar: ¿qué palabras sueles escribir sin tilde por no saber si la llevan?'},
  'modulos': [
   {'tipo': 'tabla', 'titulo': 'Reglas de tildación', 'intro': 'Filtra por tipo de palabra.',
    'cols': ['Tipo', 'Dónde cae la fuerza', 'Cuándo lleva tilde', 'Ejemplos'], 'filtroCol': 0,
    'filas': [
     ['Aguda', 'Última sílaba', 'Si termina en n, s o vocal', 'canción, café, jamás'],
     ['Aguda', 'Última sílaba', 'Sin tilde si termina en otra letra', 'reloj, papel, ciudad'],
     ['Grave', 'Penúltima sílaba', 'Si NO termina en n, s o vocal', 'árbol, lápiz, cárcel'],
     ['Grave', 'Penúltima sílaba', 'Sin tilde si termina en n, s o vocal', 'mesa, joven, cantan'],
     ['Esdrújula', 'Antepenúltima', 'Siempre', 'teléfono, pájaro, murciélago'],
     ['Sobresdrújula', 'Antes de la antepenúltima', 'Siempre', 'cómpramelo, llévatelo']]},
   {'tipo': 'tarjetas', 'titulo': 'Tres pasos', 'intro': 'Toca cada tarjeta.',
    'cards': [
     {'n': 'Separa', 'ico': '✂️', 'html': '<p>Divide la palabra en sílabas: te-lé-fo-no.</p>'},
     {'n': 'Ubica', 'ico': '🔊', 'html': '<p>Di la palabra alargando y escucha dónde cae la fuerza.</p>'},
     {'n': 'Decide', 'ico': '✍️', 'html': '<p>Clasifícala y aplica la regla de la tilde.</p>'}]},
   {'tipo': 'lectura', 'titulo': 'Texto sin tildes para corregir',
    'html': '<p><i>%s</i></p><p>Tilda las palabras que lo necesitan. Versión posible: «El murciélago voló sobre el árbol cerca del lago. Mi papá compró un teléfono y un café en la estación».</p>' % SINTILDE},
   {'tipo': 'acordeon', 'titulo': 'Trucos', 'intro': 'Abre cada truco.',
    'items': [
     {'t': 'Alarga la palabra', 'html': '<p>Pronúnciala lentamente para sentir la sílaba más fuerte.</p>'},
     {'t': 'Cuenta desde atrás', 'html': '<p>Última, penúltima, antepenúltima: así sabes si es aguda, grave o esdrújula.</p>'},
     {'t': 'Mira la terminación', 'html': '<p>La regla depende de si termina en n, s o vocal.</p>'}]},
  ],
  'glosario': [
   ['Sílaba tónica', 'Sílaba que se pronuncia con más fuerza.'],
   ['Sílaba átona', 'Sílaba que se pronuncia con menos fuerza.'],
   ['Acento prosódico', 'Fuerza con que se pronuncia una sílaba.'],
   ['Tilde', 'Acento escrito (´).'],
   ['Aguda', 'Palabra con fuerza en la última sílaba.'],
   ['Grave', 'Palabra con fuerza en la penúltima sílaba.'],
   ['Esdrújula', 'Palabra con fuerza en la antepenúltima sílaba.']],
  'pausa': 'escoge tres palabras de tu casa. Sepáralas en sílabas y clasifícalas.',
  'practicaA': {'titulo': 'Actividad A · Reglas de acentuación', 'intro': 'Elige la respuesta correcta.', 'tipo': 'op',
   'items': [
    {'c': 'En «canción», la sílaba tónica es…', 'o': ['can', 'ción', 'No tiene', 'Las dos'], 'k': 1, 'e': 'Es una aguda: fuerza en «ción».'},
    {'c': '¿Cuál es una palabra aguda sin tilde?', 'o': ['reloj', 'árbol', 'mesa', 'teléfono'], 'k': 0, 'e': 'Reloj termina en j.'},
    {'c': '«Árbol» lleva tilde porque es…', 'o': ['aguda terminada en n', 'grave que no termina en n, s ni vocal', 'esdrújula', 'una sola sílaba'], 'k': 1, 'e': 'Grave terminada en l.'},
    {'c': '¿Cuál está bien escrita?', 'o': ['Camion', 'Camión', 'Cámion', 'Camíon'], 'k': 1, 'e': 'Aguda terminada en n.'},
    {'c': '¿Cuál es esdrújula?', 'o': ['mesa', 'pájaro', 'canción', 'reloj'], 'k': 1, 'e': 'Fuerza en la antepenúltima.'},
    {'c': '«Lápiz» lleva tilde porque…', 'o': ['es grave y termina en z', 'es aguda', 'es esdrújula', 'termina en vocal'], 'k': 0, 'e': 'Grave que no termina en n, s ni vocal.'}]},
  'practicaB': {'titulo': 'Actividad B · ¿Aguda, grave o esdrújula?', 'intro': 'Clasifica cada palabra según su sílaba tónica.', 'tipo': 'clasif',
   'categorias': ['Aguda', 'Grave', 'Esdrújula'],
   'items': [
    {'t': 'canción', 'k': 'Aguda', 'e': 'Fuerza en «ción».'},
    {'t': 'árbol', 'k': 'Grave', 'e': 'Fuerza en «ár».'},
    {'t': 'teléfono', 'k': 'Esdrújula', 'e': 'Fuerza en «lé».'},
    {'t': 'reloj', 'k': 'Aguda', 'e': 'Fuerza en «loj».'},
    {'t': 'lápiz', 'k': 'Grave', 'e': 'Fuerza en «lá».'},
    {'t': 'murciélago', 'k': 'Esdrújula', 'e': 'Fuerza en «cié».'},
    {'t': 'mesa', 'k': 'Grave', 'e': 'Fuerza en «me».'},
    {'t': 'café', 'k': 'Aguda', 'e': 'Fuerza en «fé».'}]},
  'produccion': [
   'Texto tildado: reescribe «El murcielago volo sobre el arbol cerca del lago. Mi papa compro un telefono y un cafe en la estacion» con las tildes correctas.',
   'Tabla propia: escribe tres palabras agudas, tres graves y tres esdrújulas, separadas en sílabas, y marca la tónica.',
   'Explicación: elige una palabra con tilde y otra sin ella y explica la regla en dos líneas.'],
  'foro': {'intro': 'En el foro <b>Mi palabra con tilde</b> compartirás una palabra y su regla. Prepara aquí tu borrador:', 'pasos': ['Escribe la palabra con sus sílabas.', 'Indica si es aguda, grave o esdrújula.', 'Explica por qué lleva o no tilde.', 'Escribe al menos tres líneas.']},
  'metas': ['Ubico la sílaba tónica.', 'Clasifico palabras por su acento.', 'Aplico las reglas de la tilde.', 'Tildo un texto completo.'],
 },

 'foro': {'titulo': 'Mi palabra con tilde',
  'pregunta': 'Elige una palabra con tilde de tu vida diaria. Sepárala en sílabas, clasifícala y explica por qué lleva tilde.',
  'pasos': ['Escribe la palabra separada en sílabas.', 'Indica si es aguda, grave o esdrújula.', 'Explica la regla que aplica.'],
  'extension': 'Tu aporte debe tener al menos 3 líneas.',
  'despues': 'comenta la palabra de un compañero y propón otra de la misma clase.'},

 'evidencia': {'titulo': 'Evidencia Semana 25', 'puntos': 10, 'tipo': 'Texto tildado correctamente',
  'producto': 'la guía en PDF con el texto tildado, tu tabla de nueve palabras y tu explicación de una regla (lista de cotejo).',
  'rubrica': [['Texto tildado correctamente', '4 pts', '2-3 pts', '0-1 pts'], ['Tabla de agudas, graves y esdrújulas con tónica marcada', '3 pts', '2 pts', '0-1 pts'], ['Explicación de la regla', '2 pts', '1 pt', '0 pts'], ['Prácticas resueltas', '1 pt', '0.5 pts', '0 pts']]},
}
