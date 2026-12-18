# caixa-de-testes

Repositório **público de testes** para validar o fluxo de agentes de programação (ramo → pull request → revisão humana).

- Contém **apenas código fictício e dados sintéticos**.
- **Nunca** colocar aqui código proprietário, documentos internos, prompts, dados de clientes ou credenciais.
- A `main` é protegida: só entra por pull request aprovado pelo CODEOWNER, e só um humano junta.

## Rodar os testes

```bash
python3 -m unittest discover -s tests -v
```
