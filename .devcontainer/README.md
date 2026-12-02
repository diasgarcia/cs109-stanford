# devcontainer do cs109

Ambiente pronto para os notebooks e exercícios do curso, com python 3.12, jupyterlab, numpy, pandas, matplotlib, seaborn, scipy, scikit-learn e pytest.

## como usar

1. abra esta pasta no VS Code **conectado ao WSL (Debian)**;
2. rode o comando `Dev Containers: Reopen in Container`;
3. na primeira vez o container é construído e as dependências são instaladas.

O python do ambiente é `/usr/local/bin/python`, então o VS Code e os notebooks já o usam por padrão.

## dependências

As dependências dos notebooks ficam em `.devcontainer/requirements.txt`. Depois de editá-las, rode `Dev Containers: Rebuild Container`.

Se o repositório do curso tiver um `requirements.txt` na raiz, ele também é instalado automaticamente quando o container é criado.

## jupyter lab (opcional)

Para usar o jupyter pelo navegador:

```bash
jupyter lab --ip=0.0.0.0 --no-browser --port 8888
```

A porta `8888` já está encaminhada pelo devcontainer.
