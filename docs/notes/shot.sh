#!/bin/sh
# Screenshot a route, retrying until the page's 0.3s fade-in has settled.
#
#   docs/notes/shot.sh <port> <route> <width> <height> <out.png>
#
# The page fades in over 0.3 seconds with animation-fill-mode both, so a capture
# that fires early records the page at partial opacity. Chrome's headless
# screenshot fires on load, not after the animation, and
# --force-prefers-reduced-motion does not reliably disable it here. So the check
# is the image itself: a settled page has a near-black pixel in the header area
# (the masthead text). Retry up to four times and keep the first settled frame.
set -e
PORT="$1"; ROUTE="$2"; W="$3"; H="$4"; OUT="$5"
TMP="${OUT%.png}.try.png"
i=0
while [ $i -lt 4 ]; do
  google-chrome --headless=new --no-sandbox --hide-scrollbars \
    --virtual-time-budget=45000 --window-size="${W},${H}" \
    --screenshot="$TMP" "http://localhost:${PORT}/index.html#/${ROUTE}" >/dev/null 2>&1 || true
  DARK=$(python3 - "$TMP" <<'PY'
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB')
box = im.crop((10, 140, min(380, im.size[0]), 330))
px = list(box.getdata())
print(min(sum(p) for p in px))
PY
)
  if [ "$DARK" -lt 200 ]; then
    mv "$TMP" "$OUT"; echo "settled after $((i+1)) try(s): $OUT (darkest $DARK)"; exit 0
  fi
  i=$((i+1))
done
mv "$TMP" "$OUT"; echo "WARNING: still faded after $i tries: $OUT (darkest $DARK)"
