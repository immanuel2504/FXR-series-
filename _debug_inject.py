from pathlib import Path
import re
import importlib.util

spec = importlib.util.spec_from_file_location(
    "e", r"c:\Users\Admin\Desktop\FXR-Series\_enrich_fxr90_examples.py"
)
e = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e)

text = Path(r"c:\Users\Admin\Desktop\FXR-Series\FXR90-rest-api.yaml").read_text(
    encoding="utf-8"
)
# use pristine from git for one op test
import subprocess

pristine = subprocess.check_output(
    ["git", "show", "HEAD:FXR90-rest-api.yaml"], text=True, encoding="utf-8"
)
part = pristine.split("  /cloud/app-led:")[1].split("  /cloud/stack-led:")[0]
block = part.split("    get:")[1]
key = ("get", "/cloud/app-led")
print("has ex", e.has_200_example(block))
seg = e._response_200_segment(block)
print("seg tail", repr(seg[-80:] if seg else None))
nb = e.inject_200_example(block, e.EXAMPLES[key])
print("changed", nb != block)
if "example:" in nb:
    print("OK injected")
