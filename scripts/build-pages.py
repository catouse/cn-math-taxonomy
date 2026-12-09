"""Build the public site using the current checkout's curriculum and question bank."""

import hashlib
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from split_questions import build as split_questions


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
OUTPUT = ROOT / "dist"


def main():
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        public = Path(tmp) / "public"
        shutil.copytree(SITE, public)
        data = public / "data"
        data.mkdir()
        for name in ("topics.json", "dependencies.json", "questions.json",
                     "cn-curriculum-standards.json", "id-aliases.json"):
            shutil.copyfile(ROOT / "data" / name, data / name)
        for name in ("english", "mappings"):
            shutil.copytree(ROOT / "data" / name, data / name)

        (data / "questions").mkdir()
        question_files, _ = split_questions()
        for name, content in question_files.items():
            (data / "questions" / name).write_text(content, encoding="utf-8")
        subprocess.run(["node", ROOT / "scripts/gen-kp-pages.mjs", "--out", public],
                       check=True, cwd=ROOT)
        shutil.copyfile(ROOT / "LICENSE", public / "LICENSE.txt")
        (public / "version.json").write_text(json.dumps({"commit": commit}) + "\n")

        # Only invalidate the offline shell when its files change. Data is network-first.
        digest = hashlib.sha256()
        for path in sorted(SITE.rglob("*")):
            if path.is_file():
                digest.update(path.relative_to(SITE).as_posix().encode() + b"\0")
                digest.update(path.read_bytes())
        worker = public / "sw.js"
        worker.write_text(worker.read_text().replace("__SITE_REV__", digest.hexdigest()[:16]))

        if OUTPUT.exists():
            if not (OUTPUT / "version.json").is_file():
                raise RuntimeError(f"Refusing to replace an unrelated directory: {OUTPUT}")
            OUTPUT.rename(Path(tmp) / "previous")
        public.rename(OUTPUT)


if __name__ == "__main__":
    main()
