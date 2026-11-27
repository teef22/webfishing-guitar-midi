#!/bin/sh
# Download the band's official Full Circle guitar tab PDF and verify its checksum.
set -eu

DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
OUT="$DIR/official-tab.pdf"
URL="https://halfmoonrun.com/static/ed4f08892a4c878a183e4c10723a19b8/Full_Circle_Guitar_Tabs.pdf"
EXPECTED="c4114da1be47c9a4d53ceaca49e0c57e229bb1cc59f5bedf81696b884affb375"

if [ -f "$OUT" ]; then
    ACTUAL=$(sha256sum "$OUT" | awk '{print $1}')
    if [ "$ACTUAL" = "$EXPECTED" ]; then
        echo "already present and verified: $OUT"
        exit 0
    fi
    echo "existing file has wrong checksum; replacing" >&2
    rm -f "$OUT"
fi

TMP="$OUT.tmp"
trap 'rm -f "$TMP"' EXIT
curl -fL --retry 3 --retry-delay 2 -o "$TMP" "$URL"
ACTUAL=$(sha256sum "$TMP" | awk '{print $1}')
if [ "$ACTUAL" != "$EXPECTED" ]; then
    echo "checksum mismatch: expected $EXPECTED, got $ACTUAL" >&2
    exit 1
fi
mv "$TMP" "$OUT"
trap - EXIT
echo "saved and verified: $OUT"
