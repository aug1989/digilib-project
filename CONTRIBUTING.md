# Guia de Contribuição

Obrigado por contribuir!

## Workflow básico (Git/GitHub)
1. Fork do repositório e `git clone` no seu ambiente.
2. Crie um branch para sua mudança:
   ```bash
   git checkout -b feat/minha-melhoria
   ```
3. Faça commits pequenos e descritivos (use português claro e no imperativo):
   ```
   feat(cli): adiciona subcomando 'menu' interativo
   fix(catalog): corrige path relativo na remoção
   docs(readme): inclui exemplos de uso
   ```
4. Sincronize seu fork se necessário:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```
5. Envie seu branch:
   ```bash
   git push origin feat/minha-melhoria
   ```
6. Abra um **Pull Request** explicando o contexto, o "antes/depois" e evidências (prints, logs de testes).

## Convenções
- Estilo PEP8.
- Funções e módulos com docstrings.
- Cobertura mínima de testes para novas funções.
- Atualize documentação quando necessário.
