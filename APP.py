import streamlit as st
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np
from tensorflow.keras.preprocessing.image import img_to_array
from Vector_store_Create_response import create_response


# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Plant Disease AI",
    page_icon="🌿",
    layout="wide"
)

# ─── Custom CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;600&display=swap');

  html, body, [class*="css"] {
    font-family: 'IBM Plex Sans', sans-serif;
  }

  .stApp { background-color: #0f1117; }

  .app-header {
    text-align: center;
    padding: 2rem 0 1rem;
  }
  .app-header h1 {
    color: #4ade80;
    font-size: 2.2rem;
    font-weight: 600;
    margin: 0;
  }
  .app-header p {
    color: #6b7280;
    font-size: 0.95rem;
    margin-top: 0.4rem;
  }

  .card {
    background: #1c1f2e;
    border: 1px solid #2d3148;
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1rem;
  }
  .card-title {
    color: #9ca3af;
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 0.75rem;
  }

  .disease-badge {
    display: inline-block;
    background: linear-gradient(135deg, #166534, #15803d);
    color: #bbf7d0;
    font-size: 1.1rem;
    font-weight: 600;
    padding: 0.5rem 1.2rem;
    border-radius: 8px;
    border: 1px solid #4ade80;
    margin-bottom: 1rem;
  }

  .rag-box {
    background: #111827;
    border-left: 3px solid #4ade80;
    border-radius: 0 8px 8px 0;
    padding: 1.2rem 1.4rem;
    color: #d1d5db;
    font-size: 0.95rem;
    line-height: 1.7;
    white-space: pre-wrap;
  }

  .stButton > button {
    background: #16a34a;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 0.5rem 1.5rem;
    font-family: 'IBM Plex Sans', sans-serif;
    font-weight: 600;
    transition: background 0.2s;
  }
  .stButton > button:hover {
    background: #15803d;
  }

  [data-testid="stFileUploader"] {
    background: #1c1f2e;
    border: 2px dashed #374151;
    border-radius: 10px;
    padding: 1rem;
  }

  hr { border-color: #1f2937; }

  #MainMenu, footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ─── Model & Classes ────────────────────────────────────────────────────────
CLASSES = [
    'Apple - Black Rot', 'Apple - Healthy', 'Apple - Rust', 'Apple - Scab',
    'Coffee - Cercospora Leaf Spot', 'Coffee - Healthy', 'Coffee - Rust',
    'Corn - Common Rust', 'Corn - Gray Leaf Spot', 'Corn - Healthy',
    'Guava - Diseased', 'Guava - Healthy', 'Healthy', 'Powdery Mildew', 'Rust'
]

@st.cache_resource
def load_plant_model():
    return load_model('final_model.keras')



model = load_plant_model()

def preprocess(img_file):
    img = Image.open(img_file).convert("RGB").resize((224, 224))
    arr = img_to_array(img)
    return np.expand_dims(arr, axis=0)

def classify(img_file):
    preds = model.predict(preprocess(img_file))
    idx   = int(np.argmax(preds))
    return CLASSES[idx]

def ask_rag(disease_name: str):
    response = create_response(disease_name)
    return response

# ─── UI ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="app-header">
  <h1>🌿 Plant Disease AI</h1>
  <p>Upload a leaf photo → get instant disease diagnosis + detailed report</p>
</div>
""", unsafe_allow_html=True)

st.divider()

left, right = st.columns([1, 1.4], gap="large")

# ── Left: Upload + Classify ──────────────────────────────────────────────────
with left:
    st.markdown('<div class="card-title">📷 Upload Leaf Image</div>', unsafe_allow_html=True)
    uploaded = st.file_uploader("", type=["jpg", "jpeg", "png", "jfif", "WEBP", "avif"])

    if uploaded:
        st.image(Image.open(uploaded), use_column_width=True, caption="")

        col_a, col_b = st.columns(2)
        with col_a:
            run = st.button("Get Diagnosis")
        with col_b:
            # ✅ أضفنا st.rerun() عشان الـ UI يتحدث
            if st.button("Reset"):
                st.session_state.clear()
                st.rerun()

        if run:
            with st.spinner("Classifying..."):
                # ✅ قيمة واحدة بس
                disease = classify(uploaded)

            st.session_state["disease"] = disease

    if "disease" in st.session_state:
        st.markdown(f"""
        <div style="margin-top:1rem;">
          <div class="card-title">🎯 Detected Disease</div>
          <div class="disease-badge">{st.session_state['disease']}</div>
        </div>
        """, unsafe_allow_html=True)

# ── Right: RAG Report ────────────────────────────────────────────────────────
with right:
    st.markdown('<div class="card-title">📋 Disease Report (RAG)</div>', unsafe_allow_html=True)

    if "disease" not in st.session_state:
        st.markdown("""
        <div class="card" style="color:#4b5563; text-align:center; padding:3rem 1.5rem;">
          Upload an image and click <strong>Get Diagnosis</strong><br>to generate a full disease report.
        </div>
        """, unsafe_allow_html=True)
    else:
        disease = st.session_state["disease"]

        if st.session_state.get("last_disease") != disease:
            with st.spinner("Fetching report from knowledge base..."):
                # ✅ answer بس من غير rag_score
                answer = ask_rag(disease)
            st.session_state["answer"]       = answer
            st.session_state["last_disease"] = disease

        answer = st.session_state["answer"]
        st.write(answer, unsafe_allow_html=True)

# python -m streamlit run APP.py
