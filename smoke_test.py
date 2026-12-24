"""Quick check that everything in this repository runs:  python smoke_test.py"""
import subprocess
import sys
from pathlib import Path

root = Path(__file__).parent
for folder, script in [("petra-chatbot", "evaluate.py"),
                       ("regex-text-cleaning", "test_clean_text.py"),
                       ("regex-text-cleaning", "clean_text.py")]:
    subprocess.run([sys.executable, script], cwd=root / folder, check=True, stdout=subprocess.DEVNULL)
    print("ok ", folder + "/" + script)
