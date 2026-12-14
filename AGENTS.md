# pdv-local: instruções do projeto

Escopo: `D:/PROJETOS CLAUDE/01_PROJETOS/pdv-local`. Não altere projetos vizinhos, dados reais ou serviços externos por associação.

Stack documentada/observada em 08/11/2026: Electron 33, better-sqlite3, HTML/CSS/JS. Confirme versões e contratos nos arquivos atuais antes de editar.

## Estrutura e fontes

- README:3,17-19: PDV local com SQLite e IPC Electron; :41 banco em diretório de dados do usuário.
- package.json:7-8 apenas start/dev; package-lock presente.

Fontes locais: `README.md`, `package.json`.

## Comandos identificados

São referências, não uma autorização para executá-los. Inspecione o script e seus efeitos antes de rodar. Comece por testes direcionados.

- `npm start`
- `npm run dev`

## Cuidados e limites da evidência

Os itens abaixo registram riscos, contratos documentados e limites da inspeção desta migração. Limites da inspeção não são novas proibições permanentes para tarefas futuras explicitamente autorizadas; confirme o escopo e preserve as aprovações para dados sensíveis e efeitos externos.

- Executar app pode abrir/manipular banco real do usuário; definir dados de teste.

## Memória sob demanda

Leia `.codex/claude-context.md` apenas quando a tarefa depender de decisões anteriores ou de uma preferência deste projeto. Não leia as memórias de outros projetos.
