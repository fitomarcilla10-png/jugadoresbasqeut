"""Mi Cancha: aplicación exclusivamente para jugadores. Sin contenidos del entrenador."""
from pathlib import Path
from urllib.parse import urlencode, urlsplit, urlunsplit
import io
import json
import zipfile
import qrcode
import streamlit as st

ROOT = Path(__file__).resolve().parent
STAGES = ("U11", "U13", "U15", "U17", "Mayores")
MODES = ("temporada", "vacaciones")
EQUIPMENT = ("con_aro", "sin_aro")
st.set_page_config(page_title="Mi Cancha · Jugadores", page_icon="🏀", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""<style>
[data-testid="stAppViewContainer"]{background:#f6f8fa}
.block-container{padding-top:3.3rem;padding-bottom:1.3rem;max-width:1440px;padding-left:clamp(12px,3vw,38px);padding-right:clamp(12px,3vw,38px)}
[data-testid="stHeader"]{background:#f6f8fae8}
[data-testid="stRadio"]{margin-bottom:0}
[data-testid="stRadio"]>div[role="radiogroup"]{gap:8px;flex-wrap:wrap}
[data-testid="stRadio"] label[data-baseweb="radio"]{background:white;border:1px solid #dbe5eb;border-radius:10px;padding:6px 13px;margin:0;min-height:40px}
[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked){background:#e8f4ef;border-color:#87bcae}
[data-testid="stRadio"] label[data-baseweb="radio"] p{font-size:13px;color:#244652}
[data-testid="stDownloadButton"] button{border-radius:10px;min-height:44px}
[data-testid="stMainBlockContainer"]>div{gap:12px}
[data-testid="stIFrame"]{width:100%;border:0}
@media(max-width:640px){.block-container{padding:3rem 10px 1rem}[data-testid="stRadio"]>div[role="radiogroup"]{gap:5px}[data-testid="stRadio"] label[data-baseweb="radio"]{padding:5px 7px;min-height:38px}[data-testid="stRadio"] label[data-baseweb="radio"] p{font-size:11px}}
</style>""", unsafe_allow_html=True)


def choice(key, allowed, default):
    value = st.query_params.get(key, default)
    return value if value in allowed else default


def initial_route():
    if not any(key in st.query_params for key in ("programa", "categoria", "etapa", "perfil", "momento", "material", "panel")):
        return ""
    program = choice("programa", ("formacion", "alto_rendimiento", "planilla", "ejercicios", "videos"), "formacion")
    fallback = "Mayores" if st.query_params.get("perfil") == "mayores" else "U17" if program == "alto_rendimiento" else "U11"
    stage = choice("etapa", STAGES, choice("categoria", STAGES, fallback))
    mode = choice("momento", MODES, "temporada")
    equipment = choice("material", EQUIPMENT, "con_aro")
    panel = "sheet" if program == "planilla" else "stats" if st.query_params.get("panel") == "porcentajes" else "training"
    return "~".join((program, stage, mode, equipment, panel))


def valid_base(raw):
    u = urlsplit(raw.strip())
    host = (u.hostname or "").lower()
    if (u.scheme != "https" or not host or u.username or u.password or u.query or u.fragment
            or host in {"localhost", "127.0.0.1", "drive.google.com", "docs.google.com"}
            or host.endswith(".e2b.app") or host.endswith("example.com") or "TU-APP" in raw.upper()):
        raise ValueError("Usá la URL HTTPS real publicada de esta app, sin parámetros ni fragmentos. No sirve un enlace de GitHub al código ni la vista temporal de Arena.")
    return urlunsplit((u.scheme, u.netloc, u.path or "/", "", ""))


def qr_png(url):
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=9, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    data = io.BytesIO()
    qr.make_image(fill_color="black", back_color="white").save(data, format="PNG")
    return data.getvalue()


page = st.radio("Abrir", ("Mi entrenamiento", "Recursos", "Compartir / QR"), key="players_page", horizontal=True, label_visibility="collapsed")

if page == "Mi entrenamiento":
    text = (ROOT / "assets/jugadores.html").read_text(encoding="utf-8")
    text = text.replace('const INITIAL_ROUTE="";', 'const INITIAL_ROUTE=' + json.dumps(initial_route()) + ';')
    st.iframe(text, height="content", alt="Mi Cancha: formación, alto rendimiento y porcentajes personales")
    st.caption("Guardado local en este navegador · Exportá JSON para respaldar tus tiros · Recursos: app sin conexión, PDF y Excel.")
elif page == "Recursos":
    st.title("Recursos para jugadores")
    st.download_button("Descargar app completa para usar sin internet (HTML)", (ROOT / "assets/jugadores.html").read_bytes(), file_name="Mi_Cancha_Solo_Jugadores.html", mime="text/html")
    labels = {
        "Planilla_de_cancha_y_rutinas.pdf": "Nueva planilla numerada + rutinas por etapa · PDF",
        "Planilla_de_cancha_registro.xlsx": "Nueva planilla numerada con cálculos · Excel",
        "Lanzamiento_y_seguimiento.xlsx": "Planilla de lanzamiento y porcentajes · Excel",
        "Guia_lanzamiento_y_registro.pdf": "Guía para registrar y respaldar lanzamientos · PDF",
        "Biblioteca_individual.pdf": "Biblioteca individual por categoría · PDF",
    }
    for file, label in labels.items():
        path = ROOT / "recursos" / file
        st.download_button(label, path.read_bytes(), file_name=file, key=file)
    st.warning("La planilla está vacía. Una vez completada no la subas al repositorio público. Descargar otra copia o usar otro dominio no traslada tus registros: exportá JSON en origen e importalo en destino.")
else:
    st.title("Compartir Mi Cancha")
    st.write("Los enlaces comparten un recorrido, nunca los registros personales. Generá QR solo después de publicar y probar la dirección real.")
    base = st.text_input("URL real de tu app Streamlit", value="https://jugadoresbasqeutlaescuelita.streamlit.app/", placeholder="Pegá la URL HTTPS publicada")
    stage = st.selectbox("Etapa", STAGES)
    available = ("Formación",) if stage in ("U11", "U13") else ("Alto rendimiento",) if stage == "Mayores" else ("Formación", "Alto rendimiento")
    program_label = st.selectbox("Programa", available + ("Ejercicios por técnica", "Videos", "Planilla de cancha"))
    mode = st.selectbox("Momento", MODES, format_func=str.capitalize)
    equipment = st.selectbox("Material", EQUIPMENT, format_func=lambda value: "Con aro" if value == "con_aro" else "Sin aro / poco material")
    if base:
        try:
            valid = valid_base(base)
        except ValueError as error:
            st.error(str(error))
        else:
            params = {"programa": {"Formación": "formacion", "Alto rendimiento": "alto_rendimiento", "Ejercicios por técnica": "ejercicios", "Videos": "videos", "Planilla de cancha": "planilla"}[program_label], "etapa": stage, "momento": mode, "material": equipment}
            url = valid + "?" + urlencode(params)
            st.image(qr_png(url), width=250)
            st.code(url, language=None)
            st.link_button("Probar recorrido", url)
            st.download_button("Descargar QR del recorrido (PNG)", qr_png(url), file_name="Mi_Cancha_QR.png", mime="image/png")
            st.caption("Este generador crea destinos para la versión Streamlit. Para la web instalable, usá su botón Copiar enlace del recorrido y un QR de ese enlace. Probá siempre en otro teléfono antes de imprimir.")
