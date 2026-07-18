from __future__ import annotations

import io

import streamlit as st
from PIL import Image

from src.caption_generator import generate_caption
from src.config import MODEL_NAME
from src.image_utils import validate_image_file


st.set_page_config(page_title="VisionCaption AI", page_icon="🖼️", layout="wide")


def apply_styles() -> None:
    st.markdown(
        """
        <style>
        :root { color-scheme: light; }
        .stApp { background: linear-gradient(135deg, #f5f8ff 0%, #eef3fb 100%); color: #0f172a; }
        .block-container { max-width: 1320px; padding-top: 1rem; padding-bottom: 2rem; }
        .hero { background: linear-gradient(135deg, #ffffff 0%, #f7faff 100%); border: 1px solid #dce6f6; border-radius: 24px; padding: 1.25rem 1.4rem; box-shadow: 0 16px 36px rgba(15, 23, 42, 0.06); margin-bottom: 1rem; }
        .hero-badge { display: inline-flex; align-items: center; background: #e8eeff; color: #3557d6; font-weight: 700; font-size: 0.78rem; letter-spacing: 0.14em; text-transform: uppercase; padding: 0.38rem 0.7rem; border-radius: 999px; margin-bottom: 0.6rem; }
        .hero h1 { font-size: 2.15rem; font-weight: 800; color: #0f172a; margin: 0 0 0.35rem; line-height: 1.1; }
        .hero p { color: #475569; font-size: 1rem; line-height: 1.6; margin: 0; max-width: 720px; }
        .card { background: rgba(255, 255, 255, 0.97); border: 1px solid #dfe7f4; border-radius: 20px; padding: 0.95rem 1rem; box-shadow: 0 10px 24px rgba(15, 23, 42, 0.05); margin-bottom: 0.75rem; }
        .title { color: #102a43; font-size: 1.08rem; font-weight: 700; margin-bottom: 0.25rem; }
        .help { color: #64748b; font-size: 0.95rem; line-height: 1.5; }
        .result { background: linear-gradient(135deg, #f9fbff 0%, #ffffff 100%); border: 1px solid #dce6f6; border-left: 5px solid #3b82f6; border-radius: 18px; padding: 0.95rem 1rem; box-shadow: 0 10px 24px rgba(59, 130, 246, 0.08); }
        .label { color: #2563eb; font-size: 0.76rem; font-weight: 700; letter-spacing: 0.16em; text-transform: uppercase; margin-bottom: 0.35rem; }
        .result-text { color: #0f172a; font-size: 1rem; line-height: 1.65; margin: 0; font-weight: 600; }
        .empty { background: #f8fbff; border: 1px dashed #b9cce8; border-radius: 16px; padding: 1rem; min-height: 180px; display: flex; flex-direction: column; align-items: center; justify-content: center; color: #475569; text-align: center; }
        .empty strong { color: #0f172a; font-size: 0.98rem; margin-bottom: 0.3rem; }
        .chip { display: inline-flex; align-items: center; background: #f1f5f9; color: #334155; font-size: 0.86rem; font-weight: 600; padding: 0.34rem 0.62rem; border-radius: 999px; margin-right: 0.35rem; margin-top: 0.3rem; }
        .stButton > button { border-radius: 999px; padding: 0.58rem 1rem; font-weight: 700; border: none; color: #ffffff; background: linear-gradient(135deg, #2563eb 0%, #3b82f6 100%); box-shadow: 0 8px 16px rgba(37, 99, 235, 0.18); }
        .stButton > button:hover { background: linear-gradient(135deg, #1d4ed8 0%, #2563eb 100%); color: #ffffff; }
        .stButton > button[kind="secondary"] { background: #ffffff; color: #0f172a; border: 1px solid #cbd5e1; box-shadow: none; }
        .stButton > button[kind="secondary"]:hover { background: #f8fafc; color: #0f172a; }
        div[data-testid="stSidebar"] { background: linear-gradient(180deg, #0f172a 0%, #111827 100%); }
        div[data-testid="stSidebar"] * { color: #e2e8f0 !important; }
        .sidebar-card { background: rgba(255, 255, 255, 0.06); border: 1px solid rgba(148, 163, 184, 0.2); border-radius: 16px; padding: 0.8rem 0.85rem; margin-bottom: 0.75rem; }
        .sidebar-card strong { color: #f8fafc !important; }
        .sidebar-card ul { padding-left: 1rem; margin: 0.3rem 0 0; }
        [data-testid="stFileUploader"] section { background: #ffffff; border: 1px dashed #8fa7d2; border-radius: 16px; padding: 0.7rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )


apply_styles()


st.markdown(
    """
    <div class="hero">
        <div class="hero-badge">AI-POWERED IMAGE CAPTIONING</div>
        <h1>VisionCaption AI</h1>
        <p>Upload an image and let the app generate a concise, natural-language caption with a lightweight, polished interface.</p>
    </div>
    """,
    unsafe_allow_html=True,
)


sidebar_blocks = [
    ("About", "Turn images into natural-language descriptions using a pre-trained vision-language model tailored for fast portfolio demos."),
    ("How It Works", "<ul><li>Upload an image</li><li>Analyze the visual content</li><li>Generate a caption</li></ul>"),
    ("Model", "<strong>BLIP Image Captioning</strong><br />Salesforce/blip-image-captioning-base"),
    ("Stack", "Python · Streamlit · PyTorch · Transformers · Pillow"),
]

with st.sidebar:
    for title, body in sidebar_blocks:
        st.markdown(
            f"""
            <div class="sidebar-card">
                <strong>{title}</strong>
                <div>{body}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


left_col, right_col = st.columns([1.1, 0.9], gap="large")

with left_col:
    st.markdown(
        """
        <div class="card">
            <div class="title">Upload an image</div>
            <div class="help">Upload a JPG, PNG, or WEBP file and let the AI describe the scene.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    uploaded_file = st.file_uploader(
        "Choose an image",
        type=["jpg", "jpeg", "png", "webp"],
        help="Supported image formats are validated before inference.",
        key="image_uploader",
    )

    if uploaded_file is not None:
        is_valid, message = validate_image_file(uploaded_file)
        if not is_valid:
            st.error(message)
        else:
            st.success(message)
            image_bytes = uploaded_file.getvalue()
            image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            st.image(image, caption="Uploaded image preview", use_container_width=True)
            st.markdown(
                f"""
                <div class="card">
                    <span class="chip">Size: {image.width} × {image.height}</span>
                    <span class="chip">Format: {uploaded_file.name.rsplit('.', 1)[-1].upper()}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

            col_a, col_b = st.columns([1, 1], gap="small")
            with col_a:
                if st.button("Generate Caption", type="primary", use_container_width=True):
                    with st.spinner("Analyzing the image and generating a caption..."):
                        result = generate_caption(image)
                    if result.get("success"):
                        st.session_state["last_caption"] = result["caption"]
                        st.session_state["last_device"] = result.get("device", "unknown")
                        st.session_state["last_error"] = None
                    else:
                        st.session_state["last_caption"] = ""
                        st.session_state["last_device"] = "unknown"
                        st.session_state["last_error"] = result.get("error", "Unknown error")

            with col_b:
                if st.button("Clear Image", use_container_width=True):
                    st.session_state.pop("last_caption", None)
                    st.session_state.pop("last_device", None)
                    st.session_state.pop("last_error", None)
                    st.session_state.pop("image_uploader", None)
                    st.rerun()

with right_col:
    st.markdown(
        """
        <div class="card">
            <div class="title">AI Generated Caption</div>
            <div class="help">Your generated caption will appear here after inference completes.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.get("last_caption"):
        st.markdown(
            f"""
            <div class="result">
                <div class="label">AI Generated Caption</div>
                <p class="result-text">{st.session_state['last_caption']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            f"""
            <div class="card">
                <span class="chip">Model: {MODEL_NAME}</span>
                <span class="chip">Status: Generated successfully</span>
                <span class="chip">Device: {st.session_state.get('last_device', 'unknown')}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
    elif st.session_state.get("last_error"):
        st.markdown(
            f"""
            <div class="result">
                <div class="label">Generation Error</div>
                <p class="result-text">{st.session_state['last_error']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <div class="empty">
                <strong>No caption generated yet</strong>
                <div>Your result will appear here after the model completes inference.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
