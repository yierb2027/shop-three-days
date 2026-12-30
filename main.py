import os
from pathlib import Path

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)

ENTRY = """Day one: I opened the little shop before sunrise, nervous, with fresh bread, paper flowers, and a bell that rang too loudly. Only three people came, but each one stayed to talk.

Day two: Rain kept the street quiet, so I made tea for Mrs. Lee next door, fixed the crooked sign, and swept the step twice. A child traded a blue marble for a postcard and promised to return.

Day three: The sun came back, and so did my first customers, bringing friends. We sold out of bread by noon, and the bell no longer sounded too loud. Three days is not long, but it is enough to begin. — M.
"""

out = output_dir / "entry.txt"
out.write_text(ENTRY, encoding="utf-8")
print(ENTRY, end="")
