import subprocess
import sys


def test_prism_imports_without_streamlit():
    code = "import sys; sys.modules['streamlit'] = None; import prism"
    subprocess.run([sys.executable, "-c", code], check=True)