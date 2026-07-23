import streamlit as st
from PIL import Image
from model import generate_caption
from datetime import datetime

st.set_page_config(
    page_title="Vision Language Assistant",
    page_icon="🖼️",
    layout="wide"
)

if "history" not in st.session_state:
    st.session_state.history = []

if "current_caption" not in st.session_state:
    st.session_state.current_caption = ""

st.title("🖼️ Vision Language Assistant")

st.write(
    "Generate intelligent image captions using the BLIP Vision-Language Model."
)

st.divider()

uploaded_file = st.file_uploader(
    "📤 Upload an Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    left, right = st.columns([1.3, 1])

    with left:

        st.image(
            image,
            caption="Uploaded Image",
            use_container_width=True
        )

        st.markdown("### 📷 Image Information")

        c1, c2 = st.columns(2)

        with c1:
            st.write(f"**Width:** {image.width}px")
            st.write(f"**Height:** {image.height}px")

        with c2:
            st.write(f"**Mode:** {image.mode}")
            st.write(f"**Type:** {uploaded_file.type}")

    with right:

        st.subheader("Caption Generator")

        mode = st.selectbox(
            "Generation Mode",
            ["Fast", "Balanced", "Detailed"]
        )

        if st.button(
            "🚀 Generate Caption",
            use_container_width=True
        ):

            with st.spinner("Generating Caption..."):

                try:

                    caption = generate_caption(image, mode)

                    st.session_state.current_caption = caption

                    st.session_state.history.insert(
                        0,
                        {
                            "caption": caption,
                            "time": datetime.now().strftime("%I:%M:%S %p"),
                            "mode": mode
                        }
                    )

                except Exception as e:
                    st.exception(e)

        if st.session_state.current_caption:

            st.success("Caption Generated Successfully!")

            st.markdown("### 📝 Caption")

            st.info(st.session_state.current_caption)

            

if st.session_state.history:

    st.divider()

    st.subheader("🕒 Caption History")

    for i, item in enumerate(st.session_state.history, start=1):

        with st.expander(f"Caption {i} | {item['time']}"):

            st.write(f"**Mode:** {item['mode']}")
            st.write(item["caption"])

    if st.button("🗑 Clear History"):

        st.session_state.history = []
        st.session_state.current_caption = ""

        st.rerun()

