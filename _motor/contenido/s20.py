UNIDAD3 = 'Normativa ortográfica y proceso de redacción'
COMP4 = 'Elabora diferentes tipos de textos, siguiendo la normativa del idioma, para los que selecciona la estructura adecuada a sus intenciones comunicativas.'
IND41 = 'Redacta diferentes tipos de textos en los que sigue las cuatro etapas para la correcta redacción.'

DEF1 = ('Los estudiantes de primero llegó temprano a la clase. La maestra les entregó las guías nuevo y explicó el tema. '
        'Después, pasaron al patio. Las mochilas azul quedaron en el salón.')
DEF2 = ('Me gusta el helado. Mañana tengo examen. Mi hermana vive en Quetzaltenango. El perro es negro. '
        'Por eso debo estudiar.')

SEMANA = {
 'num': '20', 'unidad': 'III',
 'unidadNombre': UNIDAD3,
 'indicadorCorto': 'Indicador 4.1',
 'competencia': {'n': 'Competencia 4 · CNB', 't': COMP4},
 'indicador': {'n': 'Indicador de logro 4.1', 't': IND41},
 'seccion': {
   'unidadCorta': 'Cohesión y coherencia',
   'titulo': 'Cohesión, coherencia y concordancia: edita y corrige tus textos',
   'sub': 'Un texto claro tiene ideas con sentido, enlaces entre oraciones y palabras que concuerdan. Aprende a detectar errores y a corregirlos con criterio.',
   'contenidos': 'Competencia 4 · Indicador 4.1. Coherencia, cohesión y conectores. Concordancia gramatical de género y número. Errores frecuentes de concordancia y sintaxis. Revisión estilística de textos.',
   'sincronica': 'Sesión en vivo: taller de edición de un texto defectuoso.',
   'evaluacion': 'Guía en PDF con textos corregidos y justificados (escala de rango). Valor en puntos por confirmar con la docente.',
 },

 'video': {
  'titulo': 'Textos que se entienden y suenan bien',
  'escenas': [
   {'tipo': 'portada', 'titulo': 'Semana 20 · Cápsula audiovisual', 'sub': 'Cohesión, coherencia y concordancia',
    'l1': 'Que tu texto', 'l2': 'se entienda', 'tag': 'Edita y corrige con criterio', 'emo': '🧩', 'bolas': 7,
    'voz': 'Un texto puede tener buenas ideas y aun así confundir al lector. Hoy aprenderás tres claves para que lo que escribes se entienda y suene bien: coherencia, cohesión y concordancia.'},
   {'tipo': 'tarjetas', 'titulo': 'Tres claves de un buen texto', 'sub': 'Para revisar.',
    'cards': [['🧠', 'Coherencia', 'Las ideas tienen', 'sentido y orden'], ['🔗', 'Cohesión', 'Las oraciones se', 'enlazan bien'], ['⚖️', 'Concordancia', 'Las palabras coinciden', 'en género y número']],
    'voz': 'La coherencia es que las ideas tengan sentido y orden. La cohesión es que las oraciones se enlacen con conectores y referencias. Y la concordancia es que las palabras coincidan en género y número.'},
   {'tipo': 'comparar', 'titulo': 'Concordancia: mal y bien', 'sub': 'Compara.',
    'izq': {'emo': '❌', 't': 'Sin concordar', 'items': ['Las niñas cansado', 'Los libro nuevos', 'La árbol alto']},
    'der': {'emo': '✅', 't': 'Concordando', 'items': ['Las niñas cansadas', 'Los libros nuevos', 'El árbol alto']}, 'vs': 'VS',
    'voz': 'Mira la diferencia. Sin concordar: las niñas cansado, los libro nuevos, la árbol alto. Concordando: las niñas cansadas, los libros nuevos, el árbol alto. El artículo, el sustantivo y el adjetivo deben coincidir.'},
   {'tipo': 'metodo', 'titulo': 'Cómo editar un texto', 'sub': 'Cuatro pasos.', 'nota': 'Lee en voz alta: el oído detecta errores.',
    'pasos': [['📖', 'Lee todo'], ['🔗', 'Une ideas'], ['⚖️', 'Concuerda'], ['✂️', 'Pule']],
    'voz': 'Para editar un texto, primero léelo completo, en voz alta. Segundo, une las ideas con conectores. Tercero, revisa la concordancia. Y cuarto, pule: quita repeticiones y elige mejores palabras.'},
   {'tipo': 'mito', 'n': 1, 'titulo': 'Mito · Si se entiende, no hace falta corregir', 'sub': 'Corregir es respetar al lector.', 'emo': '✂️',
    'mito': ['Si se entiende,', 'no hace falta corregir.'],
    'evid': [['🤝', 'Un texto cuidado', 'respeta al lector.'], ['💼', 'Y da mejor imagen', 'al trabajo o estudio.']],
    'voz': 'Un mito común es creer que si se entiende, no hace falta corregir. Falso. Un texto cuidado respeta al lector y da mejor imagen en el estudio y en el trabajo.'},
   {'tipo': 'cierre', 'titulo': 'Tu ruta de la semana', 'sub': 'Ahora, a editar.',
    'ruta': [['📄', 'Lectura: errores frecuentes'], ['💻', 'Guía: taller de edición'], ['📥', 'Evidencia: textos corregidos']],
    'frase': 'Lee, corrige y justifica', 'emo': '🧩',
    'voz': 'Esta semana leerás sobre los errores frecuentes, editarás textos defectuosos en la guía y entregarás tus correcciones justificadas. Lee, corrige y justifica.'},
  ],
  'fuentes': 'Real Academia Española y ASALE (2009). Nueva gramática de la lengua española; Cassany, D. (1995). La cocina de la escritura. Anagrama; Ministerio de Educación de Guatemala (2019). Currículo Nacional Base. Ciclo Básico, Comunicación y Lenguaje L1.',
 },

 'caso': {
  'titulo': 'Errores frecuentes de concordancia y sintaxis',
  'sub': 'Una lectura para reconocer y corregir los fallos más comunes al redactar',
  'gancho': 'Muchos textos tienen buenas ideas, pero pierden claridad por pequeños errores. Aprende a verlos y a corregirlos. (Ejemplos elaborados con fines didácticos.)',
  'bloques': [
   ['Coherencia: ideas con sentido', '<p>Un texto es <b>coherente</b> cuando sus ideas forman un todo con sentido: hay un tema claro, un orden lógico y no hay contradicciones. Ejemplo incoherente: «Me gusta el helado. Mañana tengo examen. El perro es negro». Son ideas sueltas sin relación.</p>'],
   ['Cohesión: oraciones bien enlazadas', '<p>La <b>cohesión</b> se logra con <b>conectores</b> (además, sin embargo, por eso, después), <b>pronombres</b> que evitan repeticiones y <b>signos de puntuación</b>. «Mañana tengo examen; por eso debo estudiar esta noche» está bien enlazado.</p>'],
   ['Concordancia de género y número', '<p>El artículo, el sustantivo y el adjetivo deben coincidir en <b>género</b> (masculino o femenino) y <b>número</b> (singular o plural): «las mochilas azules», no «las mochila azul». El verbo también concuerda con su sujeto en número: «los estudiantes llegaron», no «los estudiantes llegó».</p>'],
   ['Errores frecuentes', '<p>1) Sujeto plural con verbo singular. 2) Adjetivo que no concuerda («las guías nuevo»). 3) Oraciones demasiado largas sin puntuación. 4) Repetir la misma palabra muchas veces. 5) Cambiar de tema sin avisar. 6) Mezclar tiempos verbales sin razón.</p>'],
  ],
  'bloques2': [
   ['Un texto para editar', '<p>Observa este texto con errores: <i>«%s»</i> ¿Cuántos errores de concordancia encuentras? Reescríbelo correctamente: «Los estudiantes de primero llegaron temprano a la clase. La maestra les entregó las guías nuevas y explicó el tema. Después, pasaron al patio. Las mochilas azules quedaron en el salón».</p>' % DEF1],
   ['Revisión estilística', '<p>La revisión estilística mejora el texto más allá de la corrección: <b>elimina repeticiones</b>, <b>elige palabras precisas</b> en lugar de «cosa» o «algo», <b>acorta oraciones</b> demasiado largas y <b>cuida el tono</b>. Leer en voz alta ayuda a detectar frases torpes.</p>'],
   ['Cómo justificar una corrección', '<p>Al corregir, explica por qué: «Cambié “llegó” por “llegaron” porque el sujeto “los estudiantes” es plural». Una corrección justificada demuestra que comprendes la regla y no solo que tuviste suerte.</p>'],
   ['Por qué importa en tu vida', '<p>En una solicitud, un correo o un informe, los errores restan credibilidad. Editar con cuidado es una habilidad valiosa para estudiar y trabajar.</p>'],
  ],
  'linea': [['Leer', 'Todo el texto, en voz alta'], ['Enlazar', 'Conectores y pronombres'], ['Concordar', 'Género y número'], ['Pulir', 'Quitar repeticiones']],
  'preguntas': [
   'Explica con tus palabras la diferencia entre coherencia y cohesión.',
   'Corrige: «Los niños jugó con las pelotas nuevo» y justifica el cambio.',
   'Menciona tres errores frecuentes al redactar.',
   'Escribe un conector adecuado para unir: «Estudié mucho. Aprobé el examen».'],
  'fuentes': 'Ejemplos elaborados con fines didácticos. Marco teórico: RAE y ASALE (2009); Cassany (1995).',
 },

 'guia': {
  'titulo': 'Taller de edición',
  'minProduccion': 60,
  'activacion': {
   'titulo': 'un mensaje confuso',
   'etiqueta': 'Saberes previos · escritura',
   'html': '<p>¿Te ha pasado que lees un mensaje y no entiendes qué quiso decir? Muchas veces falta orden, enlaces o concordancia. La [[concordancia|Coincidencia de género y número entre las palabras de una oración.]] es una de las primeras cosas que se revisan.</p>'
           '<p>Hoy editarás textos defectuosos y justificarás cada corrección.</p>',
  },
  'diag': {
   'items': [
    {'t': '«Las niñas cansado» concuerda en género y número.', 'v': 'F', 'e': 'Debe ser «cansadas».'},
    {'t': 'Los conectores ayudan a enlazar ideas.', 'v': 'V', 'e': 'Dan cohesión.'},
    {'t': 'Un texto coherente puede tener ideas contradictorias.', 'v': 'F', 'e': 'La coherencia exige sentido.'},
    {'t': 'Leer en voz alta ayuda a detectar errores.', 'v': 'V', 'e': 'El oído nota lo torpe.'}],
   'pregunta': 'Antes de estudiar: ¿qué error de escritura notas más en mensajes que lees?'},
  'modulos': [
   {'tipo': 'tabla', 'titulo': 'Guía de errores y correcciones', 'intro': 'Filtra por tipo de error.',
    'cols': ['Tipo de error', 'Texto con error', 'Corrección', 'Por qué'], 'filtroCol': 0,
    'filas': [
     ['Concordancia nominal', 'las guías nuevo', 'las guías nuevas', 'El adjetivo concuerda con el sustantivo'],
     ['Concordancia nominal', 'la árbol alto', 'el árbol alto', 'Árbol es masculino'],
     ['Concordancia verbal', 'los estudiantes llegó', 'los estudiantes llegaron', 'Sujeto plural, verbo plural'],
     ['Cohesión', 'Tengo examen. Debo estudiar.', 'Tengo examen; por eso debo estudiar.', 'Falta conector'],
     ['Repetición', 'El niño dijo que el niño quería que el niño…', 'El niño dijo que quería…', 'Se omite o sustituye'],
     ['Coherencia', 'Me gusta el helado. Mañana tengo examen.', 'Mañana tengo examen, así que estudiaré.', 'Las ideas deben relacionarse']]},
   {'tipo': 'tarjetas', 'titulo': 'Tres claves', 'intro': 'Toca cada tarjeta.',
    'cards': [
     {'n': 'Coherencia', 'ico': '🧠', 'html': '<p>Las ideas tienen sentido, orden y un tema claro.</p>'},
     {'n': 'Cohesión', 'ico': '🔗', 'html': '<p>Las oraciones se enlazan con conectores, pronombres y puntuación.</p>'},
     {'n': 'Concordancia', 'ico': '⚖️', 'html': '<p>Artículo, sustantivo, adjetivo y verbo coinciden en género y número.</p>'}]},
   {'tipo': 'lectura', 'titulo': 'Textos defectuosos para editar',
    'html': '<p><b>Texto A:</b> <i>%s</i></p><p><b>Texto B:</b> <i>%s</i></p><p>Corrige el texto A y reescribe el B para que tenga coherencia y cohesión.</p>' % (DEF1, DEF2)},
   {'tipo': 'acordeon', 'titulo': 'Lista de revisión', 'intro': 'Abre cada punto.',
    'items': [
     {'t': 'Sentido y orden', 'html': '<p>¿Hay un tema claro y las ideas siguen un orden?</p>'},
     {'t': 'Enlaces', 'html': '<p>¿Usé conectores y evité repeticiones?</p>'},
     {'t': 'Concordancia', 'html': '<p>¿Coinciden género y número? ¿Cada verbo concuerda con su sujeto?</p>'}]},
  ],
  'glosario': [
   ['Coherencia', 'Unidad de sentido de un texto.'],
   ['Cohesión', 'Enlace gramatical entre las partes de un texto.'],
   ['Concordancia', 'Coincidencia de género y número entre palabras.'],
   ['Conector', 'Palabra que une ideas: además, pero, por eso.'],
   ['Sintaxis', 'Orden y relación de las palabras en la oración.'],
   ['Redundancia', 'Repetición innecesaria de ideas o palabras.'],
   ['Edición', 'Revisión que mejora claridad y estilo.']],
  'pausa': 'lee en voz alta un mensaje que hayas escrito hoy. ¿Qué cambiarías para que se entienda mejor?',
  'practicaA': {'titulo': 'Actividad A · Concordancia', 'intro': 'Elige la opción correcta.', 'tipo': 'op',
   'items': [
    {'c': 'Elige la frase correcta:', 'o': ['Las mochilas azul', 'Las mochilas azules', 'Los mochilas azules', 'La mochilas azules'], 'k': 1, 'e': 'Concuerdan en género y número.'},
    {'c': 'Elige la frase correcta:', 'o': ['Los estudiantes llegó', 'Los estudiante llegaron', 'Los estudiantes llegaron', 'Las estudiantes llegó'], 'k': 2, 'e': 'Sujeto y verbo plurales.'},
    {'c': 'Elige la frase correcta:', 'o': ['El agua está fría', 'El agua está frío', 'La agua está fría', 'El agua están fría'], 'k': 0, 'e': 'Agua es femenino, pero lleva «el» por eufonía; el adjetivo va en femenino.'},
    {'c': '¿Qué conector expresa consecuencia?', 'o': ['sin embargo', 'por eso', 'aunque', 'pero'], 'k': 1, 'e': '«Por eso» indica consecuencia.'},
    {'c': 'La cohesión se logra con…', 'o': ['conectores y pronombres', 'solo mayúsculas', 'dibujos', 'tipografía grande'], 'k': 0, 'e': 'Enlazan las oraciones.'},
    {'c': 'Un texto con ideas sin relación entre sí carece de…', 'o': ['coherencia', 'tinta', 'título', 'margen'], 'k': 0, 'e': 'Le falta sentido de conjunto.'}]},
  'practicaB': {'titulo': 'Actividad B · ¿Qué error es?', 'intro': 'Clasifica cada texto según su error principal.', 'tipo': 'clasif',
   'categorias': ['Concordancia', 'Cohesión', 'Coherencia'],
   'items': [
    {'t': 'Las guías nuevo', 'k': 'Concordancia', 'e': 'El adjetivo no concuerda.'},
    {'t': 'Tengo hambre. Cerré la puerta. Llovía ayer.', 'k': 'Coherencia', 'e': 'Ideas sin relación.'},
    {'t': 'Los niños jugó en el parque', 'k': 'Concordancia', 'e': 'El verbo no concuerda.'},
    {'t': 'Estudié mucho. Aprobé. (sin ningún enlace)', 'k': 'Cohesión', 'e': 'Falta conector.'},
    {'t': 'La casa es grande. La casa es blanca. La casa es vieja.', 'k': 'Cohesión', 'e': 'Repetición sin pronombres.'},
    {'t': 'Me gusta nadar. El semáforo está en rojo.', 'k': 'Coherencia', 'e': 'No hay relación.'},
    {'t': 'Un árbol alta', 'k': 'Concordancia', 'e': 'Género distinto.'},
    {'t': 'Quería salir pero llovía por eso llevé paraguas (sin comas)', 'k': 'Cohesión', 'e': 'Falta puntuación que enlace.'}]},
  'produccion': [
   'Texto A corregido: reescribe el texto A y justifica cada corrección en una línea.',
   'Texto B mejorado: reescribe el texto B con coherencia y conectores, y explica los cambios.',
   'Tu propio texto: toma un mensaje o párrafo que hayas escrito, edítalo con la lista de revisión y muestra el antes y el después.'],
  'foro': {'intro': 'En el foro <b>Antes y después</b> compartirás una corrección. Prepara aquí tu borrador:', 'pasos': ['Escribe la frase con error.', 'Escribe la frase corregida.', 'Explica por qué.', 'Escribe al menos tres líneas.']},
  'metas': ['Distingo coherencia, cohesión y concordancia.', 'Corrijo errores frecuentes.', 'Justifico mis correcciones.', 'Reviso mis textos antes de entregarlos.'],
 },

 'foro': {'titulo': 'Antes y después',
  'pregunta': 'Comparte una frase con error de concordancia o cohesión (puede ser inventada), su corrección y la razón del cambio.',
  'pasos': ['Escribe la frase con error.', 'Escribe la frase corregida.', 'Explica la regla que aplicaste.'],
  'extension': 'Tu aporte debe tener al menos 3 líneas.',
  'despues': 'corrige la frase de un compañero con otra versión y explica tu elección.'},

 'evidencia': {'titulo': 'Evidencia Semana 20', 'puntos': 10, 'tipo': 'Textos corregidos y justificados',
  'producto': 'la guía en PDF con los textos A y B y tu propio texto corregidos, cada cambio con su justificación (escala de rango).',
  'rubrica': [['Corrección de concordancia', '3 pts', '2 pts', '0-1 pts'], ['Cohesión y coherencia mejoradas', '3 pts', '2 pts', '0-1 pts'], ['Justificación de cada cambio', '3 pts', '2 pts', '0-1 pts'], ['Prácticas resueltas', '1 pt', '0.5 pts', '0 pts']]},
}
