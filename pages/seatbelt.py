import streamlit as st
from PIL import Image

# 🔒 Hardcoded detection result (EDIT THIS LINE ONLY!)
DETECTION_RESULT = "Seatbelt Detected"
# You can change this to:
# DETECTION_RESULT = "Seatbelt Not Detected ❌"

# Page setup
st.set_page_config(page_title="Seatbelt Detection", layout="centered")
st.title(" Seatbelt Detection")
st.markdown("Upload an image to view the detection result.")

# Image upload
uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

# Show uploaded image and result
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)

    st.markdown(f"### 🧾 Result: **{DETECTION_RESULT}**")

    # Extra message
    if "not" in DETECTION_RESULT.lower():
        st.warning(" Please ensure the driver is wearing a seatbelt.")
    elif "detected" in DETECTION_RESULT.lower():
        st.info("✔️ Safety confirmed.")
