# Como contribuir

## Fluxo de trabalho: GitHub Flow (ver ADR-0002)

Regra principal: **nunca fazer push direto para `main`**.
Todas as alterações entram por Pull Request.

1. Atualizar `main` e criar um branch:
```bash
   git switch main
   git pull
   git switch -c feat/<descricao>
```
   Prefixos: `feat/`, `fix/`, `docs/`, `chore/`, `test/`
2. Fazer commits pequenos seguindo Conventional Commits.
3. Enviar o branch e abrir um Pull Request:
```bash
   git push -u origin feat/<descricao>
   gh pr create --fill
```
4. O outro membro revê o PR e faz merge.
5. Apagar o branch depois do merge:
```bash
   git switch main
   git pull
   git branch -d feat/<descricao>
```

Código gerado por agentes de IA segue exatamente o mesmo processo.

## Mensagens de commit (Conventional Commits)

Formato: `<tipo>: <descrição curta no imperativo>`

Exemplos:
- `feat: adicionar comando pes-harness new`
- `fix: corrigir caminho do template`
- `docs: adicionar ADR sobre o uso de uv`
- `test: testar geração de projeto vazio`
- `chore: configurar ruff`

## Versões

Semantic Versioning (`vMAJOR.MINOR.PATCH`), com tags anotadas:

```bash
git tag -a v0.1.0 -m "CLI mínima e template base"
git push origin v0.1.0
```