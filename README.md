# Digilib — Sistema de Gerenciamento de Biblioteca Digital (CLI)

Este projeto fornece um utilitário de linha de comando para **gerenciar documentos digitais** (PDF, ePUB, etc.), permitindo **listar, adicionar, renomear e remover** arquivos, além de organizar em diretórios por **ano** e **tipo**.

> Projeto criado para atender a um cenário acadêmico (Hora da Prática) com avaliação de organização de arquivos, Git/GitHub e documentação.

## Como instalar no modo desenvolvimento
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .
```

## Uso rápido
Inicie um repositório local de documentos e o catálogo:
```bash
digilib init
```

Liste documentos agrupando por tipo:
```bash
digilib list --group type
```

Adicione um documento (o arquivo será copiado para `repository/<ANO>/<TIPO>/` e o `catalog.json` será atualizado):
```bash
digilib add sample_data/exemplo_artigo.pdf --title "Artigo de Exemplo" --year 2023
```

Renomeie um documento pelo ID do catálogo:
```bash
digilib rename --id 1 --new-title "Artigo Revisado"
```

Remova um documento pelo ID:
```bash
digilib remove --id 1
```

Abra o **menu interativo** (menu de contexto):
```bash
digilib menu
```

## Estrutura
- `repository/` — raiz onde os documentos são organizados por ano e tipo.
- `catalog.json` — arquivo-índice com os metadados (id, título, ano, tipo, caminho).

## Testes
```bash
pip install pytest
pytest
```

## Documentação
- `docs/USER_GUIDE.md` — guia do bibliotecário (uso do CLI, exemplos e fluxos).
- `CONTRIBUTING.md` — guia de contribuição (commits, pushes, PRs).
- `docs/TEST_REPORT.md` — modelo de relatório de testes e feedback.

## Git/GitHub
- Habilite PRs e configure revisões.
- Use a **template de Pull Request** em `.github/PULL_REQUEST_TEMPLATE.md`.
