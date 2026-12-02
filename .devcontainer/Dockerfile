FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm

# dependências dos notebooks instaladas no python do sistema,
# para não caírem em ~/.local do usuário vscode
COPY requirements.txt /tmp/cs109-requirements.txt
RUN python -m pip install --upgrade pip \
    && python -m pip install --no-cache-dir -r /tmp/cs109-requirements.txt \
    && rm -f /tmp/cs109-requirements.txt
