from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from streamlit.testing.v1 import AppTest

from app import build_marketing_prompt, build_pdf_bytes, compute_copy_stats


def test_build_marketing_prompt_includes_context():
    prompt = build_marketing_prompt("PulseFlow", "Automates workflows", "LinkedIn", "Professional")
    assert "PulseFlow" in prompt
    assert "Automates workflows" in prompt
    assert "LinkedIn" in prompt
    assert "Professional" in prompt


def test_compute_copy_stats():
    words, chars = compute_copy_stats("Launch smarter today")
    assert words == 3
    assert chars == 20


def test_build_pdf_bytes_returns_valid_pdf():
    pdf_data = build_pdf_bytes("Variation 1: Boost productivity with AI 🚀")
    assert pdf_data.startswith(b"%PDF")
    assert len(pdf_data) > 100


@patch("groq.Groq")
def test_streamlit_ui_flow_and_mocked_generation(mock_groq):
    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value = SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(content="Variation 1: Ship faster with PulseFlow AI."))]
    )
    mock_groq.return_value = mock_client

    at = AppTest.from_file("app.py").run(timeout=15)
    assert not at.exception

    # Click sample product button in sidebar
    sample_btn = next(b for b in at.sidebar.button if "Load Sample Product" in b.label)
    sample_btn.click().run(timeout=15)
    assert at.text_input[0].value == "PulseFlow AI"

    # Provide API key in sidebar and generate copy
    at.sidebar.text_input[0].input("test-key").run(timeout=15)
    gen_btn = next(b for b in at.button if "Generate Marketing Copy" in b.label)
    gen_btn.click().run(timeout=15)
    assert not at.exception
    assert any("Marketing copy generated successfully" in s.value for s in at.success)
