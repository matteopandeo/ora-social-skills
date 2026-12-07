#!/usr/bin/env bash
# Rigenera gli zip installabili di tutte le skill in scarica/.
# Uso, dalla radice del repository:  bash sviluppo/strumenti/crea-zip.sh
# Ogni zip ha SKILL.md alla radice (formato accettato dal caricamento delle skill di Claude).
set -euo pipefail
cd "$(dirname "$0")/../.."
mkdir -p scarica
for dir in skills/*/; do
  nome=$(basename "$dir")
  [ -f "$dir/SKILL.md" ] || continue
  rm -f "scarica/$nome.zip"
  (cd "$dir" && zip -r -X -q "../../scarica/$nome.zip" . -x '*.DS_Store' '*__pycache__*' '*.pyc')
  echo "scarica/$nome.zip"
done
