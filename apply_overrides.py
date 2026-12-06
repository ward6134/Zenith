# Applies your own text edits (overrides/ar.xml and overrides/en.xml) on top of the app's strings
# every time the app is built. Only the entries you list are changed; everything else stays as shipped.
import re
import sys
import pathlib
from xml.dom import minidom

RES = "project/app/src/main/res"
JOBS = [
    ("overrides/ar.xml", RES + "/values-ar/strings.xml"),
    ("overrides/en.xml", RES + "/values/strings.xml"),
]
ITEM = re.compile(r'<(string|plurals)\s+name="([^"]+)"[^>]*>.*?</\1>', re.S)

for override, target in JOBS:
    o = pathlib.Path(override)
    if not o.exists():
        continue
    text = o.read_text(encoding="utf-8")
    try:
        minidom.parseString(text.encode("utf-8"))
    except Exception as e:
        sys.exit(f"{override} is not valid XML, so it was not applied: {e}")
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)  # ignore comments
    t = pathlib.Path(target).read_text(encoding="utf-8")
    count = 0
    for m in ITEM.finditer(text):
        tag, name, item = m.group(1), m.group(2), m.group(0)
        pat = re.compile(r'<%s\s+name="%s"[^>]*>.*?</%s>' % (tag, re.escape(name), tag), re.S)
        if pat.search(t):
            t = pat.sub(lambda _: item, t, count=1)
        else:
            t = t.replace("</resources>", "    " + item + "\n</resources>")
        count += 1
    pathlib.Path(target).write_text(t, encoding="utf-8")
    print(f"{override}: applied {count} text(s)")
