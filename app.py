import base64
import os

from dotenv import load_dotenv
from fpdf import FPDF
from groq import Groq
import streamlit as st
import streamlit.components.v1 as components


SUPPORTED_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
    "qwen/qwen3-32b",
]


def build_marketing_prompt(
    product_name: str,
    product_description: str,
    platform: str,
    tone: str,
) -> str:
    """Build a structured marketing copy generation prompt for the LLM."""
    return f"""You are an expert marketing copywriter.

Create 3 different high-quality marketing copy variations.

Variation 1:
Variation 2:
Variation 3:

Product Name:
{product_name}

Product Description:
{product_description}

Platform:
{platform}

Tone:
{tone}

Instructions:
- Match the platform style.
- Use selected tone.
- Keep content engaging.
- Create 3 unique variations.
- Add hashtags for LinkedIn and Instagram.
- For Email add Subject and Body.
"""


def compute_copy_stats(text: str) -> tuple[int, int]:
    """Return word count and character count for generated copy."""
    return len(text.split()), len(text)


def build_pdf_bytes(text: str) -> bytes:
    """Render generated marketing copy into a downloadable PDF byte payload."""
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    safe_text = text.encode("latin-1", "ignore").decode("latin-1")
    pdf.multi_cell(0, 10, safe_text)
    return bytes(pdf.output())


def main() -> None:
    load_dotenv()

    st.set_page_config(
        page_title="AI Copywriter Pro",
        page_icon="✍️",
        layout="centered",
    )

    theme = st.toggle("🌙 Dark Mode")

    if theme:
        st.markdown(
            """
            <style>
            .stApp { background:#121212; color:white; }
            h1,h2,h3,h4,h5,h6,p,label,span,div { color:white !important; }
            .stTextInput input, .stTextArea textarea {
                background:#1E1E1E !important;
                color:white !important;
                border:1px solid #555 !important;
            }
            section[data-testid="stSidebar"] { background:#1A1A1A; }
            .stButton > button, .stDownloadButton > button {
                background:#2563EB !important;
                color:white !important;
                border:none !important;
            }
            .stButton > button:hover, .stDownloadButton > button:hover {
                background:#1D4ED8 !important;
                color:white !important;
            }
            </style>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <style>
            .stApp { background:#F8F9FA; color:#212529; }
            h1,h2,h3,h4,h5,h6,p,label,span,div { color:#212529 !important; }
            header[data-testid="stHeader"] { background:#F8F9FA !important; }
            header[data-testid="stHeader"] button, [data-testid="stToolbar"] button { color:#212529 !important; }
            div[data-baseweb="select"] > div { background:#FFFFFF !important; border-color:#CED4DA !important; }
            div[data-baseweb="select"] *, div[data-baseweb="popover"] [role="option"] { color:#212529 !important; }
            div[data-baseweb="popover"] [role="option"] { background:#FFFFFF !important; }
            div[data-baseweb="popover"] [role="option"]:hover { background:#E9ECEF !important; }
            .stTextInput input, .stTextArea textarea {
                background:white !important;
                color:#212529 !important;
                border:1px solid #CED4DA !important;
            }
            section[data-testid="stSidebar"] { background:#F1F3F5; }
            .stButton > button, .stDownloadButton > button {
                background:#0D6EFD !important;
                color:white !important;
                border:none !important;
            }
            .stButton > button:hover, .stDownloadButton > button:hover {
                background:#0B5ED7 !important;
                color:white !important;
            }
            </style>
            """,
            unsafe_allow_html=True,
        )

    if "history" not in st.session_state:
        st.session_state.history = []
    if "product_name" not in st.session_state:
        st.session_state.product_name = ""
    if "product_description" not in st.session_state:
        st.session_state.product_description = ""

    st.markdown(
        """
# ✍️ AI Copywriter Pro

### Create high-converting marketing copy for social media, emails, and ads using AI.
"""
    )
    st.info("🚀 Generate professional marketing copy for LinkedIn, Instagram, and Email in seconds.")
    st.markdown("---")

    with st.sidebar:
        st.header("⚙️ Settings")
        api_key = st.text_input(
            "Groq API Key",
            value=os.getenv("GROQ_API_KEY", ""),
            type="password",
            help="Loaded automatically from .env if present, or paste your key here.",
        )
        model_name = st.selectbox("Model", SUPPORTED_MODELS, index=0)
        platform = st.selectbox("Select Platform", ["LinkedIn", "Instagram", "Email"])
        tone = st.selectbox(
            "Select Tone",
            ["Professional", "Friendly", "Casual", "Formal", "Persuasive", "Excited"],
        )
        temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)
        top_p = st.slider("Top P", 0.0, 1.0, 0.9, 0.1)

        if st.button("📝 Load Sample Product", use_container_width=True):
            st.session_state.product_name = "PulseFlow AI"
            st.session_state.product_description = (
                "An intelligent workflow automation platform that helps remote teams "
                "summarize meetings, track action items, and ship projects 2x faster."
            )

        st.divider()
        st.caption(f"🤖 Powered by Groq + {model_name}")
        st.divider()
        st.subheader("📜 Copy History")

        for idx, item in enumerate(reversed(st.session_state.history), 1):
            with st.expander(f"Copy {idx}"):
                st.write(item)

    product_name = st.text_input("Product Name", key="product_name")
    product_description = st.text_area("Product Description", key="product_description")

    col1, col2 = st.columns(2)
    with col1:
        generate = st.button("🚀 Generate Marketing Copy", use_container_width=True)
    with col2:
        regenerate = st.button("🔄 Regenerate", use_container_width=True)

    if generate or regenerate:
        if not product_name.strip() or not product_description.strip():
            st.warning("Please enter Product Name and Product Description.")
            st.stop()

        if not api_key.strip():
            st.error("Groq API Key not found! Add GROQ_API_KEY in `.env` or enter it in the sidebar.")
            st.stop()

        prompt = build_marketing_prompt(product_name, product_description, platform, tone)

        with st.spinner("🤖 AI is creating your marketing copy..."):
            try:
                client = Groq(api_key=api_key.strip())
                response = client.chat.completions.create(
                    model=model_name,
                    messages=[{"role": "user", "content": prompt}],
                    temperature=temperature,
                    top_p=top_p,
                )
                output = response.choices[0].message.content or ""
            except Exception as error:
                st.error(f"Could not generate copy: {error}")
                st.stop()

        st.session_state.history.append(output)
        if len(st.session_state.history) > 5:
            st.session_state.history.pop(0)

        st.success("✅ Marketing copy generated successfully!")
        st.subheader(f"{platform} Marketing Copy")
        st.write(output)

        encoded_output = base64.b64encode(output.encode("utf-8")).decode("ascii")
        components.html(
            f"""
            <button
                onclick="navigator.clipboard.writeText(new TextDecoder().decode(Uint8Array.from(atob('{encoded_output}'), c => c.charCodeAt(0))))"
                style="
                    background-color:#4CAF50;
                    color:white;
                    border:none;
                    padding:10px 18px;
                    border-radius:8px;
                    cursor:pointer;
                    font-size:16px;
                ">
                📋 Copy Response
            </button>
            """,
            height=60,
        )

        st.divider()
        words, chars = compute_copy_stats(output)
        st.write(f"📝 Words: {words}")
        st.write(f"🔠 Characters: {chars}")
        st.divider()

        pdf_bytes = build_pdf_bytes(output)
        st.download_button(
            "📥 Download TXT",
            data=output,
            file_name="marketing_copy.txt",
            mime="text/plain",
            use_container_width=True,
        )
        st.download_button(
            "📄 Download PDF",
            data=pdf_bytes,
            file_name="marketing_copy.pdf",
            mime="application/pdf",
            use_container_width=True,
        )


if __name__ == "__main__":
    main()
