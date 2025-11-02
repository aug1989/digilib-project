# Guia do Bibliotecário — Digilib

Este guia apresenta os fluxos principais do CLI.

## 1) Inicialização
Cria a estrutura básica (`repository/` e `catalog.json`).
```bash
digilib init
```

## 2) Adicionar documentos
```bash
digilib add /caminho/para/arquivo.pdf --title "Título" --year 2022
```
- O tipo é inferido pela extensão: `.pdf`, `.epub`, `.txt`, `.mobi`, etc.
- O arquivo é copiado para `repository/<ANO>/<TIPO>/`.

## 3) Listar documentos
Por tipo:
```bash
digilib list --group type
```
Por ano:
```bash
digilib list --group year
```

## 4) Renomear
```bash
digilib rename --id 3 --new-title "Novo Título"
```

## 5) Remover
```bash
digilib remove --id 3
```

## 6) Menu de contexto (interativo)
```bash
digilib menu
```
Permite executar as operações acima usando um menu textual.

## Boas práticas
- Use títulos significativos.
- Sempre informe o ano correto de publicação.
- Faça backup periódico do diretório `repository/`.
