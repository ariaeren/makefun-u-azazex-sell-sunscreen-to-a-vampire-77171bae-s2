import os
import pathlib

LINE = (
    "Vampire, your SPF 4 from 1985 is just lotion now. "
    "You don't expire—your sunscreen does. Upgrade to SPF 100."
)

out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")