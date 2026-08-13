# import streamlit as st
# from model_helper import predict

# st.title("Vehicle Damage Detection")

# uploaded_file = st.file_uploader("Upload the file", type=["jpg", "png"])

# if uploaded_file:
#     image_path = "temp_file.jpg"
#     with open(image_path, "wb") as f:
#         f.write(uploaded_file.getbuffer())
#         st.image(uploaded_file, caption="Uploaded File", use_container_width=True)
#         prediction = predict(image_path)
#         st.info(f"Predicted Class: {prediction}")
import streamlit as st
from model_helper import predict
from PIL import Image
import os

st.title("Vehicle Damage Detection")

uploaded_file = st.file_uploader(
    "Upload the file",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image_path = "temp_file.jpg"

    with open(image_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.write("Uploaded filename:", uploaded_file.name)
    st.write("File size:", os.path.getsize(image_path), "bytes")

    # Test PIL directly
    try:
        test_image = Image.open(image_path)

        st.write("PIL format:", test_image.format)
        st.write("Image size:", test_image.size)

        test_image.verify()

        st.success("Image is valid!")

    except Exception as e:
        st.error(f"Image error: {e}")

    st.image(uploaded_file, caption="Uploaded File")

    prediction = predict(image_path)

    st.info(f"Predicted Class: {prediction}")