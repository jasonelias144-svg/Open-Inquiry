"""Run the production audit against the published digital editions without rewriting them."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import shutil
import subprocess
import sys

SOURCE = Path(__file__).resolve().parents[1] / "source"
TOOLS = SOURCE / "tools"
REPORTS = SOURCE / "reports"
STEM = "A_Mathematical_Theory_of_Opposites"
MASTER = SOURCE / "source" / f"{STEM}_Master_20_final.txt"
sys.dont_write_bytecode = True
sys.path.insert(0, str(TOOLS))
from generate_digital_exports_20 import reading_markdown


def main():
    subprocess.run([
        sys.executable, "-I", "-B", TOOLS / "atlas_writeback.py", "--verify",
        MASTER.with_name(f"{STEM}_Master_20.txt"), MASTER, REPORTS / "FIGURE_PAGE_LOCATORS_20.json",
    ], check=True)
    build = json.loads((REPORTS / "BUILD_RESULT_20.json").read_text())
    for key, entry in build["editions"].items():
        label = "Complete" if key == "Complete_Master" else key
        pdf = SOURCE / "pdf" / f"AMTO_Revision_20_{label}.pdf"
        if hashlib.sha256(pdf.read_bytes()).hexdigest() != entry["pdf_sha256"]:
            raise ValueError(f"Production PDF differs from recorded hash for {label}")
        print(f"Matched {pdf.name}", flush=True)

    with TemporaryDirectory() as directory:
        work = Path(directory)
        for name in ["VECTOR_ASSETS", "MATH_RENDER_NORMALIZATION", "PROSE_RENDER_NORMALIZATION"]:
            shutil.copyfile(REPORTS / "digital_exports_20" / f"{name}_20.json", work / f"{name}_20.json")
        machine = SOURCE / "text" / f"{STEM}_20.md"
        reading = work / "reading.md"
        reading.write_text(reading_markdown(machine.read_text(encoding="utf-8")), encoding="utf-8")
        subprocess.run([
            sys.executable, "-B", TOOLS / "verify_digital_exports_20.py",
            "--master", MASTER, "--reading-input", reading, "--output-dir", SOURCE / "digital",
            "--report-dir", work,
        ], check=True)


if __name__ == "__main__":
    main()
