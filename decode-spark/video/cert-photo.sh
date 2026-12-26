# Builds cert-photo.jpg: the Decode Spark text (cert-paper.html) printed on the certificate photo (cert-source.jpg).
set -e; cd "$(dirname "$0")"; t=$(mktemp -d); node cert-paper.js $t/t.png; ${PY:-python3} cert-photo.py cert-source.jpg $t/t.png cert-photo.jpg; rm -r $t
