from streamlit.testing.v1 import AppTest

from app import build_marketing_prompt, build_pdf_bytes, compute_copy_stats


def test_build_marketing_prompt_includes_context():
    prompt = build_marketing_prompt("TaskTracker", "Organizes daily tasks", "LinkedIn", "Professional")
    assert "TaskTracker" in prompt
    assert "Organizes daily tasks" in prompt
    assert "LinkedIn" in prompt
    assert "Professional" in prompt


def test_compute_copy_stats():
    words, chars = compute_copy_stats("Launch smarter today")
    assert words == 3
    assert chars == 20


def test_build_pdf_bytes_returns_valid_pdf():
    pdf_data = build_pdf_bytes("Variation 1: Clear and concise product copy.")
    assert pdf_data.startswith(b"%PDF")
    assert len(pdf_data) > 100


def test_build_pdf_bytes_handles_non_latin_text():
    pdf_data = build_pdf_bytes("🚀✨")
    assert pdf_data.startswith(b"%PDF")


def test_streamlit_app_renders_and_validates_empty_inputs():
    at = AppTest.from_file("app.py").run(timeout=15)
    assert not at.exception

    gen_btn = next(b for b in at.button if "Generate Marketing Copy" in b.label)
    gen_btn.click().run(timeout=15)
    assert not at.exception
    assert any("Product Name" in w.value for w in at.warning)
