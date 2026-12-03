#!/bin/bash
# usage: tools/verify.sh <commit sha> <hashes file made with: sha256sum <date>/*  (run from repo root)>
# Downloads every file from the public GitHub URL pinned to the commit and checks its sha256 against the local original.
# Prints VERIFY OK <tmpdir> on success (inspect the images there), exits 1 on any mismatch.
set -e
SHA=$1; H=$(realpath "$2"); T=$(mktemp -d); cd "$T"
while read -r h f; do
  f=${f#\*}
  curl -sSf -o "$(basename "$f")" "https://raw.githubusercontent.com/woonful0560-boop/insta-brief-media/$SHA/$f"
  got=$(sha256sum "$(basename "$f")" | cut -d' ' -f1)
  [ "$got" = "$h" ] || { echo "MISMATCH $f"; exit 1; }
done < "$H"
echo "VERIFY OK $T"
