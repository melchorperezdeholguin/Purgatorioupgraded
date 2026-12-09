import streamlit as st
from pathlib import Path
import random

st.set_page_config(
    page_title="Purgatorio · Ascenso Misterioso",
    page_icon="🕊️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ============================================================
#  RUTAS DE IMÁGENES (están en la raíz del repo)
# ============================================================
BASE_DIR = Path(__file__).parent

IMG = {
    "dante": BASE_DIR / "dante2.jpg",
    "virgilio": BASE_DIR / "virgilio2.jpg",
    "beatriz": BASE_DIR / "beatriz2.jpg",
    "fondo": BASE_DIR / "purgatorio2.jpg",
    "panorama": BASE_DIR / "panorama.jpg",
}

def mostrar_imagen(clave, width=None):
    ruta = IMG.get(clave)
    if ruta and ruta.exists():
        st.image(str(ruta), use_container_width=True if width is None else False, width=width)

# ============================================================
#  ESTILO · Dark Fantasy
# ============================================================
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&family=Cormorant+Garamond:ital,wght@0,400;0,600;1,400&display=swap');

.stApp {
    background: radial-gradient(ellipse at 30% 10%, #1a1028 0%, #0b0812 65%);
    color: #e8dcc8;
}
.block-container {
    max-width: 860px;
    padding-top: 1.3rem;
    padding-bottom: 4rem;
}
h1, h2, h3 {
    font-family: 'Cinzel', serif !important;
    color: #e8c97a !important;
    letter-spacing: 0.05em;
}
.vn-box {
    background: linear-gradient(160deg, #1e1628 0%, #14101c 100%);
    border: 1px solid #6b4e2e;
    border-radius: 10px;
    padding: 1.45rem 1.6rem;
    margin: 0.85rem 0;
    box-shadow: 0 0 30px rgba(0,0,0,0.5), inset 0 0 40px rgba(80,40,110,0.12);
}
.vn-box p {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 1.13rem;
    line-height: 1.7;
    color: #e8dcc8;
    margin: 0.4rem 0;
}
.narrator { color: #c9b89a !important; font-style: italic; }
.speaker  { color: #f0d78a !important; font-weight: 600; }
.latin {
    text-align: center;
    font-family: 'Cormorant Garamond', serif;
    font-style: italic;
    font-size: 1.2rem;
    color: #e0b95f;
    margin: 0.6rem 0 0.1rem 0;
}
.trad {
    text-align: center;
    font-size: 0.87rem;
    color: #a8906a;
}
div.stButton > button {
    font-family: 'Cinzel', serif;
    background: linear-gradient(180deg, #3a2a18, #241a0e);
    border: 1px solid #8a6a33;
    color: #f0d59a;
    border-radius: 6px;
    padding: 0.62rem 1rem;
}
div.stButton > button:hover {
    border-color: #e0b95f;
    box-shadow: 0 0 14px rgba(224,185,95,0.3);
    color: #fff3d0;
}
.atributo {
    font-family: 'Cinzel', serif;
    color: #c9a860;
    letter-spacing: 0.1em;
    font-size: 0.83rem;
}
.cifra {
    font-family: 'Cinzel', serif;
    color: #f0d59a;
}
.marcas {
    text-align: center;
    font-family: 'Cinzel', serif;
    font-size: 1.28rem;
    letter-spacing: 0.42em;
    margin: 0.3rem 0 0.1rem 0;
}
.marca-p { color: #e0b95f; text-shadow: 0 0 8px rgba(224,185,95,0.5); }
.marca-borrada { color: #3a2f1c; }
.marcas-leyenda {
    text-align: center;
    color: #a08a63;
    letter-spacing: 0.14em;
    font-size: 0.71rem;
    font-family: 'Cinzel', serif;
}
.racha {
    text-align: center;
    color: #f0d59a;
    font-family: 'Cinzel', serif;
    letter-spacing: 0.16em;
    font-size: 0.76rem;
    margin: 0.2rem 0;
}
#MainMenu, footer, header { visibility: hidden; }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# ============================================================
#  CONFIGURACIÓN
# ============================================================
PURIFICACION_ACIERTO = 14
BONO_RACHA = 4
ESPERANZA_ACIERTO = 6
ESPERANZA_FALLO = 28
SUFRAGIO_ESPERANZA = 18
PURIFICACION_PARA_REGRESAR = 55

# ============================================================
#  PERSONAJES
# ============================================================
PERSONAJES = {
    "dante": {
        "nombre": "Dante Alighieri",
        "titulo": "El Peregrino",
        "pur": 0,
        "esp": 100,
        "intro": "Eres Dante. Has visto el Infierno y ahora el monte de la purificación se alza ante ti. Tu corazón aún tiembla, pero el deseo de la verdad arde más fuerte."
    },
    "virgilio": {
        "nombre": "Virgilio",
        "titulo": "El Guía",
        "pur": 12,
        "esp": 92,
        "intro": "Eres Virgilio, el sabio que guía a las almas. Conoces el camino, pero incluso tú debes demostrar que comprendes la misericordia que limpia."
    },
    "beatriz": {
        "nombre": "Beatriz",
        "titulo": "La Luz",
        "pur": 8,
        "esp": 110,
        "intro": "Eres Beatriz. Tu presencia ya es gracia. Aun así, el monte exige que toda alma —incluso la más amada— comprenda el fuego que purifica."
    }
}

# ============================================================
#  LAS SIETE TERRAZAS
# ============================================================
TERRAZAS = [
    {
        "titulo": "I · Primera terraza: la Soberbia",
        "virtud": "Humildad",
        "escena": "Las almas avanzan encorvadas bajo enormes piedras. En el suelo hay relieves de humildad.",
        "virgilio": "«Aquí se doblega el que alzó la frente contra el cielo. Responde, peregrino.»",
        "latin": "Beati pauperes spiritu",
        "trad": "Bienaventurados los pobres de espíritu",
        "pregunta": "¿Qué es la humildad cristiana, la virtud que sana la soberbia?",
        "opciones": [
            "Despreciarse a uno mismo y negar los propios dones.",
            "Reconocer la verdad sobre uno mismo: todo bien que tenemos es don de Dios.",
            "Esconder los talentos para no llamar la atención.",
            "Pensar que los demás valen más que uno en todo."
        ],
        "correcta": 1,
        "exito": "Virgilio asiente: «Quien se sabe deudor de todo puede recibirlo todo.»",
        "explicacion": "La soberbia es el amor desordenado de la propia excelencia. La humildad es vivir en la verdad: todo lo bueno es don de Dios (cf. 1 Cor 4,7; St 4,6).",
        "encuentro": {
            "texto": "Un alma encorvada te detiene: «Déjame pasar primero. En vida fui un hombre grande y no sé esperar.»",
            "opciones": [
                {"label": "Cederle el paso con humildad", "pur": -6, "esp": 9, "caridad": True,
                 "resultado": "Te haces a un lado. El alma te mira con gratitud y tu pecho se aligera.",
                 "reflexion": "Quien se humilla será ensalzado (Lc 14,11)."},
                {"label": "Pasar tú primero: el tiempo corre", "pur": 5, "esp": -8, "caridad": False,
                 "resultado": "Avanzas deprisa, pero llevas el eco de la piedra que no cargaste.",
                 "reflexion": "La humildad ama el último lugar."}
            ]
        }
    },
    {
        "titulo": "II · Segunda terraza: la Envidia",
        "virtud": "Caridad fraterna",
        "escena": "Las almas tienen los ojos cosidos con alambre. Quien miró con tristeza el bien ajeno, ahora no mira.",
        "virgilio": "«Estas almas envidiaron la luz de otros. Aquí aprenden a amarla sin poseerla.»",
        "latin": "Beati misericordes",
        "trad": "Bienaventurados los misericordiosos",
        "pregunta": "¿Qué es la envidia según el Catecismo?",
        "opciones": [
            "Admirar el bien ajeno y desear imitarlo con alegría.",
            "Alegrarse del mal que sufre el prójimo.",
            "La tristeza ante el bien del prójimo y el deseo desordenado de adquirirlo.",
            "El deseo legítimo de mejorar la propia vida."
        ],
        "correcta": 2,
        "exito": "«Bien dicho. Quien ama se alegra con el que se alegra.»",
        "explicacion": "La envidia es la tristeza ante el bien del prójimo (CIC 2539). Se combate con la benevolencia y la humildad.",
        "encuentro": {
            "texto": "Un alma ciega te toma del brazo: «Cuéntame cómo va el mundo. ¿A quién le sonríe la fortuna?»",
            "opciones": [
                {"label": "Hablarle con verdad y alegría del bien de otros", "pur": -5, "esp": 10, "caridad": True,
                 "resultado": "Le cuentas lo bueno que ha ocurrido a otros. El alma sonríe por primera vez.",
                 "reflexion": "La caridad no tiene envidia (1 Cor 13,4)."},
                {"label": "Seguir de largo, rezando en silencio", "pur": 4, "esp": -4, "caridad": False,
                 "resultado": "Rezas mientras caminas. No ganas su sonrisa, pero ganas tiempo.",
                 "reflexion": "Orar es bueno; acompañar es aún mejor."}
            ]
        }
    },
    {
        "titulo": "III · Tercera terraza: la Ira",
        "virtud": "Mansedumbre",
        "escena": "Un humo espeso y negro ciega a las almas iracundas que ruegan juntas al Cordero de Dios.",
        "virgilio": "«El humo ciega, pero la paz es luz. Mantente cerca de mí.»",
        "latin": "Beati pacifici",
        "trad": "Bienaventurados los pacíficos",
        "pregunta": "¿Qué enseña la Iglesia sobre la ira y la venganza?",
        "opciones": [
            "Toda indignación ante la injusticia es pecado mortal.",
            "La venganza es lícita cuando el daño fue grande.",
            "Desear la venganza para mal de otro es ilícito; es loable pedir reparación que corrija el vicio.",
            "La ira nunca es pecado porque la Escritura habla de la ira de Dios."
        ],
        "correcta": 2,
        "exito": "El humo se abre un instante. «Justicia sin odio: así se ama de verdad.»",
        "explicacion": "Desear la venganza para mal del otro es ilícito. Imponer reparación para corregir es loable (CIC 2302).",
        "encuentro": None
    },
    {
        "titulo": "IV · Cuarta terraza: la Pereza (Acedia)",
        "virtud": "Fervor",
        "escena": "Las almas perezosas corren sin descanso gritando ejemplos de fervor.",
        "virgilio": "«El amor es la semilla de toda virtud y también de todo pecado. Esta terraza cura el amor flojo.»",
        "latin": "Beati qui lugent",
        "trad": "Bienaventurados los que lloran",
        "pregunta": "¿Qué es la acedia, la pereza espiritual?",
        "opciones": [
            "El descanso necesario del cuerpo que Dios aprueba.",
            "La desgana espiritual nacida de relajar la vigilancia del corazón.",
            "El profundo pesar por los propios pecados.",
            "El cansancio de quien trabaja demasiado por Dios."
        ],
        "correcta": 1,
        "exito": "«Quien vigila su corazón no se duerme en el camino.»",
        "explicacion": "La acedia es una forma de depresión espiritual debida a la relajación de la ascesis (CIC 2733).",
        "encuentro": {
            "texto": "Un alma jadeante se detiene: «No puedo seguir. Ve tú; yo me quedo aquí.»",
            "opciones": [
                {"label": "Animarla y correr junto a ella un trecho", "pur": -7, "esp": 11, "caridad": True,
                 "resultado": "Corres a su lado hasta que recobra el aliento. Tu propio paso se vuelve más ligero.",
                 "reflexion": "El fervor se contagia (Heb 10,24)."},
                {"label": "Seguir tu ritmo", "pur": 5, "esp": -5, "caridad": False,
                 "resultado": "Sigues subiendo. Oyes sus pasos detenerse tras de ti.",
                 "reflexion": "Nadie sube del todo solo."}
            ]
        }
    },
    {
        "titulo": "V · Quinta terraza: la Avaricia",
        "virtud": "Desprendimiento",
        "escena": "Las almas yacen boca abajo, pegadas al polvo.",
        "virgilio": "«Lloran su apego al oro. La tierra que amaron les pesa.»",
        "latin": "Beati qui sitiunt iustitiam",
        "trad": "Bienaventurados los que tienen sed de justicia",
        "pregunta": "¿Es pecado tener bienes materiales?",
        "opciones": [
            "Poseer cualquier riqueza ya es pecado mortal.",
            "Los bienes no son malos en sí; el pecado es el apego desordenado que aparta el corazón de Dios.",
            "La riqueza es siempre señal de la bendición de Dios.",
            "Dios no se ocupa de los bienes materiales."
        ],
        "correcta": 1,
        "exito": "«El oro es un siervo excelente y un amo cruel.»",
        "explicacion": "Los bienes son buenos. El mal está en el apego desordenado (CIC 2536; Mt 6,24).",
        "encuentro": None
    },
    {
        "titulo": "VI · Sexta terraza: la Gula",
        "virtud": "Templanza",
        "escena": "Las almas pasan flacas junto a un árbol cargado de frutos que no pueden alcanzar.",
        "virgilio": "«Hambre y sed sin saciar: así se cura el exceso.»",
        "latin": "Beati qui esuriunt iustitiam",
        "trad": "Bienaventurados los que tienen hambre de justicia",
        "pregunta": "¿Qué enseña la templanza sobre la comida y la bebida?",
        "opciones": [
            "Privarse de toda comida buena, pues el placer es malo.",
            "Comer y beber sin límite porque todo lo creado es bueno.",
            "Usar con moderación y agradecimiento los bienes de la creación.",
            "Solo prohíbe emborracharse; comer en exceso no es pecado."
        ],
        "correcta": 2,
        "exito": "«Gozar con medida es alabar al Creador.»",
        "explicacion": "La comida y la bebida son dones. El pecado es el apetito desordenado (CIC 1809).",
        "encuentro": None
    },
    {
        "titulo": "VII · Séptima terraza: la Lujuria",
        "virtud": "Castidad",
        "escena": "Un muro de llamas cierra el camino. Las almas lo atraviesan cantando.",
        "virgilio": "«Entre tú y la cumbre solo queda este fuego. El último examen.»",
        "latin": "Beati mundo corde",
        "trad": "Bienaventurados los limpios de corazón",
        "pregunta": "¿Qué es la lujuria y qué virtud la sana?",
        "opciones": [
            "La atracción natural entre hombre y mujer, mala en sí misma.",
            "El deseo o goce desordenado del placer sexual; se sana con la castidad.",
            "El amor conyugal entre los esposos, que la Iglesia condena.",
            "Solo las obras externas; los deseos del corazón no cuentan."
        ],
        "correcta": 1,
        "exito": "«Un corazón limpio ve a Dios. Atraviesa el fuego.»",
        "explicacion": "La lujuria es el deseo desordenado del placer venéreo (CIC 2351). La castidad integra la sexualidad en la persona (CIC 2337).",
        "encuentro": {
            "texto": "El fuego ruge. Tu cuerpo tiembla. Virgilio te mira en silencio.",
            "opciones": [
                {"label": "Cruzar el muro de inmediato, confiando", "pur": 7, "esp": -6, "caridad": False,
                 "resultado": "Das el paso. El fuego no te consume, pero el miedo te quema primero.",
                 "reflexion": "La confianza no suprime el miedo: lo atraviesa."},
                {"label": "Detenerte a rezar un instante antes de cruzar", "pur": -4, "esp": 10, "caridad": False,
                 "resultado": "Rezas. Tu miedo se vuelve más pequeño que el fuego.",
                 "reflexion": "La oración fortalece al que va a afrontar una prueba (Mt 26,41)."}
            ]
        }
    }
]

# ============================================================
#  ESTADO
# ============================================================
DEFAULTS = {
    "pantalla": "inicio",
    "personaje": None,
    "purificacion": 0,
    "esperanza": 100,
    "indice": 0,
    "fase": "pregunta",
    "resultado": None,
    "enc_resultado": None,
    "aciertos": 0,
    "racha": 0,
    "caridad": 0,
    "sufragio_usado": False,
    "historial": [],
    "run": 0
}

for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

def clamp(v, lo, hi):
    return max(lo, min(hi, v))

def signo(n):
    return f"+{n}" if n >= 0 else f"−{abs(n)}"

def reiniciar():
    run = st.session_state.run + 1
    for k, v in DEFAULTS.items():
        st.session_state[k] = v
    st.session_state.run = run
    st.session_state.historial = []

# ============================================================
#  COMPONENTES
# ============================================================
def barra():
    s = st.session_state
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("<div class='atributo'>🕊️ PURIFICACIÓN</div>", unsafe_allow_html=True)
        st.progress(clamp(s.purificacion, 0, 100) / 100)
        st.markdown(f"<div class='cifra'>{s.purificacion} / 100</div>", unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='atributo'>🌅 ESPERANZA</div>", unsafe_allow_html=True)
        st.progress(clamp(s.esperanza, 0, 100) / 100)
        st.markdown(f"<div class='cifra'>{s.esperanza} / 100</div>", unsafe_allow_html=True)

    restantes = 7 - s.aciertos
    letras = "".join(
        f"<span class='marca-p'>P</span>" if i < restantes else "<span class='marca-borrada'>P</span>"
        for i in range(7)
    )
    st.markdown(f"<div class='marcas'>{letras}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='marcas-leyenda'>MARCAS P · {restantes} DE 7</div>", unsafe_allow_html=True)

    if s.racha >= 2:
        st.markdown(f"<div class='racha'>🔥 RACHA ×{s.racha} · +{BONO_RACHA} PURIFICACIÓN</div>", unsafe_allow_html=True)

    estado = "YA OFRECIDO" if s.sufragio_usado else "DISPONIBLE"
    st.markdown(f"<div class='racha'>🙏 SUFRAGIO {estado}</div>", unsafe_allow_html=True)

def boton(label, key=None, primario=False):
    return st.button(label, key=key, use_container_width=True, type="primary" if primario else "secondary")

def panel_sufragio():
    s = st.session_state
    if s.sufragio_usado or s.esperanza >= 100:
        return
    if boton(f"🙏 Rezar por un alma ({signo(SUFRAGIO_ESPERANZA)} Esperanza · una vez)", key=f"suf_{s.run}"):
        s.esperanza = clamp(s.esperanza + SUFRAGIO_ESPERANZA, 0, 100)
        s.sufragio_usado = True
        s.historial.append({"tipo": "sufragio", "txt": "Rezaste por un alma del monte"})
        st.rerun()

# ============================================================
#  PANTALLAS
# ============================================================
def pantalla_inicio():
    st.markdown("<h1 style='text-align:center; margin-bottom:0.15rem;'>PURGATORIO</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; color:#a8906a; letter-spacing:0.2em; font-size:0.93rem;'>ASCENSO MISTERIOSO · CATEQUESIS VIVA</p>", unsafe_allow_html=True)

    # Imagen de fondo del monte
    mostrar_imagen("fondo")

    st.markdown("""
    <div class="vn-box">
        <p class="narrator">Has dejado atrás el Infierno. El monte de la purificación se alza envuelto en niebla púrpura y fuego suave.</p>
        <p class="narrator">Aquí las almas no están condenadas. Están siendo limpiadas.</p>
        <p class="narrator">Elige quién serás en este camino.</p>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(3)
    for i, (key, p) in enumerate(PERSONAJES.items()):
        with cols[i]:
            mostrar_imagen(key)
            st.markdown(f"### {p['nombre']}")
            st.caption(p["titulo"])
            if boton("Elegir", key=f"sel_{key}"):
                st.session_state.personaje = key
                st.session_state.purificacion = p["pur"]
                st.session_state.esperanza = p["esp"]
                st.session_state.pantalla = "intro"
                st.rerun()

def pantalla_intro():
    p = PERSONAJES[st.session_state.personaje]
    key = st.session_state.personaje

    mostrar_imagen(key)

    st.markdown(f"<h2 style='text-align:center;'>{p['nombre']}</h2>", unsafe_allow_html=True)
    st.markdown(f"""
    <div class="vn-box">
        <p class="narrator">{p['intro']}</p>
        <p class="speaker">Virgilio:</p>
        <p>«Siete marcas P tienes en la frente. Cada verdad que defiendas borrará una. Falla, y la niebla te retendrá.»</p>
    </div>
    """, unsafe_allow_html=True)

    if boton("⚔  Comenzar la ascensión", primario=True):
        st.session_state.pantalla = "ascension"
        st.session_state.fase = "encuentro" if TERRAZAS[0].get("encuentro") else "pregunta"
        st.rerun()

def pantalla_ascension():
    s = st.session_state
    idx = s.indice
    if idx >= len(TERRAZAS):
        s.pantalla = "juicio"
        st.rerun()

    t = TERRAZAS[idx]
    barra()

    st.markdown(f"<p style='text-align:center; letter-spacing:0.18em; color:#a08a63; font-size:0.8rem;'>TERRAZA {idx+1} DE 7</p>", unsafe_allow_html=True)

    # ---------- ENCUENTRO ----------
    if s.fase == "encuentro" and t.get("encuentro"):
        enc = t["encuentro"]
        st.markdown(f"""
        <div class="vn-box">
            <p class="speaker">✦ Un alma te detiene</p>
            <p>{enc['texto']}</p>
            <p class="narrator">Decide. No hay respuesta única, pero cada camino tiene su costo.</p>
        </div>
        """, unsafe_allow_html=True)

        for i, op in enumerate(enc["opciones"]):
            if boton(f"{op['label']}   ({signo(op['pur'])} Pur · {signo(op['esp'])} Esp)", key=f"enc_{s.run}_{idx}_{i}"):
                s.purificacion = clamp(s.purificacion + op["pur"], 0, 100)
                s.esperanza = clamp(s.esperanza + op["esp"], 1, 100)
                if op.get("caridad"):
                    s.caridad += 1
                s.historial.append({"tipo": "decision", "txt": op["label"]})
                s.enc_resultado = op
                s.fase = "encuentro_res"
                st.rerun()

    elif s.fase == "encuentro_res":
        op = s.enc_resultado
        st.markdown(f"""
        <div class="vn-box">
            <p class="speaker">✦ Tu decisión</p>
            <p>{op['resultado']}</p>
            <p class="narrator">{op['reflexion']}</p>
            <p style="text-align:right; color:#b89a6a;">{signo(op['pur'])} Purificación · {signo(op['esp'])} Esperanza</p>
        </div>
        """, unsafe_allow_html=True)
        if boton("➜ Continuar", primario=True, key=f"cont_enc_{s.run}_{idx}"):
            s.fase = "pregunta"
            s.enc_resultado = None
            st.rerun()

    # ---------- PREGUNTA ----------
    elif s.fase == "pregunta":
        st.markdown(f"""
        <div class="vn-box">
            <p class="speaker">{t['titulo']}</p>
            <p class="narrator">{t['escena']}</p>
            <p style="font-size:0.84rem; color:#b89a6a; letter-spacing:0.1em;">VIRTUD QUE SANA: {t['virtud'].upper()}</p>
            <p class="speaker">Virgilio:</p>
            <p>{t['virgilio']}</p>
            <p style="margin-top:0.7rem;">{t['pregunta']}</p>
        </div>
        """, unsafe_allow_html=True)

        for i, op in enumerate(t["opciones"]):
            if boton(f"{'ABCD'[i]})  {op}", key=f"op_{s.run}_{idx}_{i}"):
                if i == t["correcta"]:
                    s.racha += 1
                    bono = BONO_RACHA if s.racha >= 2 else 0
                    s.purificacion = clamp(s.purificacion + PURIFICACION_ACIERTO + bono, 0, 100)
                    s.esperanza = clamp(s.esperanza + ESPERANZA_ACIERTO, 0, 100)
                    s.aciertos += 1
                    s.resultado = {
                        "tipo": "acierto",
                        "texto": t["exito"],
                        "explicacion": t["explicacion"],
                        "latin": t["latin"],
                        "trad": t["trad"],
                        "bono": bono
                    }
                    s.historial.append({"tipo": "pregunta", "txt": t["titulo"], "ok": True})
                else:
                    s.racha = 0
                    s.esperanza = clamp(s.esperanza - ESPERANZA_FALLO, 0, 100)
                    s.resultado = {
                        "tipo": "fallo",
                        "elegido": op,
                        "correcta": t["opciones"][t["correcta"]],
                        "explicacion": t["explicacion"]
                    }
                    s.historial.append({"tipo": "pregunta", "txt": t["titulo"], "ok": False})
                s.fase = "resultado"
                st.rerun()

    # ---------- RESULTADO ----------
    else:
        r = s.resultado
        if r["tipo"] == "acierto":
            extra = f" · Racha ×{s.racha} (+{r['bono']})" if r.get("bono") else ""
            st.markdown(f"""
            <div class="vn-box" style="border-color:#4a7a5a;">
                <p class="speaker">✦ La luz te toca</p>
                <p>{r['texto']}</p>
                <p class="narrator">Un ángel roza tu frente con el ala. Una P se borra.</p>
                <div class="latin">{r['latin']}</div>
                <div class="trad">{r['trad']}</div>
                <p class="narrator">{r['explicacion']}</p>
                <p style="text-align:right; color:#b89a6a;">+{PURIFICACION_ACIERTO + r.get('bono',0)} Purificación · +{ESPERANZA_ACIERTO} Esperanza{extra}</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="vn-box" style="border-color:#7a3a4a;">
                <p class="speaker">✖ La sombra se espesa</p>
                <p>Elegiste: <em>{r['elegido']}</em></p>
                <p>La respuesta correcta era: <strong>{r['correcta']}</strong></p>
                <p class="narrator">{r['explicacion']}</p>
                <p class="narrator">La P sigue marcada en tu frente.</p>
                <p style="text-align:right; color:#b89a6a;">−{ESPERANZA_FALLO} Esperanza</p>
            </div>
            """, unsafe_allow_html=True)

        panel_sufragio()

        label = "✦  Recibir el juicio de las estrellas" if (s.esperanza <= 0 or idx + 1 >= 7) else "➜ Subir a la siguiente terraza"
        if boton(label, primario=True, key=f"sig_{s.run}_{idx}"):
            s.indice += 1
            s.resultado = None
            if s.esperanza <= 0 or s.indice >= 7:
                s.pantalla = "juicio"
            else:
                next_t = TERRAZAS[s.indice]
                s.fase = "encuentro" if next_t.get("encuentro") else "pregunta"
            st.rerun()

def pantalla_juicio():
    s = st.session_state
    barra()

    # Imagen final
    mostrar_imagen("panorama")

    pur = s.purificacion
    esp = s.esperanza
    aciertos = s.aciertos
    caridad = s.caridad

    epilogo = ""
    if caridad >= 2:
        epilogo = " Las almas a las que ayudaste rezan ahora por ti."

    if esp <= 0:
        titulo = "Te quedas en el monte"
        mensaje = ("La esperanza se apagó. Virgilio baja la mirada: «No esta vez. "
                   "Te quedarás aquí, purificándote, hasta que tu alma esté lista. "
                   "Recuerda: nadie se pierde en este monte.»")
    elif aciertos == 7:
        titulo = "Liberado con gloria"
        mensaje = ("Las siete marcas se han borrado. Las estrellas descienden. "
                   "Beatriz te espera. Virgilio, con voz quebrada: «Has comprendido "
                   "la misericordia que limpia. Vuelve al mundo de los vivos y cuéntalo.»" + epilogo)
    elif pur >= PURIFICACION_PARA_REGRESAR:
        titulo = "Puedes regresar"
        mensaje = ("Has alcanzado la pureza suficiente. El velo se rasga. "
                   "Puedes volver al mundo de los vivos, aunque aún quede camino por recorrer." + epilogo)
    else:
        titulo = "Aún no"
        mensaje = ("La cumbre está lejos. Virgilio suspira: «Tu purificación es incompleta. "
                   "Debes volver a meditar las verdades del catecismo.»" + epilogo)

    st.markdown(f"""
    <div class="vn-box">
        <h3 style="text-align:center;">{titulo}</h3>
        <p style="text-align:center; font-size:1.1rem; line-height:1.65;">{mensaje}</p>
    </div>
    """, unsafe_allow_html=True)

    if s.historial:
        filas = ""
        for h in s.historial:
            if h["tipo"] == "pregunta":
                color = "#9fe0a0" if h["ok"] else "#e88a7a"
                signo = "✔" if h["ok"] else "✘"
            elif h["tipo"] == "decision":
                color, signo = "#c9a8e0", "✦"
            else:
                color, signo = "#e0b95f", "🙏"
            filas += f"<p style='color:{color}; margin:0.16rem 0;'>{signo} &nbsp;{h['txt']}</p>"
        st.markdown(f"""
        <div class="vn-box">
            <p style="text-align:center; letter-spacing:0.14em;">ACTAS DEL ASCENSO</p>
            {filas}
        </div>
        """, unsafe_allow_html=True)

    if boton("↻ Volver a intentar la ascensión", primario=True):
        reiniciar()
        st.rerun()

# ============================================================
#  ENRUTADOR
# ============================================================
if st.session_state.pantalla == "inicio":
    pantalla_inicio()
elif st.session_state.pantalla == "intro":
    pantalla_intro()
elif st.session_state.pantalla == "ascension":
    pantalla_ascension()
else:
    pantalla_juicio()