#!/usr/bin/env python3
"""Genera las semanas de Comunicación y Lenguaje L1 · Primer año · Básico por Madurez a partir de _motor/contenido/sNN.py.

Uso:  python3 _motor/build.py 02 03 ...   (sin argumentos: todas las semanas con contenido; --sin-pdf para no regenerar PDF)
Salida por semana:
  capsula-NN/index.html (+ video.mp4, que se renderiza aparte con _motor/render.html)
  caso-NN/index.html y caso-NN/lectura-guiada-NN.pdf (PDF con Chrome sin interfaz)
  guia-NN/index.html
  moodle/semana-NN/ (seccion.html, foro.html, evidencia.html)
  _motor/videos/sNN/ (guion.txt y escenas.js para narrar y renderizar el video)
  vista-previa/semana-NN.html
"""
import html, importlib.util, json, os, re, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOTOR = os.path.join(RAIZ, '_motor')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'


def leer(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def escribir(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(s)


ISO = leer(os.path.join(MOTOR, 'iso.svg'))
CSS_GUIA = leer(os.path.join(MOTOR, 'base-guia.css'))


def js(obj):
    return json.dumps(obj, ensure_ascii=False).replace('</', '<\\/')


E = html.escape

# ---------- Comprobaciones ----------
EMOTICON = re.compile(r'[8B]\)|\([A-Za-z]\)|(?<![\w/])[:;]-?[)(DPp](?!\w)')


def textos(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from textos(v)
    elif isinstance(o, (list, tuple)):
        for v in o:
            yield from textos(v)


def revisar(S):
    errores = []
    for t in textos([S.get(k) for k in ('seccion', 'foro', 'evidencia')]):  # lo que filtra Moodle
        visible = re.sub(r'<[^>]+>', ' ', t)
        for m in EMOTICON.finditer(visible):
            errores.append('emoticono «%s» en: %s' % (m.group(0), visible[max(0, m.start() - 40):m.end() + 10]))
    for t in textos(S):
        if 'http' in t and 'https://' not in t:
            errores.append('URL no segura: ' + t[:80])
    g = S['guia']
    for it in g['practicaA']['items']:
        if g['practicaA']['tipo'] == 'op' and not (0 <= it['k'] < len(it['o'])):
            errores.append('clave fuera de rango: ' + it['c'][:50])
    if g['practicaB']['tipo'] == 'clasif':
        for it in g['practicaB']['items']:
            if it['k'] not in g['practicaB']['categorias']:
                errores.append('categoría desconocida: ' + it['t'][:50])
    if errores:
        raise SystemExit('Semana %s:\n  ' % S['num'] + '\n  '.join(errores))


# ---------- Moodle ----------
def seccion_html(S):
    s = S['seccion']
    return ('<div style="background:linear-gradient(135deg,#1B2A4A 0%%,#24365e 100%%);border-radius:18px;padding:22px 34px 26px;border-bottom:10px solid #F57C00;color:#FFFFFF;margin-bottom:18px;">\n'
            '  <div style="font-size:15px;letter-spacing:.12em;text-transform:uppercase;opacity:.92;">Unidad %s · %s · %s</div>\n'
            '  <div style="font-size:30px;font-weight:800;line-height:1.2;margin:8px 0 10px;">Semana %s: %s</div>\n'
            '  <div style="font-size:17px;opacity:.95;">%s</div>\n</div>\n'
            '<p style="font-size:16px;"><strong>Contenidos CNB:</strong> %s</p>\n'
            '<p style="font-size:16px;"><strong>Ruta de la semana:</strong> 🎬 Cápsula → 📄 Lectura guiada → 💻 Guía interactiva → 💬 Foro → 📥 Evidencia</p>\n'
            '<p style="font-size:15px;color:#4B5563;"><strong>Sesión sincrónica:</strong> %s</p>\n'
            '<p style="font-size:14px;color:#4B5563;"><strong>Evaluación:</strong> %s</p>\n') % (
        S['unidad'], s['unidadCorta'], S['indicadorCorto'], S['num'], s['titulo'], s['sub'], s['contenidos'],
        s['sincronica'], s['evaluacion'])


def foro_html(S):
    f = S['foro']
    h = ('<div style="border-left:8px solid #2563EB;background:#E8EFFD;border-radius:12px;padding:16px 20px;margin-bottom:14px;">\n'
         '  <div style="font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:#1B2A4A;font-weight:700;">💬 Foro · Semana %s</div>\n'
         '  <div style="font-size:22px;font-weight:800;color:#1B2A4A;margin-top:4px;">%s</div>\n</div>\n') % (S['num'], f['titulo'])
    h += '<p style="font-size:17px;"><strong>%s</strong></p>\n<p><strong>Tu participación</strong></p>\n<ol>\n' % f['pregunta']
    h += ''.join('  <li>%s</li>\n' % p for p in f['pasos']) + '</ol>\n'
    h += '<p>%s Puedes usar el borrador que preparaste en el Momento 4 de la guía interactiva.</p>\n' % f['extension']
    h += '<p><strong>Después</strong>, %s</p>\n' % f['despues']
    h += '<p style="font-size:14px;color:#4B5563;"><strong>Netiqueta:</strong> escribe con respeto, no publiques nombres, fotografías ni datos personales de otras personas y redacta con tus propias palabras.</p>\n'
    return h


def evidencia_html(S):
    v = S['evidencia']
    pts = '%d puntos' % v['puntos'] if v['puntos'] else 'sin punteo (formativa)'
    h = ('<div style="border-left:8px solid #F57C00;background:#FFF1E0;border-radius:12px;padding:16px 20px;margin-bottom:14px;">\n'
         '  <div style="font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:#1B2A4A;font-weight:700;">📥 %s · Semana %s</div>\n'
         '  <div style="font-size:22px;font-weight:800;color:#1B2A4A;margin-top:4px;">%s</div>\n</div>\n') % (v.get('tipo', 'Evidencia'), S['num'], v.get('encabezado', 'Entrega el PDF de tu guía interactiva'))
    if v.get('html'):
        h += v['html']
    else:
        h += ('<ol>\n  <li>Completa los cuatro momentos de la <strong>Guía Interactiva Semana %d</strong>.</li>\n'
          '  <li>Presiona <strong>Validar y Descargar Evidencia PDF</strong>. Si falta algo, la guía te indicará qué completar.</li>\n'
          '  <li>En la ventana de impresión elige <strong>Guardar como PDF</strong>.</li>\n'
          '  <li>Sube aquí ese archivo PDF.</li>\n</ol>\n') % int(S['num'])
        if v.get('producto'):
            h += '<p><strong>Producto que se evalúa:</strong> %s</p>\n' % v['producto']
    if v.get('rubrica'):
        td = 'style="text-align:center;border-bottom:1px solid #D7DCE5;"'
        h += ('<table style="border-collapse:collapse;width:100%;font-size:14px;margin:8px 0;">\n  <thead><tr style="background:#1B2A4A;color:#FFFFFF;"><th style="padding:8px;text-align:left;">Criterio</th>'
              '<th style="padding:8px;">Logrado</th><th style="padding:8px;">En proceso</th><th style="padding:8px;">Inicial</th></tr></thead>\n  <tbody>\n')
        for c in v['rubrica']:
            h += '    <tr><td style="padding:8px;border-bottom:1px solid #D7DCE5;">%s</td><td %s>%s</td><td %s>%s</td><td %s>%s</td></tr>\n' % (c[0], td, c[1], td, c[2], td, c[3])
        h += '  </tbody>\n</table>\n'
    h += '<p><strong>Valor:</strong> %s.</p>\n' % pts
    if v.get('nota'):
        h += '<p style="font-size:14px;color:#4B5563;">%s</p>\n' % v['nota']
    h += '<p style="font-size:14px;color:#4B5563;"><strong>Integridad:</strong> la guía no permite copiar ni pegar; tus respuestas deben ser de tu autoría.</p>\n'
    return h


def gesc(t):
    return re.sub(r'([~=#{}:])', r'\\\1', t)


def gift(S):
    q = S['quiz']
    out = ['// %s · S%s · Comunicación y Lenguaje L1 · Primer año · Básico por Madurez' % (q['nombre'], S['num']),
           '// Formato GIFT para importar en el banco de preguntas de Moodle. %s' % q['nota'],
           '$CATEGORY: $course$/top/Comunicacion L1 1 Madurez/S%s %s' % (S['num'], q['nombre']), '']
    for i, p in enumerate(q['preguntas'], 1):
        tit = 'S%s-P%d' % (S['num'], i)
        if p['t'] == 'vf':
            ok, mal = p['fb']
            out.append('::%s::%s{%s#%s#%s}' % (tit, gesc(p['q']), 'TRUE' if p['v'] else 'FALSE', gesc(mal), gesc(ok)))  # 1.º retro si responde mal
        else:
            out.append('::%s::%s {' % (tit, gesc(p['q'])))
            for o in p['ops']:
                out.append('%s%s#%s' % ('=' if o[1] else '~', gesc(o[0]), gesc(o[2])))
            out.append('}')
        out.append('')
    return '\n'.join(out)


# ---------- Cápsula ----------
def video_src(S):
    v = S['video']
    d = os.path.join(MOTOR, 'videos', 's' + S['num'])
    escribir(os.path.join(d, 'guion.txt'), ''.join('%02d|%s\n' % (i, e['voz']) for i, e in enumerate(v['escenas'], 1)))
    D = {'semana': int(S['num']), 'esc': [{k: x for k, x in e.items() if k != 'voz'} for e in v['escenas']]}
    escribir(os.path.join(d, 'escenas.js'), '// Cápsula · Semana %s · Comunicación y Lenguaje L1 · Primer año · Básico por Madurez (generado por build.py)\npsiEscenas(%s);\n' % (S['num'], js(D)))


def duracion(num):
    p = os.path.join(RAIZ, 'capsula-%s' % num, 'video.mp4')
    if not os.path.exists(p):
        return 'unos 2 minutos'
    try:
        out = subprocess.run(['afinfo', p], capture_output=True, text=True).stdout
        s = round(float(re.search(r'estimated duration: ([\d.]+)', out).group(1)))
        return '%d:%02d min' % (s // 60, s % 60)
    except Exception:
        return 'unos 2 minutos'


def capsula(S, prev, nxt):
    v, num = S['video'], S['num']
    ruta = ''.join('<div>%s<span>%s</span></div>' % (E(a), E(b)) for a, b in [
        ('🎬 Cápsula', 'Estás aquí'), ('📄 Lectura guiada', S['caso']['titulo']), ('💻 Guía interactiva', 'Cuatro momentos'),
        ('💬 Foro', S['foro']['titulo']), ('📥 Evidencia', 'Sube el PDF de tu guía')])
    trans = ''.join('<li><b>%s.</b> %s</li>' % (E(e['titulo']), E(e['voz'])) for e in v['escenas'])
    t = leer(os.path.join(MOTOR, 'capsula.tpl.html'))
    rep = {'@@CSS_BASE@@': CSS_GUIA, '@@ISO@@': ISO, '@@TITLE@@': E('Cápsula %s · %s · Comunicación y Lenguaje L1 · Primer año · Básico por Madurez' % (num, v['titulo'])),
           '@@NUM@@': num, '@@SEM@@': str(int(num)), '@@H1@@': E(v['titulo']), '@@UNIDAD@@': S['unidad'], '@@DUR@@': duracion(num),
           '@@PREGUNTA@@': E(S['foro']['pregunta']), '@@RUTA@@': ruta, '@@TRANS@@': trans, '@@FUENTES@@': E(v['fuentes']),
           '@@PREVATTR@@': 'href="../capsula-%s/index.html"' % prev if prev else 'href="#" aria-disabled="true" tabindex="-1"',
           '@@NEXTATTR@@': 'href="../capsula-%s/index.html"' % nxt if nxt else 'href="#" aria-disabled="true" tabindex="-1"'}
    for a, b in rep.items():
        t = t.replace(a, b)
    escribir(os.path.join(RAIZ, 'capsula-%s/index.html' % num), t)


# ---------- Lectura guiada ----------
def caso(S, pdf=True):
    c, num = S['caso'], S['num']
    t = leer(os.path.join(MOTOR, 'caso.tpl.html'))
    rep = {'@@ISO@@': ISO, '@@TITLE@@': E('Lectura guiada %s · %s · Comunicación y Lenguaje L1' % (num, c['titulo'])), '@@NUM@@': num,
           '@@H1@@': E(c['titulo']), '@@SUB@@': E(c['sub']), '@@GANCHO@@': E(c['gancho']),
           '@@BLOQUES@@': ''.join('<div class="bl"><h2>%s</h2>%s</div>' % (E(a), b) for a, b in c['bloques']),
           '@@BLOQUES2@@': ''.join('<div class="bl"><h2>%s</h2>%s</div>' % (E(a), b) for a, b in c.get('bloques2', [])),
           '@@LINEA@@': ('<div class="linea"><h2>Ruta de la lectura</h2><div class="lt" style="--n:%d">%s</div></div>' % (len(c['linea']), ''.join('<div><b>%s</b>%s</div>' % (E(a), E(b)) for a, b in c['linea']))) if c.get('linea') else '',
           '@@PREGUNTAS@@': ''.join('<li>%s</li>' % E(q) for q in c['preguntas']), '@@FUENTES@@': E(c['fuentes'])}
    for a, b in rep.items():
        t = t.replace(a, b)
    d = os.path.join(RAIZ, 'caso-%s' % num)
    escribir(os.path.join(d, 'index.html'), t)
    if pdf:
        out = os.path.join(d, 'lectura-guiada-%s.pdf' % num)
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--print-to-pdf=' + out,
                        'file://' + os.path.join(d, 'index.html')], capture_output=True, timeout=120)
        paginas = len(re.findall(rb'/Type\s*/Page[^s]', open(out, 'rb').read()))
        if paginas != 2:
            print('  ⚠ la lectura guiada %s ocupa %d páginas (debe tener 2)' % (num, paginas))


# ---------- Vista previa ----------
def vista(S):
    num = S['num']
    items = [('🎬', 'Cápsula Audiovisual: ' + S['video']['titulo'], '../capsula-%s/index.html' % num, None),
             ('📄', 'Lectura guiada (PDF): ' + S['caso']['titulo'] + ' ' + S['caso']['sub'], '../caso-%s/lectura-guiada-%s.pdf' % (num, num), None),
             ('💻', 'Guía Interactiva Semana %d: %s' % (int(num), S['guia']['titulo']), '../guia-%s/index.html' % num, None),
             ('💬', 'Foro %s' % S['foro']['titulo'], None, foro_html(S)),
             ('📥', '%s (Tarea): %s' % (S['evidencia']['titulo'], S['evidencia'].get('vista', 'entrega del PDF generado en la guía interactiva')), None, evidencia_html(S))]
    if S.get('quiz'):
        q = S['quiz']
        items.append(('✅', '%s (%d preguntas, %d pts)' % (q['nombre'], len(q['preguntas']), q['puntos']), None,
                      '<p>%s</p><ol>%s</ol>' % (E(q['nota']), ''.join('<li>%s</li>' % E(p['q']) for p in q['preguntas']))))
    h = ''
    for i, (ico, tit, url, det) in enumerate(items):
        if url:
            h += '<div class="act"><span class="ico">%s</span><a href="%s" target="_blank">%s</a></div>\n' % (ico, url, E(tit))
        else:
            h += ('<div class="act"><span class="ico">%s</span><a href="#" onclick="document.getElementById(\'d%d\').classList.toggle(\'abierto\');return false">%s</a></div>\n'
                  '<div class="detalle" id="d%d">%s</div>\n') % (ico, i, E(tit), i, det)
    t = ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
         '<title>Vista previa Moodle · Semana %s · Comunicación y Lenguaje L1 · Primer año · Básico por Madurez</title><style>'
         'body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;background:#F3F4F6;color:#1B2A4A}'
         '.aviso{background:#1B2A4A;color:#fff;text-align:center;font-size:13px;padding:8px}.aviso b{color:#F57C00}'
         '.curso{max-width:1000px;margin:20px auto;background:#fff;border:1px solid #D7DCE5;border-radius:14px;padding:22px 28px}'
         '.act{display:flex;align-items:center;gap:16px;padding:18px 12px;border-bottom:1px solid #E5E7EB}.ico{font-size:30px}'
         '.act a{color:#1f6fb2;text-decoration:none;font-size:18px}.act a:hover{text-decoration:underline}'
         '.detalle{display:none;margin:0 12px 16px;border:2px dashed #D7DCE5;border-radius:12px;padding:16px}.detalle.abierto{display:block}'
         '</style></head><body><div class="aviso">Vista previa local de la <b>Semana %s</b> en Moodle. No es Moodle: las actividades 💬 y 📥 muestran aquí su texto.</div>'
         '<div class="curso">%s%s</div></body></html>') % (num, num, seccion_html(S), h)
    escribir(os.path.join(RAIZ, 'vista-previa', 'semana-%s.html' % num), t)


# ---------- Semana ----------
def cargar(num):
    ruta = os.path.join(MOTOR, 'contenido', 's%s.py' % num)
    spec = importlib.util.spec_from_file_location('s' + num, ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    S = mod.SEMANA
    assert S['num'] == num
    return S


def construir(num, pdf=True):
    S = cargar(num)
    revisar(S)
    n = int(num)
    prev = '%02d' % (n - 1) if n > 1 else None
    nxt = '%02d' % (n + 1) if n < 36 else None
    if nxt and not os.path.exists(os.path.join(MOTOR, 'contenido', 's%s.py' % nxt)):
        nxt = None

    g = dict(S['guia'])
    g.update(num=num, semana=n, unidad=S['unidad'], unidadNombre=S['unidadNombre'], competencia=S['competencia'], indicador=S['indicador'],
             prev='../guia-%s/index.html' % prev if prev else None, next='../guia-%s/index.html' % nxt if nxt else None)
    t = leer(os.path.join(MOTOR, 'guia.tpl.html'))
    t = t.replace('@@CSS_BASE@@', CSS_GUIA).replace('@@ISO@@', ISO).replace('@@DATA@@', js(g))
    t = t.replace('@@TITLE@@', E('Guía %s · %s · Comunicación y Lenguaje L1 · Primer año · Básico por Madurez' % (num, g['titulo'])))
    escribir(os.path.join(RAIZ, 'guia-%s/index.html' % num), t)

    video_src(S)
    capsula(S, prev, nxt)
    caso(S, pdf)

    base = os.path.join(RAIZ, 'moodle', 'semana-%s' % num)
    escribir(os.path.join(base, 'seccion.html'), seccion_html(S))
    escribir(os.path.join(base, 'foro.html'), foro_html(S))
    escribir(os.path.join(base, 'evidencia.html'), evidencia_html(S))
    if S.get('quiz'):
        escribir(os.path.join(base, 'evaluacion-gift.txt'), gift(S))
    vista(S)
    return S


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('-')]
    nums = args or sorted(f[1:3] for f in os.listdir(os.path.join(MOTOR, 'contenido')) if re.match(r's\d\d\.py$', f))
    for num in nums:
        S = construir(num, pdf='--sin-pdf' not in sys.argv)
        print('Semana %s · %s' % (num, S['seccion']['titulo']))
