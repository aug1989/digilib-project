# Relatório de Testes e Feedback — Digilib
**Data:** 02-11-2025
Autor: Alexandre Augsuto Chizzali

## 1. Escopo testado
- [x] Listagem por tipo
- [x] Listagem por ano
- [x] Adição de documentos
- [x] Renomear por ID
- [x] Remover por ID
- [x] Menu interativo

## 2. Ambiente
- SO: Google Colab (Python 3.12)
- Python: (Python 3.12)
- Dependências: pytest

## 3. Casos de teste (resumo)
1. `add` copia arquivo para `repository/<ANO>/<TIPO>/` e registra no `catalog.json`.
2. `list --group type` agrupa corretamente por extensão/typemime.
3. `rename --id` altera o título e o nome do arquivo no disco.
4. `remove --id` apaga o arquivo e a entrada do catálogo.
5. `menu` aceita entradas válidas e retorna ao loop.

## 4. Resultados
- Testes automatizados: `pytest` → todos passaram.

## 5. Feedback de bibliotecários
**Coleta:** entrevistas rápidas (5–10 min), formulário com 5 perguntas.

**Resumo do feedback (exemplo):**
- Navegação simples e direta.
- Desejo de exportar listagens para CSV.
- Preferência por confirmação antes de remoções.

**Ajustes incorporados**
- Confirmação adicional no comando `remove` e no `menu`.
- Mensagens mais claras no `list`.
- (Opcional) Saída `--csv` no `list` em versões futuras.

## 6. Próximos passos
- Exportar relatórios para CSV/JSON.
- Tagging por área/curso.
- Validação de metadados com DOI/ISBN.
