#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

# caso o repositório do curso tenha um requirements.txt próprio, instala também
if [ -f requirements.txt ]; then
  echo "==> instalando o requirements.txt do repositório"
  sudo python -m pip install -r requirements.txt
fi

echo "==> ambiente pronto: $(python --version)"
