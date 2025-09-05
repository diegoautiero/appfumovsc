import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Risparmia con le Sigarette", page_icon="🚭", layout="centered")
st.title("🚭 Risparmia con le Sigarette")

st.markdown("""
Questa app ti aiuta a tenere traccia dei pacchetti di sigarette acquistati, calcolare i soldi risparmiati e impostare obiettivi di acquisto (come prodotti Amazon)!
""")

# --- Session State ---
if 'pacchetti' not in st.session_state:
    st.session_state['pacchetti'] = []
if 'obiettivi' not in st.session_state:
    st.session_state['obiettivi'] = []
if 'prezzo_pacchetto' not in st.session_state:
    st.session_state['prezzo_pacchetto'] = 5.0  # prezzo medio

# --- Imposta prezzo pacchetto ---
st.sidebar.header("Impostazioni")
st.session_state['prezzo_pacchetto'] = st.sidebar.number_input(
    "Prezzo di un pacchetto (€)", min_value=1.0, max_value=20.0, value=st.session_state['prezzo_pacchetto'], step=0.1)

# --- Aggiungi pacchetto ---
st.subheader("Aggiungi pacchetto acquistato")
data = st.date_input("Data", value=datetime.today())
if st.button("Aggiungi pacchetto"):
    st.session_state['pacchetti'].append({'data': data})
    st.success(f"Pacchetto aggiunto per il {data}")

# --- Visualizza pacchetti ---
st.subheader("Storico pacchetti acquistati")
if st.session_state['pacchetti']:
    st.table(st.session_state['pacchetti'])
else:
    st.info("Nessun pacchetto registrato.")

# --- Calcolo risparmio ---
st.subheader("Risparmio totale")
num_pacchetti = len(st.session_state['pacchetti'])
spesa = num_pacchetti * st.session_state['prezzo_pacchetto']
risparmio = st.session_state['prezzo_pacchetto'] * max(0, (30 - num_pacchetti))  # esempio: obiettivo 30 pacchetti al mese
st.metric("Pacchetti acquistati", num_pacchetti)
st.metric("Soldi spesi (€)", f"{spesa:.2f}")

# --- Obiettivi Amazon ---
st.subheader("Obiettivi di acquisto (Amazon)")
prodotto = st.text_input("Nome prodotto")
costo = st.number_input("Costo prodotto (€)", min_value=1.0, max_value=10000.0, step=0.1)
link = st.text_input("Link Amazon")
if st.button("Aggiungi obiettivo"):
    st.session_state['obiettivi'].append({'prodotto': prodotto, 'costo': costo, 'link': link})
    st.success(f"Obiettivo '{prodotto}' aggiunto!")

if st.session_state['obiettivi']:
    for obj in st.session_state['obiettivi']:
        st.markdown(f"**{obj['prodotto']}** - {obj['costo']} €  ")
        if obj['link']:
            st.markdown(f"[Vedi su Amazon]({obj['link']})")
        if spesa < obj['costo']:
            st.info(f"Risparmia ancora {obj['costo'] - spesa:.2f} € per acquistare questo prodotto!")
        else:
            st.success("Hai risparmiato abbastanza per acquistare questo prodotto!")
else:
    st.info("Nessun obiettivo impostato.")

st.markdown("---")
st.caption("App realizzata con ❤️ da GitHub Copilot")
