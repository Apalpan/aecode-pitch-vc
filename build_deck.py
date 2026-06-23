# -*- coding: utf-8 -*-
"""
AECODE — Pitch Deck VC / Demo Day  ·  Premium · interactivo · data-driven
=========================================================================
Deck 16:9 (1280x720, escalado responsive) listo para jurado de aceleradora,
inversionista ángel o VC.  Single-file -> index.html  (sin build, sin deps).

Design system OFICIAL AECODE: Manrope · navy #0E1121 · violeta/azul · verde · rojo dolor.
Light+dark combinado por slide · logos reales · gráficas SVG/CSS interactivas.

Controles:  ← →  navegar · N guion (presenter notes) · O índice · T tema ·
            P auto-play · F pantalla completa · swipe/scroll en táctil.

Ejecutar:  python build_deck.py   ->   index.html
"""
import html, math, pathlib

QR_URL = "https://apalpan.github.io/aecode-pitch-vc/"   # destino del QR del cierre (editable)

def esc(s): return html.escape(str(s))
# _a(): para atributos (data-tip, alt, etc.). Convierte entidades a su carácter real
# y luego escapa solo &,<,>," -> así los tooltips muestran ·, →, − y no "&middot;".
def _a(s):  return html.escape(html.unescape(str(s)), quote=True)

# =========================================================================
#  HELPERS DE CONTENIDO
# =========================================================================
def title(t, cls=""): return f'<h2 class="s-title reveal {cls}">{t}</h2>'
def kicker(t):        return f'<div class="kicker reveal">{t}</div>'
def lead(t):          return f'<p class="lead reveal">{t}</p>'
def quote(t):         return f'<blockquote class="bigquote reveal">{t}</blockquote>'
def chip(t):          return f'<span class="chip reveal">{t}</span>'
def note(t):          return f'<div class="srcnote reveal">{t}</div>'
def chiprow(items):
    return '<div class="chiprow reveal">'+''.join(f'<span class="chip2">{esc(i)}</span>' for i in items)+'</div>'

def _isnum(v):
    s=str(v).replace(",","").replace(".","").replace("-","")
    return s.isdigit()
def stat(value, label, sub="", suffix="", prefix="", tone="violet"):
    cnt=f'data-count="{value}"' if _isnum(value) else ""
    sub_h=f'<div class="stat-sub">{esc(sub)}</div>' if sub else ""
    return (f'<div class="stat reveal stat-{tone}"><div class="stat-num">'
            f'<span class="stat-pre">{esc(prefix)}</span>'
            f'<span class="stat-val" {cnt}>{esc(value)}</span>'
            f'<span class="stat-suf">{esc(suffix)}</span></div>'
            f'<div class="stat-label">{esc(label)}</div>{sub_h}</div>')
def card(head, body, num="", tone="violet"):
    num_h=f'<div class="card-num">{esc(num)}</div>' if num else ""
    return (f'<div class="card reveal card-{tone}">{num_h}'
            f'<div class="card-head">{head}</div><div class="card-body">{body}</div></div>')
def bullets(items):
    return '<ul class="bullets reveal">'+"".join(f'<li>{b}</li>' for b in items)+'</ul>'
def grid(items, cols=3, extra=""):
    return f'<div class="grid grid-{cols} {extra}">{"".join(items)}</div>'
def eqs(rows):
    out='<div class="eqs reveal">'
    for l,op,r,tone in rows:
        out+=f'<div class="eq eq-{tone}"><span>{l}</span><i>{op}</i><span>{r}</span></div>'
    return out+'</div>'
def flow(steps):
    out='<div class="flow reveal">'
    for i,(t,k) in enumerate(steps):
        out+=f'<div class="flow-step {k}">{t}</div>'
        if i<len(steps)-1: out+='<i class="flow-arr">&rarr;</i>'
    return out+'</div>'
def member(name, role, tone="violet"):
    parts=name.split(); ini=(parts[0][0]+(parts[1][0] if len(parts)>1 else "")).upper()
    return (f'<div class="mem reveal mem-{tone}"><div class="mem-av">{ini}</div>'
            f'<div class="mem-n">{esc(name)}</div><div class="mem-r">{esc(role)}</div></div>')

# =========================================================================
#  GRÁFICAS
# =========================================================================
def revchart(cols, maxv):
    """Columnas de revenue por año con tramo 'con inversión' (target) y badge YoY."""
    out='<div class="revchart reveal">'
    for year,base,tgt,disp,yoy,tone in cols:
        tot=base+tgt
        outer=tot/maxv*100
        base_p=(base/tot*100) if tot else 100
        tgt_p =(tgt/tot*100)  if tot else 0
        tgt_html=(f'<span class="rc-tgt" style="height:{tgt_p:.1f}%" '
                  f'data-tip="{_a("Con inversion -> US$"+str(tot)+"K (+"+str(tgt)+"K)")}"></span>') if tgt else ''
        yoy_cls="rc-yoy-base" if yoy.lower().startswith("base") else ""
        out+=(f'<div class="rc-col">'
              f'<div class="rc-val">{disp}</div>'
              f'<div class="rc-track"><div class="rc-bar rc-{tone}" data-tip="{_a(year+" - "+disp)}" '
              f'style="height:{outer:.1f}%">'
              f'<span class="rc-base" style="height:{base_p:.1f}%"></span>{tgt_html}</div></div>'
              f'<div class="rc-yoy {yoy_cls}">{yoy}</div>'
              f'<div class="rc-year">{year}</div></div>')
    return out+'</div>'

def stackbar(years, segdefs, maxtotal):
    """Barras apiladas: evolución del mix por año."""
    cols=""
    for label,vals,tot in years:
        total=sum(vals); h=total/maxtotal*100
        segs=""
        for i,v in enumerate(vals):
            ph=(v/total*100) if total else 0
            tip=f"{segdefs[i][0]} - US${v}K - {ph:.0f}%"
            segs+=f'<span class="sb-seg" data-tip="{_a(tip)}" style="height:{ph:.2f}%;background:{segdefs[i][1]}"></span>'
        cols+=(f'<div class="sb-col"><div class="sb-bar" style="height:{h:.1f}%">{segs}</div>'
               f'<div class="sb-tot">{tot}</div><div class="sb-lab">{label}</div></div>')
    legend="".join(f'<span class="sb-leg"><i style="background:{c}"></i>{n}</span>' for n,c in segdefs)
    return f'<div class="stackbar reveal"><div class="sb-cols">{cols}</div><div class="sb-legend">{legend}</div></div>'

def mline(points):
    """Curva de margen (SVG area + line + dots)."""
    W,H=540,212; padL,padR,padT,padB=38,16,20,30
    ymin,ymax=30,50; n=len(points)
    X=lambda i:padL+(W-padL-padR)*(i/(n-1))
    Y=lambda v:padT+(H-padT-padB)*(1-(v-ymin)/(ymax-ymin))
    pts=[(X(i),Y(p[1])) for i,p in enumerate(points)]
    line=" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    area=f"{pts[0][0]:.1f},{H-padB:.1f} "+line+f" {pts[-1][0]:.1f},{H-padB:.1f}"
    grid=""
    for gv in (30,40,50):
        gy=Y(gv); grid+=(f'<line class="ml-grid" x1="{padL}" y1="{gy:.1f}" x2="{W-padR}" y2="{gy:.1f}"></line>'
                          f'<text class="ml-ytxt" x="{padL-6}" y="{gy+3.5:.1f}">{gv}%</text>')
    dots=xlab=""
    for i,(lab,val,tip) in enumerate(points):
        x,y=pts[i]
        dots+=(f'<text class="ml-val" x="{x:.1f}" y="{y-13:.1f}">{val:.1f}%</text>'
               f'<circle class="ml-dot" cx="{x:.1f}" cy="{y:.1f}" r="5.5" data-tip="{_a(tip)}"></circle>')
        xlab+=f'<text class="ml-xtxt" x="{x:.1f}" y="{H-9}">{lab}</text>'
    return (f'<div class="mline reveal"><svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet">'
            f'{grid}<polygon class="ml-area" points="{area}"></polygon>'
            f'<polyline class="ml-line" points="{line}" pathLength="1"></polyline>{dots}{xlab}</svg></div>')

def funnel(stages):
    """Embudo Go-To-Market: filas centradas decrecientes."""
    out='<div class="funnel reveal">'
    for lab,sub,w,tone in stages:
        out+=(f'<div class="fn-row"><div class="fn-bar fn-{tone}" style="--w:{w}%" '
              f'data-tip="{_a(lab+" - "+sub)}"><b>{lab}</b><small>{sub}</small></div></div>')
    return out+'</div>'

def barchart(rows):
    out='<div class="barchart reveal">'
    for r in rows:
        label,pct,disp=r[0],r[1],r[2]; tone=r[3] if len(r)>3 else "violet"
        out+=(f'<div class="bar bar-{tone}" data-tip="{_a(label+" - "+disp)}"><div class="bar-top"><span>{label}</span>'
              f'<b>{disp}</b></div><div class="bar-track"><i style="--w:{pct:.1f}%"></i></div></div>')
    return out+'</div>'

def ebitda_svg(points, ymin, ymax):
    """Columnas de EBITDA con baseline en cero (negativas en rojo, positivas en verde)."""
    W,H=540,224; padL,padR,padT,padB=42,14,16,40; n=len(points)
    X=lambda i:padL+(W-padL-padR)*((i+0.5)/n)
    Y=lambda v:padT+(H-padT-padB)*(1-(v-ymin)/(ymax-ymin))
    z=Y(0); bw=(W-padL-padR)/n*0.46; g=bars=""
    for gv in (ymin,0,ymax):
        gy=Y(gv); g+=(f'<line class="eb-grid {"eb-zero" if gv==0 else ""}" x1="{padL}" y1="{gy:.1f}" '
                      f'x2="{W-padR}" y2="{gy:.1f}"></line><text class="eb-ytxt" x="{padL-6}" y="{gy+3.5:.1f}">{gv}</text>')
    for i,(lab,v,disp) in enumerate(points):
        x=X(i); y=Y(v); top=min(y,z); h=abs(y-z); cls="eb-pos" if v>=0 else "eb-neg"
        vy=top-7 if v>=0 else top+h+16
        bars+=(f'<rect class="eb-bar {cls}" x="{x-bw/2:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="4" '
               f'data-tip="{_a(lab+" - EBITDA "+disp)}"></rect>'
               f'<text class="eb-val {cls}" x="{x:.1f}" y="{vy:.1f}">{disp}</text>'
               f'<text class="eb-x" x="{x:.1f}" y="{H-14}">{lab}</text>')
    return f'<div class="ebchart reveal"><svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet">{g}{bars}</svg></div>'

def tamsamsom(items):
    t=[f"{l} - {v}" for l,v,d in items]
    legend="".join(
        f'<div class="tss-leg reveal" data-tip="{_a(t[i])}"><span class="dot d{i}"></span><div><b>{l}</b> - {v}<small>{d}</small></div></div>'
        for i,(l,v,d) in enumerate(items))
    return f'''<div class="tss reveal"><div class="tss-rings">
        <div class="ring r0" data-tip="{_a(t[0])}"><span>TAM</span></div>
        <div class="ring r1" data-tip="{_a(t[1])}"><span>SAM</span></div>
        <div class="ring r2" data-tip="{_a(t[2])}"><span>SOM</span></div></div>
      <div class="tss-legend">{legend}</div></div>'''

def donut(segs):
    r=52; C=2*math.pi*r; off=0; arcs=""
    for l,p,col in segs:
        dash=C*p/100
        arcs+=(f'<circle class="dn-arc" r="{r}" cx="60" cy="60" fill="none" stroke="{col}" stroke-width="15" '
               f'stroke-dasharray="{dash:.2f} {C-dash:.2f}" stroke-dashoffset="{-off:.2f}" '
               f'data-tip="{_a(l+" - "+str(p)+"%")}" data-lab="{_a(l)}" data-pct="{p}"></circle>')
        off+=dash
    legend="".join(f'<div class="dn-leg reveal" data-tip="{_a(l+" - "+str(p)+"%")}"><span style="background:{c}"></span><b>{p}%</b> {l}</div>' for l,p,c in segs)
    return f'''<div class="donut-wrap reveal">
      <div class="donut-svg"><svg viewBox="0 0 120 120"><g transform="rotate(-90 60 60)">{arcs}</g></svg>
        <div class="dn-center"><b class="dn-c-pct">{segs[0][1]}%</b><span class="dn-c-lab">{esc(segs[0][0])}</span></div></div>
      <div class="donut-legend">{legend}</div></div>'''

def map2x2(points, xlab, ylab):
    dots=""
    for x,y,l,t,big in points:
        dots+=(f'<div class="mp-dot {"mp-big" if big else ""} mp-{t} reveal" data-tip="{_a(l)}" '
               f'style="left:{x}%;top:{y}%"><span>{l}</span></div>')
    return f'''<div class="map2x2 reveal">
      <div class="mp-axis-y">{ylab[0]}<i></i>{ylab[1]}</div>
      <div class="mp-plane">{dots}</div>
      <div class="mp-axis-x">{xlab[0]}<i></i>{xlab[1]}</div></div>'''

def pblock(tag, role, icon, price_html, tone):
    return (f'<div class="pblock reveal pblock-{tone}" data-tip="{_a(tag+" - "+role)}">'
            f'<div class="pb-head"><span class="pb-tag">{tag}</span><span class="pb-role">{role}</span></div>'
            f'<div class="pb-icon">{icon}</div><div class="pb-price">{price_html}</div></div>')

# ---- componentes de backup / Q&A ----
def kpis(rows, cols=3):
    items="".join(f'<div class="kpi reveal kpi-{t}"><div class="kpi-v">{v}</div>'
                  f'<div class="kpi-k">{k}</div><div class="kpi-n">{n}</div></div>' for k,v,n,t in rows)
    return f'<div class="kpigrid kpigrid-{cols}">{items}</div>'
def terms(rows):
    return '<div class="terms reveal">'+''.join(
        f'<div class="term"><span class="term-k">{k}</span><span class="term-v">{v}</span></div>' for k,v in rows)+'</div>'
def riskgrid(items):
    return '<div class="grid grid-2 reveal">'+''.join(
        f'<div class="card risk"><div class="risk-r">{r}</div>'
        f'<div class="risk-m"><b>Mitigaci&oacute;n</b> {m}</div></div>' for r,m in items)+'</div>'
def pipeline(rows):
    head='<div class="pl-row pl-head"><span>Cuenta</span><span>Sector</span><span>Etapa</span><span>Valor</span><span>Prob.</span></div>'
    body=''.join(f'<div class="pl-row reveal"><span class="pl-acc">{a}</span><span>{sec}</span>'
                 f'<span><i class="pl-stage pl-{stt}">{st}</i></span><span class="pl-val">{v}</span>'
                 f'<span class="pl-prob">{p}</span></div>' for a,sec,st,stt,v,p in rows)
    return f'<div class="pipeline reveal">{head}{body}</div>'
def droom(items):
    return '<div class="droom reveal">'+''.join(
        f'<div class="dr-item"><span class="dr-ico">{ic}</span><div><b>{t}</b><small>{d}</small></div></div>'
        for ic,t,d in items)+'</div>'

# =========================================================================
#  SLIDES
# =========================================================================
SLIDES=[]
def S(theme, chapter, layout, content, notes=""):
    SLIDES.append(dict(theme=theme, chapter=chapter, layout=layout, content=content, notes=notes))

LOGO_BIG='<div class="cover-logo reveal big"><img class="logo-dark" src="brand/assets/logos/aecode-logo-principal-fondo-oscuro.png" alt="AECODE"><img class="logo-light" src="brand/assets/logos/aecode-logo-principal-fondo-blanco.png" alt="AECODE"></div>'
LOGO='<div class="cover-logo reveal"><img class="logo-dark" src="brand/assets/logos/aecode-logo-principal-fondo-oscuro.png" alt="AECODE"><img class="logo-light" src="brand/assets/logos/aecode-logo-principal-fondo-blanco.png" alt="AECODE"></div>'

# 01 · HOOK / PORTADA -----------------------------------------------------
S("dark","Hook","cover",f"""
  {LOGO}
  {kicker('PITCH DECK · INVERSI&Oacute;N PRE-SEED 2026')}
  {title('La tecnolog&iacute;a avanza <span class="grad">m&aacute;s r&aacute;pido</span> que nuestra capacidad de adoptarla.')}
  {eqs([("Herramientas","&ne;","adopci&oacute;n","neq"),("Aprender","&ne;","aplicar","neq"),("Adopci&oacute;n","=","productividad","eq")])}
  <div class="cover-stats reveal">
    <span><b>US$120K</b> revenue 2025 &middot; <i>&times;4 YoY</i></span>
    <span><b>+95K</b> comunidad</span>
    <span><b>14</b> pa&iacute;ses</span>
    <span><b>+12</b> clientes B2B</span>
  </div>
""",
"La tecnología avanza más rápido que la capacidad de las personas para adoptarla. Una cosa es conocer una herramienta; otra es adoptarla en el trabajo real. En construcción, esa diferencia impacta directo en productividad. AECODE existe para cerrar esa brecha: aprende, aplica, construye mejor. Hoy ya facturamos, tenemos comunidad y clientes B2B; venimos a escalar lo validado.")

# 02 · OPORTUNIDAD --------------------------------------------------------
S("dark","Oportunidad","statement",f"""
  {title('El sector que <span class="grad">mueve el mundo</span> &mdash; y necesita reaprender')}
  <div class="statrow statrow-3 bare">
    {stat("280","Personas en construcci&oacute;n", suffix="M+")}
    {stat("92","Proyectos con sobrecostos o retrasos", suffix="%", tone="danger")}
    {stat("44","Habilidades cambian en 5 a&ntilde;os", suffix="%", tone="blue")}
  </div>
  {lead('La construcci&oacute;n no se detiene &mdash; y la <b>brecha de adopci&oacute;n tecnol&oacute;gica</b> es enorme. Ah&iacute; est&aacute; la oportunidad: formar talento que aprenda, aplique y se adapte a la velocidad del sector.')}
""",
"La construcción no se detiene: viviendas, hospitales, carreteras, infraestructura. Más de 280 millones de personas trabajan en el sector, que aún sufre retrasos, sobrecostos y baja productividad. Las habilidades cambian rápido. La oportunidad está en formar talento capaz de aprender, aplicar y adaptarse a la velocidad que el sector exige.")

# 03 · POR QUÉ AHORA ------------------------------------------------------
S("dark","Por qu&eacute; ahora","statement",f"""
  {title('Adoptar tecnolog&iacute;a <span class="grad">ya no es opcional</span>.')}
  {flow([("Digitalizaci&oacute;n BIM",""),("Automatizaci&oacute;n","hot"),("IA aplicada","hot"),("Productividad","win")])}
  <div class="std-banner reveal"><span class="std-k">BIM ya es est&aacute;ndar mundial</span> &mdash; exigido en obra p&uacute;blica en <b>+30 pa&iacute;ses</b> bajo la norma <b>ISO 19650</b>. Latinoam&eacute;rica ya se mueve.</div>
  {lead('Dej&oacute; de ser ventaja futura: es <b>condici&oacute;n para competir</b>. El reto es que las personas sepan aplicarla para coordinar mejor, ahorrar tiempo y reducir errores.')}
""",
"Adoptar tecnologia ya no es opcional. El mundo ya puso el estandar: mas de 30 paises exigen BIM en obra publica bajo la norma ISO 19650, y Latinoamerica ya se mueve. La digitalizacion BIM, la automatizacion y la IA dejaron de ser ventaja futura: son condicion para competir. El reto es que las personas sepan aplicarlas para coordinar mejor, ahorrar tiempo y reducir errores.")

# 04 · PROBLEMA -----------------------------------------------------------
S("light","Problema","statement",f"""
  {title('No falta contenido.<br>Falta una <span class="red">ruta clara</span> para aplicar.')}
  {chiprow(["Cursos infinitos","Poca claridad","Poca pr&aacute;ctica","Baja adopci&oacute;n tecnol&oacute;gica"])}
  {lead('El profesional no sabe qu&eacute; aprender primero ni c&oacute;mo aplicarlo. La empresa capacita, pero <b>no logra adoptar</b> lo necesario para mejorar productividad y rentabilidad.')}
""",
"Hoy no faltan cursos, tutoriales, webinars ni respuestas con IA. El problema es que el aprendizaje está fragmentado. El profesional no sabe qué aprender primero ni cómo aplicarlo. Y la empresa invierte y capacita, pero no logra adoptar lo necesario para mejorar productividad y rentabilidad.")

# 04 · DOLOR --------------------------------------------------------------
S("light","Dolor","cards",f"""
  {title('Cuando el aprendizaje no se aplica, <span class="red">todos pagan</span> el costo.')}
  {grid([
    card("Profesional","Aprende, pero no mejora ni demuestra su avance.", num="01", tone="danger"),
    card("Empresa","Capacita, pero no logra adopci&oacute;n real.", num="02", tone="danger"),
    card("Proyecto","Errores, retrabajo y baja productividad.", num="03", tone="danger"),
  ],3)}
  {chip("No es un problema educativo: es un problema de productividad")}
""",
"El dolor se ve en tres niveles. El profesional invierte tiempo y dinero pero no mejora su trabajo ni demuestra lo que sabe. La empresa capacita pero no logra adopción ni cambios concretos. Y en el proyecto, esa brecha se vuelve errores, retrabajo y pérdida de productividad. No es un problema educativo: es de productividad.")

# 05 · SOLUCIÓN -----------------------------------------------------------
S("dark","Soluci&oacute;n","brand",f"""
  {LOGO_BIG}
  {title('Acelera la <span class="grad">adopci&oacute;n tecnol&oacute;gica</span> en construcci&oacute;n.')}
  {flow([("Aprende tecnolog&iacute;a",""),("Apl&iacute;cala en proyectos reales","hot"),("Construye mejor","win")])}
  {lead('No vendemos solo cursos. Convertimos el aprendizaje en <b>adopci&oacute;n tecnol&oacute;gica y mejora de productividad</b>.')}
""",
"AECODE es una plataforma de aprendizaje para arquitectura, ingeniería y construcción. Ayudamos a profesionales y empresas a aprender y aplicar digitalización BIM, automatización, IA y herramientas digitales en el trabajo real. Convertimos el aprendizaje en adopción tecnológica y mejora de productividad.")

# 06 · PRODUCTO -----------------------------------------------------------
S("light","Producto","demo",f"""
  <div class="prod">
   <div class="prod-l">
     {title('De tu <span class="grad">nivel actual</span> al rol que buscas.')}
     <div class="prod-steps reveal">
       <div class="ps"><span>1</span> Aprende &mdash; c&aacute;psulas cortas por rol</div>
       <div class="ps"><span>2</span> Aplica &mdash; casos y proyectos reales</div>
       <div class="ps"><span>3</span> Demuestra &mdash; evidencia y skills verificadas</div>
     </div>
   </div>
   <div class="prod-r">
     <div class="demo-frame reveal"><div class="demo-bar"><span></span><span></span><span></span><span class="demo-url">app.aecode.io / mi-ruta</span></div>
       <div class="demo-body"><div class="mock"><div class="mock-orb"></div><div class="mock-play">&#9654;</div><div class="mock-h">Tu ruta est&aacute; lista</div><div class="mock-s">IA aplicada al sector AEC</div><div class="mock-meta">3 m&oacute;dulos &middot; 24 skills &middot; evidencia real</div></div></div></div>
   </div>
  </div>
""",
"El usuario identifica su nivel, elige un rol o especialidad y avanza por una ruta práctica: BIM, planificación, costos, coordinación, gestión de obra, automatización o IA aplicada. Aprende con microlearning, practica con casos reales y genera evidencia de avance. Pasamos de aprendizaje disperso a progreso guiado.")

# 07 · INNOVACIÓN IA ------------------------------------------------------
S("dark","Innovaci&oacute;n IA","engine",f"""
  {title('Motor de <span class="grad">IA adaptativa</span> para construcci&oacute;n', "eng-title")}
  {lead('Alimentado por contenido validado y el criterio de <b>+200 expertos AEC</b>.')}
  <div class="engine reveal">
    <div class="eng-col">
      <div class="eng-h">ENTRA</div>
      <div class="eng-item">+200 expertos AEC</div>
      <div class="eng-item">Contenido validado</div>
      <div class="eng-item">Comunidad &middot; datos</div>
    </div>
    <div class="eng-core">
      <div class="eng-ring"><div class="eng-core-in"><b>IA</b><span>adaptativa</span></div></div>
      <div class="eng-cap">Entiende tu contexto y decide qu&eacute; aprender ahora</div>
    </div>
    <div class="eng-col eng-out">
      <div class="eng-h">SALE</div>
      <div class="eng-item">Ruta personalizada por rol</div>
      <div class="eng-item">Skill verificada con evidencia</div>
      <div class="eng-item">Progreso demostrable</div>
    </div>
  </div>
  <div class="eng-methods reveal">
    <div class="em" data-tip="Ubica tu nivel real y tu objetivo"><b>Diagn&oacute;stico adaptativo</b><small>ubica tu nivel y tu meta</small></div>
    <div class="em" data-tip="Tu ruta se ajusta a tu rol y avance"><b>Rutas personalizadas</b><small>se ajustan a ti</small></div>
    <div class="em" data-tip="Agentes que estructuran el saber t&eacute;cnico AEC"><b>Sistema multiagente</b><small>estructura el saber AEC</small></div>
  </div>
""",
"Nuestra innovación es un motor de IA adaptativa alimentado por contenido validado y el criterio de más de 200 expertos. El sistema diagnostica, recomienda rutas, interpreta el contexto y guía hacia habilidades aplicables. Estamos desarrollando un sistema multiagente para estructurar el conocimiento técnico AEC. Entra: expertos, contenido y datos. Sale: ruta personalizada, skill verificada y progreso demostrable.")

# 08 · MERCADO ------------------------------------------------------------
S("light","Mercado","tss",f"""
  {title('Formaci&oacute;n digital para <span class="grad">construcci&oacute;n en LATAM</span>')}
  <div class="split">
   <div class="split-l">{tamsamsom([("TAM","US$360 M","Formaci&oacute;n digital AEC LATAM"),("SAM","US$87.5 M","Mercado servible"),("SOM 3 a&ntilde;os","US$2.5 M","Meta a capturar")])}</div>
   <div class="split-r">{lead('Apuntamos a <b>US$2.5M en 3 a&ntilde;os</b> &mdash; menos del <b>3%</b> del mercado servible. No necesitamos dominar el mercado: basta capturar una vertical con alto dolor.')}</div>
  </div>
""",
"Nuestro mercado inicial es la formación digital especializada para construcción en Latinoamérica. Estimamos un TAM de 360 millones de dólares, un SAM de 87.5 millones y una meta de capturar 2.5 millones en tres años: menos del 3% del mercado servible. No necesitamos dominar el mercado, basta una vertical con alto dolor.")

# 09 · MODELO B2B2C -------------------------------------------------------
S("dark","Modelo B2B2C","b2c2b",f"""
  {title('Profesional adopta. Empresa escala. <span class="grad">Proyecto mejora.</span>')}
  <div class="b2flow reveal">
    <div class="b2step"><span class="b2n">1</span><b>B2C</b><small>El profesional adopta</small></div>
    <i class="b2arr">&rarr;</i>
    <div class="b2step"><span class="b2n">2</span><b>Equipos</b><small>Aplican juntos</small></div>
    <i class="b2arr">&rarr;</i>
    <div class="b2step"><span class="b2n">3</span><b>B2B</b><small>La empresa escala</small></div>
    <i class="b2arr">&rarr;</i>
    <div class="b2step b2win"><b>B2B2C</b><small>Proyecto mejora &middot; todo el enfoque</small></div>
  </div>
  {lead('Empezamos con el profesional y construimos adopci&oacute;n. Cuando aplica lo aprendido, la empresa ve valor y lo escala a equipos. Pasamos de <b>adquisici&oacute;n individual a expansi&oacute;n empresarial</b>.')}
""",
"Nuestro modelo empieza con el profesional: comunidad, confianza y adopción con personas que ya quieren mejorar. Cuando aplican lo aprendido, la empresa ve valor y lo escala a equipos. Pasamos de adquisición individual a expansión empresarial y, finalmente, a mejores proyectos. El B2B2C es todo el enfoque.")

# 10 · MODELO DE NEGOCIO --------------------------------------------------
S("dark","Modelo de negocio","blocks",f"""
  {title('Tres l&iacute;neas clave', "blk-title")}
  {lead('<b>Live valida &middot; B2B ancla &middot; On-demand AI escala.</b>')}
  <div class="pblocks reveal">
    {pblock("1 · LIVE","valida","&#127891;",'<b>USD 200</b><small>ticket promedio</small><small class="pb-tag2">caja + comunidad + validaci&oacute;n &middot; margen 35%</small>',"violet")}
    {pblock("2 · B2B","ancla","&#127970;",'<b>USD 2,000</b><small>ticket promedio / empresa</small><small class="pb-tag2">expansi&oacute;n empresarial &middot; margen 50%</small>',"blue")}
    {pblock("3 · ON-DEMAND AI","escala","&#128218;",'<b>USD 40</b><small>microlearning / curso</small><b class="pb-2">USD 19<span style="font-size:.5em">/mes</span></b><small>suscripci&oacute;n &middot; margen 60%</small>',"green")}
  </div>
  {note('Tickets y m&aacute;rgenes del <b>modelo financiero AECODE</b>: Live 35% &middot; B2B 50% &middot; On-demand 60%.')}
""",
"Tenemos tres motores. Live Training genera caja, comunidad y validación, con ticket promedio de unos 200 dólares. B2B aporta contratos de mayor valor y conecta con las empresas, con planes corporativos a medida. On-demand AI convierte el conocimiento validado en rutas digitales escalables: microlearning desde 40 dólares y suscripción anual de 250, con mayor margen y menor costo marginal.")

# 11 · TRACCIÓN (REVENUE CHART) -------------------------------------------
S("light","Tracci&oacute;n","revenue",f"""
  {title('El mercado <span class="grad">ya paga</span> &mdash; y crecemos fuerte')}
  <div class="rev-wrap">
    <div class="rev-l">{revchart([
        ("2024",30,0,"US$30K","Base","ink"),
        ("2025",120,0,"US$120K","+300% &middot; &times;4","blue"),
        ("2026E",220,0,"US$220K","+83%","violet"),
        ("2027E",370,50,"US$370K&rarr;420K","+91% target","green"),
    ], 420)}</div>
    <div class="rev-r">
      <div class="statrow bare st-mini">
        {stat("10","Estudiantes a la fecha", suffix="K+", tone="green")}
        {stat("95","Comunidad", suffix="K+", tone="blue")}
      </div>
      {note('Barra clara 2027E = tramo <b>&ldquo;con inversi&oacute;n&rdquo;</b> (US$370K base &rarr; US$420K target).')}
      {note('<b>Reflexi&oacute;n:</b> &times;4 en 2025 con el CAC bajando de <b>US$38 a US$19</b> &mdash; el mercado paga y la adquisici&oacute;n es eficiente (comunidad-led).')}
    </div>
  </div>
""",
"En 2024 facturamos 30 mil dólares validando. En 2025 crecimos cuatro veces, a 120 mil. En 2026 proyectamos 220 mil. Y con inversión apuntamos a 420 mil en 2027: la barra clara es el tramo que habilita el capital, de 370 mil base a 420 mil. Detrás hay más de 10 mil estudiantes y una comunidad de más de 95 mil personas. El mercado ya paga por esta necesidad.")

# 13b · COMUNIDAD Y VALIDACIÓN --------------------------------------------
S("light","Comunidad y validaci&oacute;n","statement",f"""
  {title('No partimos <span class="grad">desde cero</span>')}
  <div class="statrow statrow-3 vstats reveal">
    {stat("95","Comunidad","presencia en RRSS", suffix="K+", tone="blue")}
    {stat("10","Estudiantes","a la fecha", suffix="K+", tone="green")}
    {stat("14","Pa&iacute;ses","usan la plataforma", tone="violet")}
    {stat("100","Alianzas","empresas e instituciones", suffix="+", tone="blue")}
    {stat("200","Expertos","del sector AEC", suffix="+", tone="green")}
    {stat("12","Clientes B2B","15% ventas internacionales", suffix="+", tone="violet")}
  </div>
""",
"No partimos desde cero. Tenemos una comunidad de mas de 95 mil personas, mas de 10 mil estudiantes, presencia en 14 paises y mas de 100 alianzas con empresas, instituciones educativas y organizaciones del sector. Mas de 200 expertos han formado parte de AECODE. Ya tenemos mas de 12 clientes B2B y el 15% de nuestras ventas son internacionales. Ya existe distribucion, confianza y validacion.")

# 12 · GO TO MARKET (FUNNEL) ----------------------------------------------
S("light","Go To Market","funnel",f"""
  {title('El B2C da entrada. El <span class="grad">B2B da expansi&oacute;n</span>.')}
  <div class="split gtm">
   <div class="split-l">{funnel([
       ("Comunidad","+95K &middot; audiencia AEC",100,"blue"),
       ("Estudiantes","+10K han aprendido",66,"violet"),
       ("Programas Live","validaci&oacute;n + caja",44,"violet"),
       ("On-demand AI","escala digital",30,"green"),
       ("Clientes B2B","+12 &middot; expansi&oacute;n",18,"win"),
   ])}</div>
   <div class="split-r">
     {lead('Atraemos con <b>comunidad y contenido especializado</b>, activamos con diagn&oacute;stico + Live, convertimos lo validado en On-demand y <b>escalamos hacia empresas</b>.')}
     {chiprow(["Contenido","Programas en vivo","Microlearning","Expansi&oacute;n B2B"])}
   </div>
  </div>
""",
"Nuestro go-to-market parte de comunidad y contenido especializado: más de 95 mil personas en la parte alta del embudo. Atraemos profesionales, los llevamos a diagnóstico, activamos con Live, convertimos lo validado en On-demand y escalamos hacia empresas, donde ya tenemos más de 12 clientes B2B. El B2C nos da entrada; el B2B, expansión.")

# 13 · NSM ----------------------------------------------------------------
S("light","NSM","nsm",f"""
  {title('M&eacute;trica norte: medimos <span class="grad">adopci&oacute;n real</span>')}
  <div class="nsm-grid reveal">
    <div class="nsm-card nsm-prod" data-tip="No medimos videos vistos; medimos qui&eacute;n aplica">
      <div class="nsm-icon">&#9678;</div><div class="nsm-tag">Producto</div>
      <div class="nsm-v">Pr&aacute;cticas aplicadas<br>completadas <span>/ mes</span></div>
      <div class="nsm-sub">Usuarios que completan entregables y evidencias.</div>
    </div>
    <div class="nsm-card nsm-neg" data-tip="Mientras m&aacute;s alto, m&aacute;s escalable y recurrente">
      <div class="nsm-icon">&#9719;</div><div class="nsm-tag">Negocio</div>
      <div class="nsm-v">% de revenue de<br>B2B + On-demand AI</div>
      <div class="nsm-sub">Ah&iacute; est&aacute;n la escalabilidad y la recurrencia.</div>
    </div>
  </div>
""",
"Medimos dos cosas. En producto: no queremos usuarios viendo videos, queremos prácticas aplicadas, entregables y evidencias por mes. En negocio: queremos que cada vez más revenue venga de B2B y On-demand AI, porque ahí están la escalabilidad y la recurrencia.")

# 14 · DIFERENCIACIÓN -----------------------------------------------------
S("dark","Diferenciaci&oacute;n","map",f"""
  {title('Profundidad <span class="grad">vertical AEC</span> + IA')}
  {map2x2([
    (74,16,"AECODE &middot; &times;3/a&ntilde;o","green",True),
    (40,22,"Udemy","ink",False),(16,64,"Platzi","ink",False),
    (34,60,"Udacity","ink",False),(20,78,"Crehana","ink",False),
    (15,90,"Coursera","ink",False),(62,66,"KonstruEdu","ink",False),
    (80,62,"ARCUX","ink",False),(70,82,"TEDI","ink",False),(88,82,"+academias","ink",False),
  ], ("Contenido gen&eacute;rico","AEC (Arq &middot; Ing &middot; Cons)"), ("e-Learning + IA","Cursos e-Learning"))}
""",
"Las plataformas horizontales venden contenido genérico. AECODE compite desde la profundidad vertical en construcción sumando IA. En el cuadrante superior derecho —AEC más e-Learning con IA— estamos solos, creciendo tres veces por año: comunidad AEC, expertos, rutas por rol, prácticas aplicadas e IA sectorial.")

# 15 · ROADMAP ------------------------------------------------------------
S("light","Roadmap","timeline",f"""
  {title('De operaci&oacute;n validada a <span class="grad">plataforma regional</span>')}
  <div class="tl reveal">
    <div class="tl-item"><div class="tl-dot"></div><div class="tl-when">2024</div><div class="tl-what">Comunidad + <b>programas en vivo</b>.</div></div>
    <div class="tl-item"><div class="tl-dot"></div><div class="tl-when">2025</div><div class="tl-what">Primer <b>B2B</b> + &times;4 crecimiento.</div></div>
    <div class="tl-item"><div class="tl-dot"></div><div class="tl-when">2026</div><div class="tl-what"><b>Microlearning + IA</b> aplicada.</div></div>
    <div class="tl-item win"><div class="tl-dot"></div><div class="tl-when">2027</div><div class="tl-what"><b>Expansi&oacute;n regional</b>.</div></div>
  </div>
""",
"En 2024 validamos comunidad y programas en vivo. En 2025, primer piloto B2B y crecimiento de cuatro veces. En 2026 lanzamos microlearning e IA aplicada. Y en 2027 buscamos expansión regional apoyados en eventos, alianzas y programas de internacionalización.")

# 16 · ESCALABILIDAD (MIX + MARGEN) ---------------------------------------
S("dark","Escalabilidad","scale",f"""
  {title('De vender programas en vivo a <span class="grad">escalar conocimiento validado</span>.')}
  <div class="scale-grid">
    <div class="scale-c">
      <div class="scale-h reveal">Mix por l&iacute;nea &middot; <b>% B2B + On-demand AI</b></div>
      {stackbar([("2024 &middot; 0%",[30,0,0],"30K"),("2025 &middot; 10.8%",[107,8,5],"120K"),
                 ("2026E &middot; 40%",[132,55,33],"220K"),("2027 Target &middot; 61.9%",[160,140,120],"420K")],
                [("B2C Live","#4465EE"),("B2B","#F2B33D"),("On-demand AI","#17B14E")], 420)}
    </div>
    <div class="scale-c">
      <div class="scale-h reveal">Margen ponderado de contribuci&oacute;n</div>
      {mline([("2024",35.0,"2024 &middot; 35.0% &middot; US$10.5K"),
              ("2025",37.0,"2025 &middot; 37.0% &middot; US$44.45K"),
              ("2026E",42.5,"2026E &middot; 42.5% &middot; US$93.5K"),
              ("2027E",47.1,"2027E &middot; Base 46.6% / Target 47.1% &middot; US$198K")])}
    </div>
  </div>
  <div class="scale-foot reveal">
    <div class="margin-pill"><span>Margen ponderado</span><b>35%<i>&rarr;</i>47.1%</b></div>
    <div class="scale-note">Menos B2C Live, m&aacute;s B2B + On-demand AI &rarr; mejor <b>margen, recurrencia y escalabilidad</b>.</div>
  </div>
""",
"Pasamos de 30 mil en 2024 a 120 mil en 2025, cuatro veces. Para 2026 proyectamos 220 mil, pero lo importante no es solo crecer: es el mix. En 2024 éramos 100% B2C Live; en 2026 B2B y On-demand AI ya son el 40% del revenue; con inversión apuntamos a casi 62% en 2027. Y el margen ponderado de contribución sube de 35% a 47.1% gracias al cambio de mix: menos dependencia de Live y más peso de B2B y On-demand AI.")

# 17 · EQUIPO -------------------------------------------------------------
S("dark","Equipo","team",f"""
  {title('Equipo t&eacute;cnico con <span class="grad">ejecuci&oacute;n validada</span> y visi&oacute;n sectorial')}
  <div class="team reveal">
    {member("Yudely Palpan","CTO & Founder","violet")}
    {member("Alejandro Palpan","CEO & Estrategia","blue")}
    {member("Julie Palero","Finanzas & Mercados Int.","green")}
    {member("Daniella Galvez","Head of Academic & Skills","violet")}
    {member("Anggie Palpan","Marketing & Growth","blue")}
    {member("Erika Delgado","Community & BizDev","green")}
    {member("Fabrizio Inga","Head of Data & AI","violet")}
    {member("Fernando Valdivia","Product Engineering","blue")}
    {member("Marlon Tafur","Automatizaci&oacute;n","green")}
    {member("Anderson","Full Stack","violet")}
    {member("Yary","UX / UI","blue")}
  </div>
""",
"Equipo multidisciplinario de más de doce personas con ejecución validada y visión sectorial: Yudely Palpan, CTO y founder; Alejandro Palpan, CEO y estrategia; Julie Palero en finanzas y mercados internacionales; Daniella Galvez en academia y skills; Anggie en marketing y growth; Erika en comunidad y desarrollo de negocio; Fabrizio como head of data e IA; más Fernando, Marlon, Anderson y Yary. No es un equipo que recién va a validar: es el que ya construyó comunidad, vendió y creció.")

# 18 · ASK ----------------------------------------------------------------
S("dark","Ask","ask",f"""
  {title('US$125K para <span class="grad">escalar lo validado</span>')}
  <div class="ask-grid reveal">
    <div class="ask-left">{donut([("IA + plataforma",60,"#6D70F9"),("Growth B2B2C / LATAM",30,"#17B14E"),("Microlearning on-demand",10,"#4465EE")])}</div>
    <div class="ask-right">
      {bullets(["<b>60%</b> &mdash; IA + plataforma","<b>30%</b> &mdash; growth B2B2C + expansi&oacute;n LATAM","<b>10%</b> &mdash; microlearning on-demand"])}
      <div class="ask-note reveal">El capital no financia una idea: financia convertir una <b>operaci&oacute;n validada</b> en una <b>plataforma escalable</b>.</div>
    </div>
  </div>
""",
"Buscamos 125 mil dólares. 60% a IA y plataforma, 30% a growth B2B2C y expansión LATAM, 10% a producción de contenido microlearning y on-demand. El capital no financia una idea: financia convertir una operación validada en una plataforma escalable.")

# 19 · CIERRE -------------------------------------------------------------
S("dark","Cierre","close",f"""
  {LOGO}
  <div class="close-cta reveal">Aprende &middot; Aplica &middot; <span class="grad">Construye mejor</span></div>
  <div class="close-row reveal">
    <div class="close-qr">
      <img src="https://api.qrserver.com/v1/create-qr-code/?size=300x300&margin=2&qzone=1&color=4A3AC1&data={_a(QR_URL)}" alt="QR AECODE" loading="lazy">
      <span>Esc&aacute;neame</span>
    </div>
    <div class="close-txt">
      <p>La construcci&oacute;n se transforma cuando su gente <b>aprende a aplicar tecnolog&iacute;a</b> en el trabajo real.</p>
      <p class="close-mail">apalpan@genplusdesign.com</p>
    </div>
  </div>
""",
"La construcción no se transforma con más herramientas ni más cursos: se transforma cuando su gente aprende a aplicar tecnología en el trabajo real. AECODE existe para acelerar esa adopción y mejorar la productividad. Aprende, aplica, construye mejor. Gracias.")

# =========================================================================
#  BACKUP / Q&A
# =========================================================================
N_MAIN=len(SLIDES)

# 20 · DIVIDER ------------------------------------------------------------
S("dark","Q&A / Backup","divider",f"""
  <div class="dv-mark reveal">ANEXOS</div>
  {title('Backup &amp; <span class="grad">Q&amp;A</span>')}
  {lead('Unit economics &middot; CAC/LTV &middot; camino a caja &middot; uso de fondos &middot; SAFE &middot; valuaci&oacute;n &middot; riesgos &middot; pipeline B2B &middot; margen por l&iacute;nea &middot; roadmap t&eacute;cnico &middot; data room.')}
""",
"Pasamos a la sección de respaldo para preguntas: unit economics, CAC y LTV, uso de fondos en detalle, estructura de la ronda SAFE, valuación, riesgos, pipeline B2B, margen por línea, roadmap técnico y data room.")

# 21 · UNIT ECONOMICS -----------------------------------------------------
S("light","Unit economics","kpi",f"""
  {title('Unit economics <span class="grad">por l&iacute;nea</span>')}
  {kpis([
    ("ARPU &middot; B2C Live","US$200","ticket por programa","violet"),
    ("Microlearning","US$40","curso &middot; US$19/mes susc.","green"),
    ("Ticket &middot; B2B","US$2,000","promedio / empresa (variable)","blue"),
    ("Margen por l&iacute;nea","35 / 50 / 60%","Live / B2B / On-demand","violet"),
    ("Compras por cliente","1.54&times;","recompra hist&oacute;rica 31.7%","green"),
    ("Margen ponderado","35% &rarr; 47%","mejora con el mix","blue"),
  ],3)}
  {note('<b>Fuente:</b> modelo financiero AECODE (Supuestos &middot; M&eacute;tricas anuales). On-demand: costo marginal &asymp; 0.')}
""",
"Unit economics por linea, con datos del modelo financiero. El ticket B2C Live es de 200 dolares; el microlearning, 40 dolares por curso, con suscripcion de 19 al mes. El ticket B2B promedio es de 2 mil dolares, variable por tamano de empresa. Los margenes de contribucion por linea son 35 por ciento en Live, 50 en B2B y 60 en On-demand; el ponderado sube de 35 a 47 por ciento con el mix. Cada cliente compra 1.5 veces y la recompra historica es del 32 por ciento. El On-demand tiene costo marginal cercano a cero.")

# 22 · CAC / LTV / MRR ----------------------------------------------------
S("light","CAC &middot; LTV &middot; MRR","kpi",f"""
  {title('CAC, LTV y <span class="grad">recurrencia</span>')}
  {kpis([
    ("CAC blended","US$38 &rarr; US$11","baja 2024&rarr;2027 (comunidad-led)","violet"),
    ("LTV blended","US$108 &rarr; US$1,150","sube con el mix","green"),
    ("LTV : CAC","2.8&times; &rarr; 102&times;","objetivo sano &gt;3&times;","green"),
    ("MRR On-demand (dic)","US$1.5K &rarr; US$12K","ARR proxy US$144K","blue"),
    ("Churn / Renovaci&oacute;n","12% mes / 70% a&ntilde;o","Micro / B2B","violet"),
    ("Camino a caja","EBITDA+ 2027","burn US$175/mes &middot; runway 63m","green"),
  ],3)}
  {note('<b>Fuente:</b> modelo financiero AECODE. CAC = ads / nuevos clientes (blended); el LTV:CAC alto refleja CAC comunidad-led + valor de contratos B2B.')}
""",
"Datos del modelo financiero. El CAC blended baja de 38 dolares en 2024 a 11 en 2027, porque crecemos por comunidad y organico. El LTV blended sube de 108 a 1.150 a medida que entran B2B y On-demand. La relacion LTV sobre CAC pasa de 2.8 a mas de 100 veces; el objetivo sano es mayor a 3, y el numero alto refleja el CAC bajo y el valor de los contratos B2B. El MRR de On-demand en diciembre crece de 1.500 a 12 mil dolares, un ARR proxy de 144 mil. El churn mensual de microlearning es 12 por ciento y la renovacion B2B anual, 70. El negocio cruza a EBITDA positivo en 2027.")

# 22b · CAMINO A RENTABILIDAD ---------------------------------------------
S("dark","Camino a caja","ebitda",f"""
  {title('Camino a la <span class="grad">rentabilidad</span>')}
  <div class="split">
    <div class="split-l">{ebitda_svg([("2024",-13.8,"&minus;US$13.8K"),("2025",-22.0,"&minus;US$22.0K"),("2026",-7.3,"&minus;US$7.3K"),("2027",24.1,"+US$24.1K")], -25, 28)}</div>
    <div class="split-r">
      {kpis([
        ("EBITDA 2027","+US$24.1K","cruza a positivo","green"),
        ("Burn mensual","US$1.8K &rarr; US$175","baja fuerte hacia 2027","blue"),
        ("Runway (dic 2027)","63 meses","tras cruzar a caja+","violet"),
      ],1)}
    </div>
  </div>
  {note('<b>Reflexi&oacute;n:</b> el ask de <b>US$125K</b> cubre el valle de caja 2025&ndash;2026 y acelera el cruce a <b>EBITDA+ en 2027</b>. Fuente: modelo mensual AECODE.')}
""",
"El camino a la rentabilidad, directo del modelo mensual. El EBITDA anual va de menos 14 mil en 2024 y menos 22 mil en 2025, mejora a menos 7 mil en 2026 y cruza a positivo en 2027 con mas 24 mil. El burn mensual promedio baja de 1.800 dolares a solo 175. Por eso pedimos 125 mil: cubren el valle de caja de 2025 y 2026 y aceleran el cruce a EBITDA positivo en 2027, con runway holgado.")

# 23 · USO DE FONDOS (DETALLE) --------------------------------------------
S("dark","Uso de fondos","funds",f"""
  {title('US$125K &mdash; <span class="grad">d&oacute;nde va</span> y qu&eacute; desbloquea')}
  <div class="funds-grid reveal">
    <div class="fund fund-violet"><div class="fund-pct">60%</div><div class="fund-amt">US$75K</div>
      <div class="fund-k">IA + plataforma</div><div class="fund-d">Motor adaptativo, multiagente, app y datos.</div></div>
    <div class="fund fund-green"><div class="fund-pct">30%</div><div class="fund-amt">US$37.5K</div>
      <div class="fund-k">Growth B2B2C + LATAM</div><div class="fund-d">Adquisici&oacute;n, alianzas y expansi&oacute;n regional.</div></div>
    <div class="fund fund-blue"><div class="fund-pct">10%</div><div class="fund-amt">US$12.5K</div>
      <div class="fund-k">Microlearning on-demand</div><div class="fund-d">Producci&oacute;n de contenido escalable.</div></div>
  </div>
  {lead('Objetivo del capital: pasar de <b>40% a ~62%</b> de revenue en B2B + On-demand y sostener el camino a <b>US$420K en 2027</b>.')}
""",
"El uso de fondos: del total de 125 mil, el 60 por ciento —75 mil— va a IA y plataforma: motor adaptativo, sistema multiagente, app y datos. El 30 por ciento —37.500— a growth B2B2C y expansión LATAM: adquisición, alianzas y región. Y el 10 por ciento —12.500— a producción de contenido on-demand. El objetivo es subir el revenue escalable de 40 a casi 62 por ciento y sostener el camino a 420 mil en 2027.")

# 24 · SAFE ---------------------------------------------------------------
S("light","SAFE / Ronda","terms",f"""
  {title('Estructura de la ronda &mdash; <span class="grad">SAFE</span>')}
  <div class="split">
    <div class="split-l">{terms([
      ("Instrumento","SAFE post-money (est&aacute;ndar YC)"),
      ("Monto de ronda","US$125K"),
      ("Valuation cap","US$1.5M <i>(propuesta &middot; a negociar)</i>"),
      ("Descuento","20%"),
      ("MFN","S&iacute;"),
      ("Pro-rata","A discreci&oacute;n del inversionista"),
      ("Uso de fondos","60% IA &middot; 30% growth &middot; 10% contenido"),
    ])}</div>
    <div class="split-r">
      {lead('SAFE simple y r&aacute;pido de cerrar. Con cap de <b>US$1.5M</b>, US$125K &asymp; <b>~8.3%</b> de dilución de referencia.')}
      {note('T&eacute;rminos <b>propuestos</b>, sujetos a negociaci&oacute;n y due diligence.')}
    </div>
  </div>
""",
"Proponemos un SAFE post-money, estándar y rápido de cerrar. El monto de la ronda es 125 mil dólares, con un valuation cap propuesto de 1.5 millones —a negociar—, descuento del 20% y cláusula MFN. Con ese cap, los 125 mil representan alrededor del 8.3% de dilución de referencia. El uso de fondos es 60/30/10. Todos los términos están sujetos a negociación y due diligence.")

# 25 · VALUACIÓN ----------------------------------------------------------
S("light","Valuaci&oacute;n","val",f"""
  {title('Valuaci&oacute;n &mdash; <span class="grad">sustentada en tracci&oacute;n</span>')}
  <div class="valbox reveal">
    <div class="vb-main"><span>Cap propuesto (post-money)</span><b>US$1.5M</b><small>referencial &middot; a validar</small></div>
    <div class="vb-list">
      {bullets([
        "<b>Tracci&oacute;n real:</b> US$120K en 2025, &times;4 YoY, US$220K 2026E.",
        "<b>Activo de comunidad:</b> +95K audiencia AEC y +10K estudiantes.",
        "<b>Validaci&oacute;n B2B:</b> +12 clientes y 15% ventas internacionales.",
        "<b>M&uacute;ltiplo:</b> ~6&ndash;7&times; revenue forward, en rango edtech / vertical SaaS temprano.",
      ])}
    </div>
  </div>
  {note('Rango <b>referencial</b> para discusi&oacute;n; la cifra final se fija en la negociaci&oacute;n del SAFE.')}
""",
"La valuación se sustenta en tracción, no en promesas. Proponemos un cap post-money referencial de 1.5 millones, basado en: ingresos reales de 120 mil en 2025 creciendo cuatro veces y 220 mil proyectados para 2026; un activo de comunidad de más de 95 mil personas y 10 mil estudiantes; validación B2B con más de 12 clientes y 15% de ventas internacionales. Eso implica un múltiplo de seis a siete veces revenue forward, dentro del rango de edtech y vertical SaaS temprano. Es un rango referencial; el número final se fija en la negociación.")

# 26 · RIESGOS ------------------------------------------------------------
S("light","Riesgos","risk",f"""
  {title('Riesgos &amp; <span class="grad">mitigaciones</span>')}
  {riskgrid([
    ("Dependencia de B2C Live (caja transaccional).","Mix hacia B2B + On-demand; el plan ya mueve de 40% a 62%."),
    ("Ciclo de venta B2B m&aacute;s largo.","Entrada v&iacute;a B2B2C: el profesional abre la puerta a la empresa."),
    ("Ejecuci&oacute;n del motor de IA.","Contenido ya validado + 200 expertos; IA sobre base existente."),
    ("Competencia de plataformas horizontales.","Profundidad vertical AEC + comunidad: foso dif&iacute;cil de copiar."),
  ])}
""",
"Los principales riesgos y cómo los abordamos. Primero, dependencia del B2C Live: lo mitigamos moviendo el mix hacia B2B y On-demand, ya pasamos de 40 a 62 por ciento en el plan. Segundo, el ciclo de venta B2B más largo: lo acortamos con el modelo B2B2C, donde el profesional abre la puerta de la empresa. Tercero, la ejecución del motor de IA: partimos de contenido ya validado y 200 expertos. Cuarto, la competencia horizontal: nuestro foso es la profundidad vertical AEC más la comunidad.")

# 27 · PIPELINE B2B -------------------------------------------------------
S("light","Pipeline B2B","pipe",f"""
  {title('Pipeline <span class="grad">B2B 2026</span> &middot; embudo de expansi&oacute;n')}
  {kpis([
    ("Pipeline 2026","US$55K","target cumplido (diff US$0)","green"),
    ("Empresas","28","6 cerradas &middot; 22 en proceso","blue"),
    ("Ticket promedio real","US$1,964","variable US$1K&ndash;3K por tama&ntilde;o","violet"),
  ],3)}
  {barchart([
    ("Realizadas &middot; 6 empresas",24,"US$13.0K","green"),
    ("En espera &middot; 12 empresas",42,"US$23.0K","blue"),
    ("Proyectadas &middot; 10 empresas",35,"US$19.0K","violet"),
  ])}
  {note('<b>Fuente:</b> pipeline comercial AECODE 2026 (28 empresas). Ticket variable por tama&ntilde;o de organizaci&oacute;n; promedio US$2,000.')}
""",
"El pipeline B2B 2026, del plan comercial. Son 28 empresas por 55 mil dolares, que cumple exactamente el target del ano. El ticket promedio real es de 1.964 dolares, variable entre mil y 3 mil segun el tamano de la organizacion. De esas 28, seis ya estan cerradas por 13 mil dolares, doce en espera por 23 mil y diez proyectadas por 19 mil. El detalle nominal esta en el data room.")

# 28 · MARGEN POR LÍNEA ---------------------------------------------------
S("dark","Margen por l&iacute;nea","marginbars",f"""
  {title('Margen de contribuci&oacute;n <span class="grad">por l&iacute;nea</span>')}
  {barchart([
    ("On-demand AI &middot; digital, escala",60,"60%","green"),
    ("B2B &middot; ticket US$2,000",50,"50%","blue"),
    ("B2C Live &middot; caja + validaci&oacute;n",35,"35%","violet"),
  ])}
  {lead('Por eso el cambio de mix sube el <b>margen ponderado de 35% a 47.1%</b>: m&aacute;s peso de las l&iacute;neas de mayor margen.')}
  {note('<b>Fuente:</b> modelo financiero AECODE &mdash; m&aacute;rgenes de contribuci&oacute;n por l&iacute;nea (Supuestos).')}
""",
"El margen de contribucion por linea, del modelo. On-demand tiene el margen mas alto, 60 por ciento, porque es digital y escala con costo marginal casi nulo. B2B esta en 50 por ciento por su ticket de 2 mil dolares. Y B2C Live, en 35 por ciento, genera caja y validacion. Por eso mover el mix hacia B2B y On-demand sube el margen ponderado de 35 a 47.1 por ciento.")

# 29 · ROADMAP TÉCNICO ----------------------------------------------------
S("dark","Roadmap t&eacute;cnico","techroad",f"""
  {title('Roadmap <span class="grad">t&eacute;cnico</span>')}
  {grid([
    card("Fase 1 &middot; Base","Plataforma de rutas + microlearning + evidencia de avance.", num="&#9632;", tone="blue"),
    card("Fase 2 &middot; IA adaptativa","Diagn&oacute;stico, recomendaci&oacute;n y rutas personalizadas por rol.", num="&#9650;", tone="violet"),
    card("Fase 3 &middot; Multiagente","Agentes que estructuran el saber t&eacute;cnico AEC y asisten la pr&aacute;ctica.", num="&#9670;", tone="green"),
    card("Fase 4 &middot; Datos","Telemetr&iacute;a de adopci&oacute;n &rarr; mejora del motor y se&ntilde;al para B2B.", num="&#9679;", tone="blue"),
  ],2)}
""",
"El roadmap técnico tiene cuatro fases. La base es la plataforma de rutas con microlearning y evidencia de avance, que ya opera. La segunda fase es la IA adaptativa: diagnóstico, recomendación y rutas personalizadas por rol. La tercera, el sistema multiagente que estructura el conocimiento técnico AEC y asiste la práctica. Y la cuarta, la capa de datos: telemetría de adopción que retroalimenta el motor y genera señal de valor para los clientes B2B.")

# 30 · DATA ROOM ----------------------------------------------------------
S("light","Data room","dataroom",f"""
  {title('Data room &mdash; <span class="grad">disponible bajo NDA</span>')}
  {droom([
    ("&#128202;","Modelo financiero","Revenue, mix y m&aacute;rgenes 2024&ndash;2027E."),
    ("&#129534;","M&eacute;tricas de producto","Adopci&oacute;n, cohortes y retenci&oacute;n."),
    ("&#128188;","Pipeline B2B","Detalle nominal de cuentas y contratos."),
    ("&#128101;","Comunidad","+95K, alcance por pa&iacute;s y canales."),
    ("&#128196;","Legal &amp; cap table","Sociedad, IP y estructura actual."),
    ("&#129302;","Demo de plataforma","Acceso guiado al producto."),
  ])}
  <div class="dr-cta reveal">&Eacute;scr&iacute;benos: <b>apalpan@genplusdesign.com</b></div>
""",
"Tenemos un data room disponible bajo NDA con el modelo financiero completo de 2024 a 2027, métricas de producto con cohortes y retención, el pipeline B2B nominal, datos de comunidad por país y canal, la parte legal y el cap table, y una demo guiada de la plataforma. Pueden escribirnos para coordinar el acceso.")

# =========================================================================
#  RENDER
# =========================================================================
def render_slide(i,s):
    return (f'<section class="slide" data-base="{s["theme"]}" data-ch="{esc(s["chapter"])}" '
            f'data-notes="{_a(s["notes"])}" data-idx="{i}">'
            f'<div class="slide-inner layout-{s["layout"]}">{s["content"]}</div>'
            f'<img class="slide-mark" src="brand/assets/logos/aecode_isotipo_principal.png" alt="">'
            f'<div class="slide-foot"><span class="foot-n">{i+1:02d}<i>/</i>{len(SLIDES):02d}</span></div></section>')

slides_html="\n".join(render_slide(i,s) for i,s in enumerate(SLIDES))
total=len(SLIDES)
toc_items="".join(
   f'<button class="toc-item{" toc-bk" if i>=N_MAIN else ""}" data-go="{i}"><span class="toc-n">{i+1:02d}</span>'
   f'<span class="toc-t">{esc(s["chapter"])}</span></button>' for i,s in enumerate(SLIDES))

CSS = r"""
:root{
  --violet:#4A3AC1; --blue:#4465EE; --violet2:#6D70F9; --green:#17B14E; --amber:#F2B33D; --lavender:#A6A7FF;
  --ease:cubic-bezier(.22,.61,.36,1); --ease-out:cubic-bezier(.16,1,.3,1);
}
.is-light{
  --bg:#F5F5F6; --bg2:#EDEBF9; --surface:#FFFFFF; --fg:#202231; --muted:#3A4065;
  --line:#C7C2EC; --card:#FFFFFF; --card-line:#E6E3F4; --danger:#E5484D;
  --accent:#4A3AC1; --accent2:#4465EE; --accent3:#17B14E;
  --grad:linear-gradient(100deg,#4465EE,#6D12E3);
  --grad3:linear-gradient(100deg,#17B14E,#4A3AC1);
  --mesh-a:rgba(74,58,193,.08); --mesh-b:rgba(23,177,78,.08); --chip-bg:#EDEBF9;
}
.is-dark{
  --bg:#0E1121; --bg2:#1B1E3C; --surface:#13172F; --fg:#EEF3F8; --muted:#A2B4CB;
  --line:rgba(124,126,223,.20); --card:rgba(27,30,60,.55); --card-line:rgba(124,126,223,.26); --danger:#FF6B6B;
  --accent:#A6A7FF; --accent2:#7E97FF; --accent3:#2FD06E;
  --grad:linear-gradient(100deg,#7E97FF,#9A5CFF);
  --grad3:linear-gradient(100deg,#2FD06E,#8C97DC);
  --mesh-a:rgba(74,58,193,.40); --mesh-b:rgba(23,177,78,.16); --chip-bg:rgba(124,126,223,.14);
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{background:#05060f;color:#fff;overflow:hidden;font-family:Manrope,"Plus Jakarta Sans",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.deck{position:fixed;inset:0;display:grid;place-items:center}
.stage{width:1280px;height:720px;position:relative;transform-origin:center}
.slide{position:absolute;inset:0;display:grid;place-items:center;background:var(--bg);color:var(--fg);
  opacity:0;visibility:hidden;pointer-events:none;transition:opacity .5s var(--ease),transform .55s var(--ease-out);overflow:hidden}
.slide::before{content:"";position:absolute;inset:-12%;z-index:0;
  background:radial-gradient(40% 52% at 12% 10%,var(--mesh-a),transparent 72%),radial-gradient(46% 54% at 90% 92%,var(--mesh-b),transparent 74%)}
.slide.active{opacity:1;visibility:visible;pointer-events:auto}
.slide-inner{position:relative;z-index:2;width:100%;height:100%;padding:60px 84px 70px;display:flex;flex-direction:column;justify-content:center;gap:22px}
.slide-foot{position:absolute;z-index:3;right:84px;bottom:28px;font-size:12px;letter-spacing:.18em;color:var(--muted);opacity:.6}
.foot-n{font-variant-numeric:tabular-nums;font-weight:700} .foot-n i{opacity:.4;font-style:normal;margin:0 4px}
.reveal{opacity:0;transform:translateY(16px);transition:opacity .6s var(--ease-out),transform .6s var(--ease-out)}
.slide.active .reveal{opacity:1;transform:none}
.kicker{font-size:12.5px;font-weight:800;letter-spacing:.22em;text-transform:uppercase;color:var(--accent2)}
.s-title{font-weight:800;font-size:clamp(31px,4.5vw,56px);line-height:1.02;letter-spacing:-.03em;text-wrap:balance;max-width:20ch}
.lead{font-size:clamp(15px,1.5vw,20px);line-height:1.5;color:var(--muted);max-width:64ch}
.lead b{color:var(--fg);font-weight:700} .lead i{font-style:italic;color:var(--accent)}
.grad{background:var(--grad);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:transparent}
.red{color:var(--danger)}
.srcnote{font-size:13px;line-height:1.45;color:var(--muted);opacity:.92;padding-left:13px;border-left:2px solid var(--card-line);max-width:60ch}
.srcnote b{color:var(--fg)}
.chip{display:inline-flex;align-items:center;gap:9px;align-self:flex-start;font-size:14px;font-weight:700;padding:9px 17px;border-radius:100px;border:1px solid var(--card-line);background:var(--chip-bg);color:var(--fg)}
.chip::before{content:"\25C6";color:var(--accent3);font-size:10px}
.chiprow{display:flex;gap:11px;flex-wrap:wrap}
.chip2{font-weight:700;font-size:14.5px;padding:10px 17px;border-radius:100px;background:var(--chip-bg);border:1px solid var(--card-line);color:var(--fg);transition:transform .18s var(--ease),border-color .2s}
.slide.active .chip2:hover{transform:translateY(-2px);border-color:var(--accent)}
/* cover / close / brand */
.layout-cover,.layout-close,.layout-brand,.layout-divider{align-items:flex-start;justify-content:center;gap:22px}
.cover-logo img{height:54px;width:auto;display:block} .cover-logo.big img{height:72px}
.logo-light{display:none}.slide.is-light .logo-light{display:block} .slide.is-light .logo-dark{display:none}
.slide-mark{position:absolute;top:34px;right:38px;height:26px;width:auto;z-index:3;opacity:.85;pointer-events:none}
.layout-close .slide-mark,.layout-brand .slide-mark,.layout-cover .slide-mark{display:none}
.cover-stats{display:flex;flex-wrap:wrap;gap:10px 26px;margin-top:6px;font-size:15px;color:var(--muted)}
.cover-stats span{display:inline-flex;gap:7px;align-items:baseline} .cover-stats b{color:var(--fg);font-weight:800;font-size:18px} .cover-stats i{font-style:normal;color:var(--accent3);font-weight:800}
.layout-cover{gap:16px} .layout-cover .s-title{font-size:clamp(30px,3.6vw,46px);max-width:25ch}
.layout-cover .eqs{gap:10px} .layout-cover .eq{font-size:clamp(17px,2.1vw,25px)}
.close-cta{font-weight:800;font-size:clamp(24px,3vw,38px);color:var(--fg);letter-spacing:-.01em}
.close-cta::before{content:"";display:inline-block;width:34px;height:3px;background:var(--grad);border-radius:3px;vertical-align:middle;margin-right:16px}
.close-row{display:flex;align-items:center;gap:34px;margin-top:8px}
.close-qr{display:flex;flex-direction:column;align-items:center;gap:7px}
.close-qr img{width:132px;height:132px;border-radius:14px;background:#fff;padding:10px;box-shadow:0 14px 34px rgba(0,0,0,.3)}
.close-qr span{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.close-txt{max-width:38ch} .close-txt p{font-size:17px;line-height:1.5;color:var(--muted)} .close-txt b{color:var(--fg)}
.close-mail{margin-top:10px;font-weight:800;color:var(--accent)!important;font-size:15px!important;letter-spacing:.02em}
/* statement / brand / divider */
.layout-statement,.layout-brand{gap:28px}
.bigquote{font-weight:800;line-height:1.08;letter-spacing:-.03em;font-size:clamp(32px,5vw,58px);text-wrap:balance;max-width:22ch;border-left:3px solid var(--accent3);padding-left:30px}
.dv-mark{font-size:13px;font-weight:800;letter-spacing:.3em;color:var(--accent3);text-transform:uppercase}
.layout-divider .s-title{font-size:clamp(40px,6vw,72px)}
/* eqs */
.eqs{display:flex;flex-direction:column;gap:14px}
.eq{display:flex;align-items:center;gap:18px;font-weight:800;font-size:clamp(20px,2.8vw,33px)}
.eq span{color:var(--fg)} .eq i{font-style:normal;font-weight:800;font-size:1.05em}
.eq-neq i{color:var(--muted)} .eq-eq i{color:var(--accent3)} .eq-eq span:last-child{color:var(--accent3)}
/* split */
.split{display:grid;grid-template-columns:1fr 1fr;gap:36px;align-items:center}
.split-l,.split-r{display:flex;flex-direction:column;gap:14px}
/* stat */
.statrow{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.statrow-2{grid-template-columns:1fr 1fr} .statrow-3{grid-template-columns:repeat(3,1fr)}
.stat{display:flex;flex-direction:column;gap:4px;padding:18px 20px;border-radius:16px;background:var(--card);border:1px solid var(--card-line);transition:transform .2s var(--ease),box-shadow .25s,border-color .25s}
.slide.active .stat:hover{transform:translateY(-4px);border-color:var(--accent);box-shadow:0 16px 34px rgba(8,10,30,.2)}
.statrow.bare .stat{background:none;border:none;padding:4px 0}
.statrow.bare .stat:hover{transform:none;box-shadow:none}
.stat-num{font-weight:800;line-height:1;font-size:clamp(38px,5vw,64px);letter-spacing:-.03em;font-variant-numeric:tabular-nums;display:flex;align-items:baseline;gap:1px;color:var(--accent)}
.statrow.bare .stat-num{font-size:clamp(46px,6.4vw,80px)}
.statrow.st-mini .stat-num{font-size:clamp(32px,4vw,48px)}
.stat-green .stat-num{color:var(--accent3)} .stat-blue .stat-num{color:var(--accent2)} .stat-danger .stat-num{color:var(--danger)}
.stat-pre,.stat-suf{font-size:.48em;font-weight:700}
.stat-label{font-size:15px;font-weight:700;color:var(--fg);line-height:1.25}
.statrow.bare .stat-label{color:var(--muted);font-weight:600;font-size:14.5px}
.stat-sub{font-size:13px;color:var(--muted);line-height:1.3}
.stat-danger .stat-sub{color:var(--danger);opacity:.85;font-weight:600}
.vstats{gap:14px 16px} .vstats .stat-num{font-size:clamp(32px,3.6vw,46px)} .vstats .stat-sub{font-size:12px}
/* cards */
.grid{display:grid;gap:16px}.grid-2{grid-template-columns:repeat(2,1fr)}.grid-3{grid-template-columns:repeat(3,1fr)}
.card{position:relative;padding:23px 22px;border-radius:18px;background:var(--card);border:1px solid var(--card-line);display:flex;flex-direction:column;gap:9px;overflow:hidden;transition:transform .2s var(--ease),box-shadow .25s,border-color .25s}
.slide.active .card:hover{transform:translateY(-5px);border-color:var(--accent);box-shadow:0 18px 38px rgba(8,10,30,.22)}
.card::before{content:"";position:absolute;left:0;top:0;width:100%;height:3px;background:var(--accent)}
.card-green::before{background:var(--accent3)} .card-blue::before{background:var(--accent2)} .card-danger::before{background:var(--danger)}
.card-num{font-weight:800;font-size:24px;color:var(--accent)}
.card-green .card-num{color:var(--accent3)} .card-blue .card-num{color:var(--accent2)} .card-danger .card-num{color:var(--danger)}
.card-head{font-weight:800;font-size:19px;line-height:1.18;color:var(--fg)}
.card-body{font-size:15px;line-height:1.45;color:var(--muted)} .card-body b{color:var(--fg)} .card-body i{color:var(--accent);font-style:italic}
/* bullets */
.bullets{list-style:none;display:flex;flex-direction:column;gap:11px}
.bullets li{position:relative;padding-left:24px;font-size:16px;line-height:1.42;color:var(--muted)}
.bullets li b{color:var(--fg);font-weight:700}
.bullets li::before{content:"";position:absolute;left:2px;top:8px;width:8px;height:8px;border-radius:2px;background:var(--accent3);transform:rotate(45deg)}
/* flow */
.flow{display:flex;flex-wrap:wrap;align-items:center;gap:10px}
.flow-step{font-weight:700;font-size:16.5px;padding:13px 19px;border-radius:13px;background:var(--card);border:1px solid var(--card-line);color:var(--fg);transition:transform .18s var(--ease),border-color .2s}
.slide.active .flow-step:hover{transform:translateY(-3px);border-color:var(--accent2)}
.flow-step.hot{border-color:var(--accent2);color:var(--accent2);box-shadow:0 0 24px rgba(68,101,238,.16)}
.flow-step.win{background:var(--grad3);color:#fff;border:none}
.flow-arr{color:var(--accent);font-weight:800;font-size:18px;font-style:normal}
/* product / demo */
.prod{display:grid;grid-template-columns:1fr 1.05fr;gap:40px;align-items:center;width:100%}
.prod-l{display:flex;flex-direction:column;gap:24px}
.prod-steps{display:flex;flex-direction:column;gap:13px}
.ps{display:flex;align-items:center;gap:13px;font-weight:700;font-size:18px;color:var(--fg)}
.ps span{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;font-size:14px;color:#fff;background:var(--grad);flex:none;font-weight:800}
.demo-frame{border-radius:18px;overflow:hidden;border:1px solid var(--card-line);background:var(--bg2);box-shadow:0 28px 64px rgba(0,0,0,.34)}
.demo-bar{display:flex;align-items:center;gap:7px;padding:12px 17px;background:var(--card);border-bottom:1px solid var(--card-line)}
.demo-bar>span{width:11px;height:11px;border-radius:50%;background:var(--line)}
.demo-url{margin-left:14px;font-size:13px;color:var(--muted);background:var(--bg);padding:5px 14px;border-radius:6px;flex:1;max-width:280px}
.mock{position:relative;padding:44px 28px 38px;display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;background:radial-gradient(60% 60% at 50% 35%,rgba(124,126,223,.22),transparent 70%)}
.mock-orb{width:92px;height:92px;border-radius:50%;background:conic-gradient(from 0deg,#6D70F9,#4465EE,#17B14E,#6D70F9);filter:blur(2px);opacity:.9;box-shadow:0 0 60px rgba(109,112,249,.6);animation:spin 8s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.mock-play{position:absolute;top:62px;font-size:28px;color:#fff;opacity:.95}
.mock-h{font-weight:800;font-size:21px;color:var(--fg);margin-top:14px}
.mock-s{font-size:14px;color:var(--muted)} .mock-meta{font-size:12.5px;color:var(--accent);font-weight:700;margin-top:4px}
/* engine */
.layout-engine{gap:14px}
.engine{display:grid;grid-template-columns:1fr auto 1fr;gap:26px;align-items:center;margin-top:2px}
.eng-col{display:flex;flex-direction:column;gap:11px}
.eng-out{align-items:flex-end;text-align:right}
.eng-h{font-weight:800;font-size:12px;letter-spacing:.2em;color:var(--accent2)}
.eng-item{font-size:15px;font-weight:600;color:var(--fg);padding:8px 13px;border-radius:10px;background:var(--card);border:1px solid var(--card-line)}
.eng-out .eng-item{color:var(--accent3)}
.eng-core{display:flex;flex-direction:column;align-items:center;gap:10px}
.eng-ring{width:172px;height:172px;border-radius:50%;display:grid;place-items:center;text-align:center;position:relative;background:radial-gradient(circle,rgba(124,126,223,.14),transparent 68%)}
.eng-ring::before{content:"";position:absolute;inset:0;border-radius:50%;padding:3px;background:conic-gradient(from 0deg,#6D70F9,#4465EE,#17B14E,#6D70F9);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:spin 9s linear infinite}
.eng-core-in{z-index:1} .eng-core-in b{display:block;font-weight:800;font-size:34px;color:var(--fg);line-height:1} .eng-core-in span{font-size:14px;font-weight:700;color:var(--accent)}
.eng-cap{font-size:12.5px;font-weight:700;color:var(--accent3);text-align:center;max-width:200px}
.eng-methods{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:6px}
.em{font-size:14px;color:var(--muted);padding:12px 15px;border-radius:12px;background:var(--card);border:1px solid var(--card-line);transition:border-color .2s,transform .18s var(--ease);cursor:default}
.slide.active .em:hover{border-color:var(--accent2);transform:translateY(-2px)} .em b{display:block;color:var(--accent2);font-size:15px;margin-bottom:2px} .em small{font-size:12.5px;color:var(--muted)}
/* barchart */
.barchart{display:flex;flex-direction:column;gap:15px;width:100%}
.bar{cursor:default} .bar-top{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px;font-size:15px}
.bar-top span{color:var(--fg);font-weight:600} .bar-top b{color:var(--accent);font-weight:800;font-variant-numeric:tabular-nums}
.bar-track{height:14px;border-radius:100px;background:var(--bg2);overflow:hidden;border:1px solid var(--card-line)}
.bar-track i{display:block;height:100%;width:var(--w);border-radius:100px;background:var(--grad);transform:scaleX(0);transform-origin:left;transition:transform .9s var(--ease-out),filter .2s}
.slide.active .bar-track i{transform:scaleX(1)} .slide.active .bar:hover .bar-track i{filter:brightness(1.14)}
.bar-green .bar-top b{color:var(--accent3)} .bar-green .bar-track i{background:linear-gradient(100deg,var(--green),#43d98f)}
.bar-blue .bar-top b{color:var(--accent2)} .bar-blue .bar-track i{background:linear-gradient(100deg,var(--blue),#6f8cff)}
.bar-ink .bar-top b{color:var(--muted)} .bar-ink .bar-track i{background:var(--muted);opacity:.7}
/* revenue columns */
.rev-wrap{display:grid;grid-template-columns:1.5fr 1fr;gap:40px;align-items:center}
.revchart{display:flex;align-items:flex-end;justify-content:space-around;gap:24px;height:330px;padding-top:10px;border-bottom:2px solid var(--card-line)}
.rc-col{flex:1;max-width:150px;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:7px}
.rc-val{font-weight:800;font-size:16px;color:var(--fg);font-variant-numeric:tabular-nums;text-align:center;line-height:1.1}
.rc-track{flex:1;width:100%;display:flex;align-items:flex-end;justify-content:center;min-height:0}
.rc-bar{width:76px;border-radius:9px 9px 0 0;display:flex;flex-direction:column-reverse;overflow:hidden;transform:scaleY(0);transform-origin:bottom;transition:transform .9s var(--ease-out);cursor:default}
.slide.active .rc-bar{transform:scaleY(1)}
.rc-base{width:100%;display:block} .rc-tgt{width:100%;display:block;cursor:pointer}
.rc-ink .rc-base{background:linear-gradient(180deg,#9aa3c9,#7c84ad)} .rc-blue .rc-base{background:linear-gradient(180deg,#6f8cff,var(--blue))}
.rc-violet .rc-base{background:linear-gradient(180deg,#8a7df0,var(--violet))} .rc-green .rc-base{background:linear-gradient(180deg,#43d98f,var(--green))}
.rc-tgt{background:repeating-linear-gradient(45deg,rgba(23,177,78,.55) 0 7px,rgba(23,177,78,.30) 7px 14px);border-bottom:2px dashed rgba(255,255,255,.55)}
.slide.active .rc-bar:hover{filter:brightness(1.08)}
.rc-yoy{font-size:12.5px;font-weight:800;color:var(--accent3);font-variant-numeric:tabular-nums} .rc-yoy-base{color:var(--muted)}
.rc-year{font-size:14px;font-weight:700;color:var(--muted)}
.st-mini{grid-template-columns:1fr 1fr;gap:16px 22px}
/* stackbar */
.stackbar{display:flex;flex-direction:column;gap:14px;width:100%}
.sb-cols{display:flex;align-items:flex-end;justify-content:space-around;gap:18px;height:212px;padding:0 4px;border-bottom:2px solid var(--card-line)}
.sb-col{flex:1;max-width:96px;display:flex;flex-direction:column;align-items:center;gap:7px;height:100%;justify-content:flex-end}
.sb-bar{width:56px;border-radius:8px 8px 0 0;overflow:hidden;display:flex;flex-direction:column-reverse;transform:scaleY(0);transform-origin:bottom;transition:transform .85s var(--ease-out)}
.slide.active .sb-bar{transform:scaleY(1)}
.sb-seg{width:100%;display:block;cursor:pointer;transition:filter .2s}
.slide.active .sb-bar:hover .sb-seg{filter:brightness(.55)} .slide.active .sb-seg:hover{filter:brightness(1.2)}
.sb-tot{font-weight:800;font-size:15px;color:var(--fg)} .sb-lab{font-size:11.5px;font-weight:700;color:var(--muted);text-align:center;line-height:1.2}
.sb-legend{display:flex;gap:18px;justify-content:center;flex-wrap:wrap}
.sb-leg{display:flex;align-items:center;gap:7px;font-size:13.5px;color:var(--muted);font-weight:600} .sb-leg i{width:12px;height:12px;border-radius:4px}
/* margin line */
.mline{width:100%} .mline svg{width:100%;height:auto;overflow:visible}
.ml-grid{stroke:var(--card-line);stroke-width:1;stroke-dasharray:3 4}
.ml-ytxt{fill:var(--muted);font-size:11px;font-weight:700;text-anchor:end;font-variant-numeric:tabular-nums}
.ml-xtxt{fill:var(--muted);font-size:12px;font-weight:700;text-anchor:middle}
.ml-area{fill:url(#mlgrad);opacity:0;transition:opacity .9s var(--ease-out) .25s}
.slide.active .ml-area{opacity:.5}
.ml-line{fill:none;stroke:var(--accent3);stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.1s var(--ease-out)}
.slide.active .ml-line{stroke-dashoffset:0}
.ml-dot{fill:var(--bg);stroke:var(--accent3);stroke-width:3;cursor:pointer;transition:r .2s}
.slide.active .ml-dot:hover{r:7.5}
.ml-val{fill:var(--fg);font-size:13px;font-weight:800;text-anchor:middle;font-variant-numeric:tabular-nums}
/* funnel */
.funnel{display:flex;flex-direction:column;gap:9px;width:100%}
.fn-row{display:flex;justify-content:center}
.fn-bar{width:var(--w);min-width:120px;padding:11px 16px;border-radius:12px;color:#fff;text-align:center;cursor:default;
  clip-path:polygon(3% 0,97% 0,93% 100%,7% 100%);transition:transform .18s var(--ease),filter .2s}
.slide.active .fn-bar:hover{transform:translateY(-2px);filter:brightness(1.08)}
.fn-bar b{display:block;font-weight:800;font-size:16px;line-height:1.1} .fn-bar small{font-size:12px;opacity:.92;font-weight:600}
.fn-blue{background:linear-gradient(100deg,#4465EE,#6f8cff)} .fn-violet{background:linear-gradient(100deg,#5a49d0,#8a7df0)}
.fn-green{background:linear-gradient(100deg,#17B14E,#43d98f)} .fn-win{background:var(--grad3);box-shadow:0 12px 30px rgba(38,185,111,.32)}
.gtm{grid-template-columns:1.15fr .85fr}
/* scale (mix + margin) */
.layout-scale{gap:16px} .scale-grid{display:grid;grid-template-columns:1fr 1fr;gap:32px;align-items:center}
.scale-c{display:flex;flex-direction:column;gap:12px} .scale-h{font-size:13px;font-weight:800;letter-spacing:.04em;color:var(--muted);text-transform:uppercase} .scale-h b{color:var(--accent3)}
.scale-foot{display:flex;align-items:center;gap:20px;flex-wrap:wrap}
.margin-pill{display:flex;flex-direction:column;gap:1px;padding:11px 20px;border-radius:14px;background:var(--card);border:1px solid var(--card-line);border-left:4px solid var(--accent3)}
.margin-pill span{font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.margin-pill b{font-size:24px;font-weight:800;color:var(--fg);font-variant-numeric:tabular-nums;display:flex;align-items:center} .margin-pill i{color:var(--accent3);font-style:normal;font-weight:800;margin:0 8px}
.scale-note{font-size:14.5px;color:var(--muted);line-height:1.45;max-width:46ch;flex:1;min-width:240px} .scale-note b{color:var(--fg);font-weight:700}
/* tss */
.tss{display:flex;gap:30px;align-items:center}
.tss-rings{position:relative;width:230px;height:230px;flex:none}
.ring{position:absolute;border-radius:50%;display:grid;place-items:start center;padding-top:11px;font-weight:800;font-size:13px;left:50%;top:50%;transform:translate(-50%,-50%);cursor:pointer;transition:filter .2s}
.ring span{color:#fff;letter-spacing:.1em} .slide.active .ring:hover{filter:brightness(1.18) saturate(1.2)}
.ring.r0{width:230px;height:230px;background:rgba(74,58,193,.20);border:1px solid var(--violet)}
.ring.r1{width:158px;height:158px;background:rgba(68,101,238,.30);border:1px solid var(--blue)}
.ring.r2{width:88px;height:88px;background:var(--green);border:1px solid var(--green);place-items:center;padding:0}
.is-light .ring.r0 span,.is-light .ring.r1 span{color:#2a2470}
.tss-legend{display:flex;flex-direction:column;gap:13px}
.tss-leg{display:flex;gap:11px;align-items:flex-start;font-size:14.5px;cursor:default;transition:transform .18s var(--ease)}
.slide.active .tss-leg:hover{transform:translateX(4px)}
.tss-leg .dot{width:14px;height:14px;border-radius:4px;margin-top:3px;flex:none}
.tss-leg .d0{background:var(--violet)} .tss-leg .d1{background:var(--blue)} .tss-leg .d2{background:var(--green)}
.tss-leg b{color:var(--fg);font-weight:800} .tss-leg small{display:block;color:var(--muted);font-size:12.5px}
/* donut */
.donut-wrap{display:flex;align-items:center;gap:28px}
.donut-svg{position:relative;width:192px;height:192px;flex:none}
.donut-svg svg{width:100%;height:100%;overflow:visible}
.dn-arc{transition:stroke-width .22s var(--ease),opacity .22s;cursor:pointer}
.slide.active .donut-svg:hover .dn-arc{opacity:.4} .slide.active .donut-svg .dn-arc:hover{opacity:1;stroke-width:21}
.dn-center{position:absolute;inset:0;display:grid;place-items:center;text-align:center;pointer-events:none;gap:2px}
.dn-c-pct{font-weight:800;font-size:34px;color:var(--fg);font-variant-numeric:tabular-nums;line-height:1}
.dn-c-lab{font-size:12px;color:var(--muted);max-width:96px;line-height:1.2;font-weight:600}
.donut-legend{display:flex;flex-direction:column;gap:13px}
.dn-leg{display:flex;align-items:center;gap:10px;font-size:15px;color:var(--muted);cursor:default;transition:transform .18s var(--ease)}
.slide.active .dn-leg:hover{transform:translateX(4px)} .dn-leg span{width:14px;height:14px;border-radius:4px;flex:none} .dn-leg b{color:var(--fg);font-weight:800}
/* b2c2b */
.layout-b2c2b{gap:24px}
.b2flow{display:flex;align-items:stretch;gap:12px;flex-wrap:wrap}
.b2step{flex:1;min-width:130px;display:flex;flex-direction:column;gap:5px;padding:20px 18px;border-radius:16px;background:var(--card);border:1px solid var(--card-line);position:relative;transition:transform .2s var(--ease),border-color .2s}
.slide.active .b2step:hover{transform:translateY(-5px);border-color:var(--accent)}
.b2n{position:absolute;top:12px;right:14px;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;font-size:12px;font-weight:800;color:#fff;background:var(--grad)}
.b2step b{font-weight:800;font-size:23px;color:var(--fg)} .b2step small{font-size:13px;color:var(--muted);line-height:1.3}
.b2win{flex:1.5;background:var(--grad3);border:none;box-shadow:0 16px 40px rgba(38,185,111,.3)}
.b2win b{color:#fff;font-size:30px} .b2win small{color:rgba(255,255,255,.92);font-weight:700}
.b2arr{display:flex;align-items:center;color:var(--accent);font-weight:800;font-size:22px;font-style:normal}
/* pricing blocks */
.layout-blocks{gap:18px}
.pblocks{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:4px}
.pblock{padding:23px 22px;border-radius:20px;background:var(--card);border:1px solid var(--card-line);display:flex;flex-direction:column;gap:13px;transition:transform .2s var(--ease),box-shadow .25s,border-color .25s;position:relative;overflow:hidden}
.pblock::before{content:"";position:absolute;left:0;top:0;width:100%;height:4px;background:var(--accent)}
.pblock-green::before{background:var(--accent3)} .pblock-blue::before{background:var(--accent2)}
.slide.active .pblock:hover{transform:translateY(-6px);border-color:var(--accent);box-shadow:0 22px 46px rgba(8,10,30,.26)}
.pb-head{display:flex;flex-direction:column;gap:4px}
.pb-tag{font-weight:800;font-size:13px;letter-spacing:.06em;color:var(--accent);text-transform:uppercase}
.pblock-green .pb-tag{color:var(--accent3)} .pblock-blue .pb-tag{color:var(--accent2)}
.pb-role{font-weight:700;font-size:17px;color:var(--fg)}
.pb-icon{font-size:32px;line-height:1}
.pb-price b{display:block;font-weight:800;font-size:29px;color:var(--fg);letter-spacing:-.02em} .pb-price b.pb-2{margin-top:10px}
.pb-price small{display:block;font-size:13px;color:var(--muted);font-weight:600} .pb-tag2{margin-top:9px;color:var(--accent)!important;font-weight:700!important}
.pblock-green .pb-tag2{color:var(--accent3)!important} .pblock-blue .pb-tag2{color:var(--accent2)!important}
/* map2x2 */
.map2x2{display:grid;grid-template-columns:20px 1fr;grid-template-rows:1fr 20px;gap:6px;width:100%;height:400px}
.mp-axis-y{grid-column:1;grid-row:1;writing-mode:vertical-rl;transform:rotate(180deg);display:flex;justify-content:space-between;align-items:center;font-size:11.5px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.mp-axis-x{grid-column:2;grid-row:2;display:flex;justify-content:space-between;align-items:center;font-size:11.5px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.mp-plane{grid-column:2;grid-row:1;position:relative;border-left:2px solid var(--card-line);border-bottom:2px solid var(--card-line);
  background:linear-gradient(var(--card-line) 1px,transparent 1px) 0 50%/100% 50%,linear-gradient(90deg,var(--card-line) 1px,transparent 1px) 50% 0/50% 100%;background-color:rgba(124,126,223,.05)}
.mp-dot{position:absolute;transform:translate(-50%,-50%);font-size:13px;font-weight:700;color:var(--fg);white-space:nowrap;padding:6px 11px;border-radius:9px;background:var(--card);border:1px solid var(--card-line);cursor:default;transition:transform .18s var(--ease),border-color .2s}
.slide.active .mp-dot:hover{transform:translate(-50%,-50%) scale(1.08);border-color:var(--accent)}
.mp-big{color:#fff;background:var(--grad3);border:none;font-weight:800;font-size:14.5px;box-shadow:0 0 26px rgba(38,185,111,.4)}
/* nsm cards */
.layout-nsm{gap:26px}
.nsm-grid{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.nsm-card{position:relative;padding:30px 28px;border-radius:22px;overflow:hidden;display:flex;flex-direction:column;gap:10px;border:1px solid var(--card-line);background:var(--card);transition:transform .22s var(--ease),box-shadow .3s}
.nsm-card::after{content:"";position:absolute;right:-40px;top:-40px;width:180px;height:180px;border-radius:50%;opacity:.18;filter:blur(6px)}
.nsm-prod::after{background:radial-gradient(circle,#17B14E,transparent 70%)}
.nsm-neg::after{background:radial-gradient(circle,#6D70F9,transparent 70%)}
.slide.active .nsm-card:hover{transform:translateY(-7px)}
.slide.active .nsm-prod:hover{box-shadow:0 22px 50px rgba(23,177,78,.32)} .slide.active .nsm-neg:hover{box-shadow:0 22px 50px rgba(109,112,249,.34)}
.nsm-icon{width:56px;height:56px;border-radius:16px;display:grid;place-items:center;font-size:27px;color:#fff;z-index:1}
.nsm-prod .nsm-icon{background:linear-gradient(135deg,#17B14E,#1fa9a0)} .nsm-neg .nsm-icon{background:linear-gradient(135deg,#6D70F9,#4465EE)}
.nsm-tag{font-weight:800;font-size:13px;letter-spacing:.14em;text-transform:uppercase;z-index:1}
.nsm-prod .nsm-tag{color:#17B14E} .nsm-neg .nsm-tag{color:var(--violet2)}
.is-dark .nsm-prod .nsm-tag{color:#2FD06E} .is-dark .nsm-neg .nsm-tag{color:#A6A7FF}
.nsm-v{font-weight:800;font-size:clamp(23px,2.7vw,31px);line-height:1.1;color:var(--fg);z-index:1} .nsm-v span{color:var(--muted);font-weight:700}
.nsm-sub{font-size:14.5px;color:var(--muted);line-height:1.4;z-index:1}
/* team */
.layout-team{gap:20px}
.team{display:grid;grid-template-columns:repeat(6,1fr);gap:13px}
.mem{display:flex;flex-direction:column;align-items:center;text-align:center;gap:7px;padding:15px 9px;border-radius:16px;background:var(--card);border:1px solid var(--card-line);transition:transform .2s var(--ease),border-color .2s}
.slide.active .mem:hover{transform:translateY(-5px);border-color:var(--accent)}
.mem-av{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;font-weight:800;font-size:18px;color:#fff;background:var(--grad)}
.mem-green .mem-av{background:linear-gradient(135deg,#17B14E,#1fa9a0)} .mem-blue .mem-av{background:linear-gradient(135deg,#4465EE,#6f8cff)}
.mem-n{font-weight:800;font-size:13.5px;color:var(--fg);line-height:1.15} .mem-r{font-size:11px;color:var(--muted);line-height:1.25}
/* timeline */
.tl{display:grid;grid-template-columns:repeat(4,1fr);position:relative;margin:16px 0}
.tl::before{content:"";position:absolute;left:6%;right:6%;top:9px;height:2px;background:var(--line)}
.tl-item{position:relative;padding:0 14px;display:flex;flex-direction:column;gap:9px}
.tl-dot{width:18px;height:18px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 5px var(--bg),0 0 18px rgba(74,58,193,.4);z-index:2;transition:transform .2s var(--ease)}
.slide.active .tl-item:hover .tl-dot{transform:scale(1.25)}
.tl-item.win .tl-dot{background:var(--accent3);box-shadow:0 0 0 5px var(--bg),0 0 18px rgba(38,185,111,.45)}
.tl-when{font-weight:800;font-size:19px;color:var(--accent)} .tl-item.win .tl-when{color:var(--accent3)}
.tl-what{font-size:15px;line-height:1.4;color:var(--muted)} .tl-what b{color:var(--fg)}
/* ask */
.layout-ask{gap:18px}
.ask-grid{display:grid;grid-template-columns:.9fr 1.1fr;gap:40px;align-items:center;margin-top:6px}
.ask-left{display:flex;justify-content:center}.ask-right{display:flex;flex-direction:column;gap:16px}
.ask-note{font-size:15px;line-height:1.5;color:var(--muted);padding:14px 18px;border-radius:14px;background:var(--card);border:1px solid var(--card-line)} .ask-note b{color:var(--fg)}
/* KPI grid (backup) */
.kpigrid{display:grid;gap:16px} .kpigrid-3{grid-template-columns:repeat(3,1fr)} .kpigrid-2{grid-template-columns:repeat(2,1fr)} .kpigrid-1{grid-template-columns:1fr}
.kpi{padding:20px 22px;border-radius:18px;background:var(--card);border:1px solid var(--card-line);position:relative;overflow:hidden;transition:transform .2s var(--ease),border-color .2s}
.slide.active .kpi:hover{transform:translateY(-4px);border-color:var(--accent)}
.kpi::before{content:"";position:absolute;left:0;top:0;height:100%;width:3px;background:var(--accent)}
.kpi-green::before{background:var(--accent3)} .kpi-blue::before{background:var(--accent2)}
.kpi-v{font-weight:800;font-size:clamp(24px,2.7vw,32px);color:var(--accent);letter-spacing:-.02em;font-variant-numeric:tabular-nums;line-height:1}
.kpi-green .kpi-v{color:var(--accent3)} .kpi-blue .kpi-v{color:var(--accent2)}
.kpi-k{font-weight:800;font-size:14.5px;color:var(--fg);margin-top:7px} .kpi-n{font-size:13px;color:var(--muted);line-height:1.35;margin-top:2px}
/* terms (SAFE) */
.terms{display:flex;flex-direction:column;gap:0;border-radius:16px;overflow:hidden;border:1px solid var(--card-line);background:var(--card)}
.term{display:flex;justify-content:space-between;gap:16px;padding:13px 18px;border-bottom:1px solid var(--card-line);font-size:15px}
.term:last-child{border-bottom:none}
.term-k{color:var(--muted);font-weight:600} .term-v{color:var(--fg);font-weight:800;text-align:right} .term-v i{color:var(--accent);font-style:normal;font-weight:600;font-size:13px}
/* valuation */
.valbox{display:grid;grid-template-columns:.8fr 1.2fr;gap:30px;align-items:center;padding:26px;border-radius:20px;background:var(--card);border:1px solid var(--card-line)}
.vb-main{display:flex;flex-direction:column;gap:4px;text-align:center;padding-right:30px;border-right:1px solid var(--card-line)}
.vb-main span{font-size:13px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.06em}
.vb-main b{font-size:clamp(40px,5vw,60px);font-weight:800;color:var(--accent);letter-spacing:-.03em;line-height:1} .vb-main small{font-size:13px;color:var(--muted);font-weight:600}
/* risk */
.card.risk{gap:10px} .card.risk::before{background:var(--danger)}
.risk-r{font-weight:800;font-size:16px;color:var(--fg);line-height:1.3}
.risk-m{font-size:14px;color:var(--muted);line-height:1.4} .risk-m b{color:var(--accent3);font-weight:800;margin-right:5px}
/* pipeline */
.pipeline{display:flex;flex-direction:column;border-radius:16px;overflow:hidden;border:1px solid var(--card-line);background:var(--card);width:100%}
.pl-row{display:grid;grid-template-columns:1.4fr 1.1fr 1.2fr .9fr .7fr;gap:12px;align-items:center;padding:13px 20px;border-bottom:1px solid var(--card-line);font-size:14.5px}
.pl-row:last-child{border-bottom:none}
.pl-head{font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);background:var(--bg2)}
.pl-acc{font-weight:800;color:var(--fg)} .pl-val{font-weight:800;color:var(--fg);font-variant-numeric:tabular-nums} .pl-prob{color:var(--muted);font-weight:700;font-variant-numeric:tabular-nums}
.pl-stage{font-style:normal;font-weight:800;font-size:12px;padding:4px 11px;border-radius:100px;display:inline-block}
.pl-won{background:rgba(23,177,78,.16);color:#17B14E} .is-dark .pl-won{color:#2FD06E}
.pl-hot{background:rgba(68,101,238,.16);color:var(--blue)} .is-dark .pl-hot{color:#7E97FF}
.pl-warm{background:rgba(124,126,223,.16);color:var(--violet)} .is-dark .pl-warm{color:#A6A7FF}
/* funds */
.layout-funds{gap:22px} .funds-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.fund{padding:24px 22px;border-radius:20px;background:var(--card);border:1px solid var(--card-line);position:relative;overflow:hidden;transition:transform .2s var(--ease),border-color .2s}
.slide.active .fund:hover{transform:translateY(-5px);border-color:var(--accent)}
.fund::before{content:"";position:absolute;left:0;top:0;width:100%;height:4px;background:var(--accent)}
.fund-green::before{background:var(--accent3)} .fund-blue::before{background:var(--accent2)}
.fund-pct{font-weight:800;font-size:42px;color:var(--accent);letter-spacing:-.03em;line-height:1} .fund-violet .fund-pct{color:var(--violet2)} .fund-green .fund-pct{color:var(--accent3)} .fund-blue .fund-pct{color:var(--accent2)}
.fund-amt{font-weight:800;font-size:17px;color:var(--fg);margin-top:2px;font-variant-numeric:tabular-nums}
.fund-k{font-weight:800;font-size:15px;color:var(--fg);margin-top:10px} .fund-d{font-size:13.5px;color:var(--muted);line-height:1.4;margin-top:3px}
/* dataroom */
.droom{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.dr-item{display:flex;gap:12px;align-items:flex-start;padding:16px 18px;border-radius:14px;background:var(--card);border:1px solid var(--card-line);transition:transform .18s var(--ease),border-color .2s}
.slide.active .dr-item:hover{transform:translateY(-3px);border-color:var(--accent)}
.dr-ico{font-size:22px;line-height:1.2} .dr-item b{display:block;font-size:14.5px;font-weight:800;color:var(--fg)} .dr-item small{font-size:12.5px;color:var(--muted);line-height:1.35}
.dr-cta{margin-top:6px;font-size:16px;color:var(--muted)} .dr-cta b{color:var(--accent);font-weight:800}
/* ebitda chart */
.ebchart{width:100%} .ebchart svg{width:100%;height:auto;overflow:visible}
.eb-grid{stroke:var(--card-line);stroke-width:1} .eb-zero{stroke:var(--muted);stroke-width:1.4;opacity:.6}
.eb-ytxt{fill:var(--muted);font-size:11px;font-weight:700;text-anchor:end;font-variant-numeric:tabular-nums}
.eb-bar{cursor:pointer;transition:filter .2s} .slide.active .eb-bar:hover{filter:brightness(1.14)}
rect.eb-pos{fill:var(--accent3)} rect.eb-neg{fill:var(--danger)}
.eb-val{font-size:13px;font-weight:800;text-anchor:middle;font-variant-numeric:tabular-nums}
text.eb-pos{fill:var(--accent3)} text.eb-neg{fill:var(--danger)}
.eb-x{fill:var(--muted);font-size:12.5px;font-weight:700;text-anchor:middle}
/* tooltip */
.tip{position:fixed;z-index:75;pointer-events:none;transform:translate(-50%,-100%);background:rgba(14,17,33,.97);color:#eef1ff;border:1px solid rgba(124,126,223,.55);padding:8px 13px;border-radius:10px;font-size:13.5px;font-weight:700;white-space:nowrap;opacity:0;transition:opacity .16s;box-shadow:0 10px 30px rgba(0,0,0,.45)}
.tip.show{opacity:1}
/* chrome */
.chrome{position:fixed;inset:0;z-index:50;pointer-events:none}
.ctrl{position:absolute;bottom:22px;right:26px;display:flex;gap:8px;pointer-events:auto}
.ctrl button{width:39px;height:39px;border-radius:11px;border:1px solid rgba(255,255,255,.16);background:rgba(20,26,61,.6);color:#fff;backdrop-filter:blur(10px);cursor:pointer;font-size:15px;display:grid;place-items:center;transition:transform .15s,background .2s}
.ctrl button:hover{background:rgba(74,58,193,.7)} .ctrl button:active{transform:scale(.92)}
.ctrl button:focus-visible{outline:2px solid var(--green);outline-offset:2px}
.arrow-zone{position:fixed;top:0;bottom:0;width:12%;z-index:40;cursor:pointer}.arrow-zone.left{left:0}.arrow-zone.right{right:0}
.notes{position:fixed;left:0;right:0;bottom:0;z-index:55;background:rgba(10,12,30,.97);backdrop-filter:blur(14px);border-top:2px solid rgba(124,126,223,.45);padding:18px 30px 24px;transform:translateY(101%);transition:transform .35s var(--ease);pointer-events:auto;max-height:44vh;overflow:auto}
.notes.open{transform:none}
.notes-h{font-weight:800;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:#A6A7FF;margin-bottom:9px;display:flex;justify-content:space-between;align-items:center}
.notes-h span{color:#8C97DC}
.notes p{font-size:clamp(15px,1.5vw,18px);line-height:1.6;color:#e7eaff;max-width:96ch}
.toc{position:fixed;inset:0;z-index:60;background:rgba(8,10,28,.96);backdrop-filter:blur(14px);padding:50px 60px;overflow:auto;display:none}
.toc.open{display:block}
.toc h3{font-weight:800;font-size:13px;letter-spacing:.22em;text-transform:uppercase;color:#8b7df0;margin-bottom:20px}
.toc-grid{display:grid;grid-template-columns:repeat(6,1fr);gap:9px}
.toc-item{display:flex;flex-direction:column;gap:4px;padding:11px 13px;border-radius:11px;background:rgba(30,37,78,.7);border:1px solid rgba(255,255,255,.08);color:#fff;cursor:pointer;text-align:left;transition:transform .15s,border-color .2s}
.toc-item:hover{transform:translateY(-3px);border-color:#43d98f}
.toc-item.toc-bk{background:rgba(20,24,54,.7);border-style:dashed}
.toc-n{font-weight:800;font-size:15px;color:#43d98f} .toc-bk .toc-n{color:#8b7df0} .toc-t{font-size:11.5px;color:#a9b2da;line-height:1.2}
.toc-close{position:absolute;top:26px;right:36px;font-size:22px;background:none;border:none;color:#fff;cursor:pointer}
.segbar{position:absolute;top:0;left:0;right:0;height:5px;display:flex;gap:2px;pointer-events:auto}
.seg{flex:var(--c) 1 0;height:4px;align-self:flex-start;background:rgba(140,151,220,.22);position:relative;cursor:pointer;transition:height .2s,background .25s}
.seg:hover,.seg.cur{height:7px;background:rgba(140,151,220,.38)}
.seg i{position:absolute;left:0;top:0;height:100%;width:var(--f,0%);background:linear-gradient(90deg,#4465EE,#17B14E);transition:width .45s var(--ease)}
.seg .lab{position:absolute;top:12px;left:0;font-size:10.5px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:#e7eaff;background:rgba(14,17,33,.94);border:1px solid rgba(124,126,223,.4);padding:4px 9px;border-radius:7px;white-space:nowrap;opacity:0;transform:translateY(-4px);transition:opacity .2s,transform .2s;pointer-events:none;z-index:6}
.seg:hover .lab{opacity:1;transform:none}
#btn-play.playing,#btn-notes.on{background:rgba(74,58,193,.85);color:#fff;box-shadow:0 0 18px rgba(124,126,223,.6)}
/* responsive móvil */
body.mobile .deck{place-items:stretch}
body.mobile .stage{width:100vw;height:100dvh;transform:none!important}
body.mobile .slide{display:block;overflow-y:auto;overflow-x:hidden;-webkit-overflow-scrolling:touch}
body.mobile .slide-inner{position:static;height:auto;min-height:100%;justify-content:flex-start;padding:54px clamp(18px,5.5vw,30px) 84px;gap:clamp(15px,4vw,22px)}
body.mobile .slide-foot{right:clamp(18px,5.5vw,30px);bottom:18px} body.mobile .slide-mark{top:18px;right:18px;height:22px}
body.mobile .split,body.mobile .gtm,body.mobile .prod,body.mobile .rev-wrap,body.mobile .ask-grid,body.mobile .grid-2,body.mobile .grid-3,body.mobile .nsm-grid,body.mobile .tss,body.mobile .donut-wrap,body.mobile .engine,body.mobile .pblocks,body.mobile .eng-methods,body.mobile .b2flow,body.mobile .scale-grid,body.mobile .funds-grid,body.mobile .valbox,body.mobile .droom{display:flex;flex-direction:column;gap:16px}
body.mobile .statrow,body.mobile .statrow-2,body.mobile .statrow-3,body.mobile .st-mini,body.mobile .kpigrid,body.mobile .kpigrid-3{display:grid;grid-template-columns:1fr 1fr;gap:14px}
body.mobile .team{grid-template-columns:repeat(3,1fr);gap:10px}
body.mobile .vb-main{border-right:none;border-bottom:1px solid var(--card-line);padding:0 0 16px}
body.mobile .eng-out{align-items:flex-start;text-align:left} body.mobile .b2arr{transform:rotate(90deg);align-self:center}
body.mobile .s-title{font-size:clamp(26px,7.2vw,38px);max-width:none}
body.mobile .bigquote{font-size:clamp(26px,7.4vw,40px);max-width:none}
body.mobile .lead{font-size:clamp(15px,4vw,18px);max-width:none}
body.mobile .eq{font-size:clamp(18px,5vw,27px)}
body.mobile .statrow.bare .stat-num{font-size:clamp(38px,11vw,58px)}
body.mobile .tss-rings,body.mobile .eng-ring{margin:0 auto}
body.mobile .donut-svg{width:160px;height:160px}
body.mobile .map2x2{height:330px}
body.mobile .revchart{height:250px;gap:12px} body.mobile .rc-bar{width:52px}
body.mobile .stackbar{overflow-x:auto} body.mobile .sb-cols{gap:14px;height:190px} body.mobile .sb-bar{width:42px}
body.mobile .pl-row{grid-template-columns:1.3fr .9fr .7fr;font-size:13px} body.mobile .pl-row span:nth-child(2),body.mobile .pl-head span:nth-child(2){display:none}
body.mobile .ctrl{bottom:14px;right:11px;gap:7px} body.mobile .ctrl button{width:42px;height:42px}
body.mobile .arrow-zone{display:none}
body.mobile .toc{padding:48px 22px} body.mobile .toc-grid{grid-template-columns:repeat(2,1fr)} body.mobile .notes{max-height:55vh}
@media (prefers-reduced-motion:reduce){
  .reveal{transition:none!important;opacity:1!important;transform:none!important}
  .slide{transition:opacity .2s!important}
  .bar-track i,.sb-bar,.rc-bar,.seg i,.ml-line,.ml-area,.eng-ring::before,.mock-orb,.lt-dot::after{transition:none!important;animation:none!important}
  .slide.active .bar-track i{transform:scaleX(1)} .slide.active .sb-bar,.slide.active .rc-bar{transform:scaleY(1)}
  .slide.active .ml-line{stroke-dashoffset:0} .slide.active .ml-area{opacity:.5}
}
"""

JS = r"""
const slides=[...document.querySelectorAll('.slide')];const total=slides.length;let cur=0;
const stage=document.querySelector('.stage'),segbar=document.querySelector('#segbar'),tip=document.querySelector('#tip');
const notes=document.querySelector('#notes'),notesBody=document.querySelector('#notes-body'),notesN=document.querySelector('#notes-n');
let mode=localStorage.getItem('aecode-vc-mode')||'mix';
const reduced=matchMedia('(prefers-reduced-motion:reduce)').matches;
const chapters=[];
slides.forEach((s,i)=>{const c=s.dataset.ch,last=chapters[chapters.length-1];
  if(last&&last.name===c){last.count++}else{chapters.push({name:c,start:i,count:1})}});
chapters.forEach(ch=>{const seg=document.createElement('div');seg.className='seg';seg.style.setProperty('--c',ch.count);
  seg.innerHTML='<i></i><span class="lab">'+ch.name+'</span>';seg.title=ch.name;
  seg.onclick=()=>{stopPlay();go(ch.start)};segbar.appendChild(seg);ch.el=seg;ch.fill=seg.querySelector('i');});
function updateSeg(){chapters.forEach(ch=>{const endEx=ch.start+ch.count;let f=0;
  if(cur>=endEx)f=100;else if(cur<ch.start)f=0;else f=((cur-ch.start+1)/ch.count)*100;
  ch.fill.style.width=f+'%';ch.el.classList.toggle('cur',cur>=ch.start&&cur<endEx);});}
function applyTheme(){slides.forEach(s=>{const b=s.dataset.base,e=mode==='mix'?b:mode;
  s.classList.toggle('is-dark',e==='dark');s.classList.toggle('is-light',e==='light');});}
function isMobile(){return matchMedia('(max-width:820px),(orientation:portrait) and (max-width:1024px)').matches}
function fit(){if(isMobile()){document.body.classList.add('mobile');stage.style.transform='none';}
  else{document.body.classList.remove('mobile');stage.style.transform='scale('+Math.min(innerWidth/1280,innerHeight/720)+')';}}
function countUp(s){s.querySelectorAll('[data-count]').forEach(el=>{const t=parseFloat(el.dataset.count);
  if(isNaN(t))return;const dec=(el.dataset.count.split('.')[1]||'').length,d=900,t0=performance.now();
  (function st(n){const p=Math.min((n-t0)/d,1),e=1-Math.pow(1-p,3);el.textContent=(t*e).toFixed(dec);
  p<1?requestAnimationFrame(st):el.textContent=t.toFixed(dec);})(t0);});}
function updateNotes(){notesBody.textContent=slides[cur].dataset.notes||'';notesN.textContent=(cur+1)+' / '+total;}
function go(n){n=Math.max(0,Math.min(total-1,n));if(n===cur&&slides[cur].classList.contains('active')){countUp(slides[cur]);return}
  const dir=n>cur?1:-1,mob=document.body.classList.contains('mobile');
  const out=slides[cur];out.classList.remove('active');
  if(!reduced&&!mob)out.style.transform='translateX('+(-dir*36)+'px)';
  cur=n;const s=slides[cur];
  if(!reduced&&!mob){s.style.transition='none';s.style.transform='translateX('+(dir*36)+'px)';void s.offsetWidth;s.style.transition='';}
  s.classList.add('active');s.style.transform='';if(mob)s.scrollTop=0;
  [...s.querySelectorAll('.reveal')].forEach((el,i)=>el.style.transitionDelay=(reduced?0:Math.min(i*52,620))+'ms');
  updateSeg();updateNotes();if(!reduced)countUp(s);location.hash=cur+1;}
function next(){go(cur+1)}function prev(){go(cur-1)}
addEventListener('keydown',e=>{const k=e.key.toLowerCase();
  if(e.key==='ArrowRight'||e.key==='PageDown'||e.key===' '){e.preventDefault();stopPlay();next()}
  else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();stopPlay();prev()}
  else if(e.key==='Home'){stopPlay();go(0)}else if(e.key==='End'){stopPlay();go(total-1)}
  else if(k==='t')cycleMode();else if(k==='f')toggleFs();else if(k==='o')toggleToc();else if(k==='p')togglePlay();else if(k==='n')toggleNotes();
  else if(e.key==='Escape'){document.querySelector('.toc').classList.remove('open');notes.classList.remove('open');}});
let wlock=false;
addEventListener('wheel',e=>{if(document.body.classList.contains('mobile')||wlock)return;
  const d=Math.abs(e.deltaY)>=Math.abs(e.deltaX)?e.deltaY:e.deltaX;if(Math.abs(d)<26)return;
  wlock=true;setTimeout(()=>wlock=false,720);stopPlay();d>0?next():prev();},{passive:true});
addEventListener('mouseover',e=>{const t=e.target.closest('[data-tip]');if(t){tip.textContent=t.dataset.tip;tip.classList.add('show');}
  const a=e.target.closest('.dn-arc');if(a){const w=a.closest('.donut-wrap');w.querySelector('.dn-c-pct').textContent=a.dataset.pct+'%';w.querySelector('.dn-c-lab').textContent=a.dataset.lab;}});
addEventListener('mousemove',e=>{if(tip.classList.contains('show')){tip.style.left=e.clientX+'px';tip.style.top=(e.clientY-16)+'px';}});
addEventListener('mouseout',e=>{if(e.target.closest('[data-tip]'))tip.classList.remove('show');});
function cycleMode(){mode=mode==='mix'?'dark':mode==='dark'?'light':'mix';localStorage.setItem('aecode-vc-mode',mode);
  applyTheme();document.querySelector('#mode-ico').textContent=mode==='mix'?'◐':mode==='dark'?'●':'○';}
function toggleFs(){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
function toggleToc(){document.querySelector('.toc').classList.toggle('open')}
function toggleNotes(){const o=notes.classList.toggle('open');document.querySelector('#btn-notes').classList.toggle('on',o);}
let timer=null;
function setPlay(p){const b=document.querySelector('#btn-play');b.classList.toggle('playing',p);b.querySelector('#play-ico').textContent=p?'❚❚':'▶';}
function togglePlay(){timer?stopPlay():(timer=setInterval(()=>{cur>=total-1?stopPlay():next()},15000),setPlay(true));}
function stopPlay(){if(timer){clearInterval(timer);timer=null;setPlay(false);}}
document.querySelector('.left').onclick=()=>{stopPlay();prev()};document.querySelector('.right').onclick=()=>{stopPlay();next()};
document.querySelector('#btn-prev').onclick=()=>{stopPlay();prev()};document.querySelector('#btn-next').onclick=()=>{stopPlay();next()};
document.querySelector('#btn-mode').onclick=cycleMode;document.querySelector('#btn-fs').onclick=toggleFs;
document.querySelector('#btn-toc').onclick=toggleToc;document.querySelector('#btn-play').onclick=togglePlay;
document.querySelector('#btn-notes').onclick=toggleNotes;document.querySelector('.toc-close').onclick=toggleToc;
document.querySelectorAll('.toc-item').forEach(b=>b.onclick=()=>{stopPlay();go(+b.dataset.go);toggleToc()});
let tx=0,ty=0;addEventListener('touchstart',e=>{tx=e.touches[0].clientX;ty=e.touches[0].clientY},{passive:true});
addEventListener('touchend',e=>{const dx=e.changedTouches[0].clientX-tx,dy=e.changedTouches[0].clientY-ty;
  if(Math.abs(dx)>55&&Math.abs(dx)>Math.abs(dy)*1.4){stopPlay();dx<0?next():prev()}});
let rt;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(fit,120)});
applyTheme();fit();go(Math.max(0,(parseInt(location.hash.slice(1))||1)-1));
document.querySelector('#mode-ico').textContent=mode==='mix'?'◐':mode==='dark'?'●':'○';
"""

SVG_DEFS = ('<svg width="0" height="0" style="position:absolute"><defs>'
            '<linearGradient id="mlgrad" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0%" stop-color="#17B14E" stop-opacity="0.42"/>'
            '<stop offset="100%" stop-color="#17B14E" stop-opacity="0"/>'
            '</linearGradient></defs></svg>')

HTML=f"""<!DOCTYPE html><html lang="es"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AECODE · Pitch Deck VC / Demo Day</title>
<meta name="description" content="AECODE — pitch de inversión: acelera la adopción tecnológica en construcción. Métricas, modelo B2B2C, escalabilidad y uso de fondos.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
{SVG_DEFS}
<div class="deck"><div class="stage">{slides_html}</div></div>
<div class="chrome"><div class="segbar" id="segbar"></div>
<div class="ctrl">
<button id="btn-toc" title="Índice (O)" aria-label="Índice">&#9776;</button>
<button id="btn-notes" title="Guion (N)" aria-label="Guion">&#9998;</button>
<button id="btn-play" title="Auto-play (P)" aria-label="Auto-play"><span id="play-ico">&#9654;</span></button>
<button id="btn-mode" title="Tema (T)" aria-label="Tema"><span id="mode-ico">&#9680;</span></button>
<button id="btn-prev" title="Anterior (←)" aria-label="Anterior">&#8249;</button>
<button id="btn-next" title="Siguiente (→)" aria-label="Siguiente">&#8250;</button>
<button id="btn-fs" title="Pantalla completa (F)" aria-label="Pantalla completa">&#9974;</button>
</div></div>
<div class="arrow-zone left"></div><div class="arrow-zone right"></div>
<div class="tip" id="tip"></div>
<div class="notes" id="notes"><div class="notes-h">Guion del orador <span id="notes-n"></span></div><p id="notes-body"></p></div>
<div class="toc"><button class="toc-close" aria-label="Cerrar">&#10005;</button>
<h3>Índice · {total} slides &nbsp;·&nbsp; {N_MAIN} pitch + {total-N_MAIN} backup</h3><div class="toc-grid">{toc_items}</div></div>
<script>{JS}</script></body></html>"""

out=pathlib.Path(__file__).parent/"index.html"
out.write_text(HTML,encoding="utf-8")
print(f"OK -> {out}")
print(f"   {total} slides ({N_MAIN} pitch + {total-N_MAIN} backup) · {len(HTML):,} bytes")
