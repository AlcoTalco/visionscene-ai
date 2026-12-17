"""Demo pública de visión: trabaja con imágenes aportadas por el usuario."""
import streamlit as st
from PIL import Image
from ultralytics import YOLO

st.set_page_config(page_title="VisionScene AI", layout="wide")
st.title("VisionScene AI")
st.caption("Laboratorio de percepción: detección y segmentación de instancias")

@st.cache_resource
def load_model(weights):
    return YOLO(weights)

mode = st.radio("Tarea", ("Detección", "Segmentación"), horizontal=True)
file = st.file_uploader("Imagen de prueba (no se guarda)", type=["jpg", "jpeg", "png"])
confidence = st.slider("Confianza mínima", 0.1, 0.9, 0.25)
if file is not None:
    photo = Image.open(file).convert("RGB")
    model = load_model("yolo26n.pt" if mode == "Detección" else "yolo26n-seg.pt")
    result = model.predict(photo, conf=confidence, verbose=False)[0]
    left, right = st.columns(2)
    left.image(photo, caption="Entrada")
    right.image(result.plot()[..., ::-1], caption="Predicciones")
    objects = []
    for idx, bbox in enumerate(result.boxes):
        x1, y1, x2, y2 = bbox.xyxy[0].tolist()
        objects.append({"id": idx, "clase": result.names[int(bbox.cls.item())],
                        "confianza": round(float(bbox.conf.item()), 3), "centro_x": (x1+x2)/2})
    st.dataframe(objects)
    ordered = sorted(objects, key=lambda x: x["centro_x"])
    st.write("Relaciones geométricas izquierda-derecha", [
        f"{a['clase']} #{a['id']} está a la izquierda de {b['clase']} #{b['id']}"
        for a,b in zip(ordered, ordered[1:])])
    st.caption("Son relaciones de coordenadas 2D; no interpretaciones semánticas aprendidas.")
