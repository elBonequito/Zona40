# Zona 40 — V05 Alpha
Além das quatro linhas. Assistente esportivo independente, mobile first, sem IA generativa e sem backend em produção.

## Rodar localmente
Extraia o ZIP, abra a pasta que contém `index.html` no terminal e execute:

```bash
py -m http.server 8004 --bind 127.0.0.1
```

Abra http://localhost:8004. Não abra o HTML diretamente. Não é necessário instalar pacotes Python ou Node para executar o site.

## V05
- Complementos temporais curtos (ex.: “E neste mês?”) recuperam a última consulta de agenda ou jogos restantes, mantendo os filtros resolvidos.
- Retrospecto apresenta vitórias, empates, derrotas e gols de cada equipe.
- Exportação TXT contém perguntas, respostas e diagnóstico: intenção, filtros resolvidos, recuperação de consulta, período quando aplicável, contagem de linhas e, para algumas consultas, contagem de registros. Não é telemetria remota.
- Botão Compartilhar usa o compartilhamento nativo ou copia o endereço. Um endereço localhost não é acessível a outras pessoas: compartilhe o endereço publicado.
- Histórico e contexto ficam no navegador; Nova conversa os limpa. Não há cadastro.
- Alpha é uma versão experimental; não é serviço oficial nem agenda em tempo real. A interpretação ainda é determinística, não um modelo semântico treinado. O PWA é preliminar (cache do código; dados offline completos e ícones ainda pendentes).

## Dados e publicação
Existem duas distribuições distintas. O pacote **LOCAL** possui a base real coletada em 10–11/12/2026, para uso privado. Não envie esse ZIP, `data/local.json`, CSVs, HTMLs brutos ou tokens ao repositório público. O .gitignore não remove dados já versionados. O pacote **PUBLICO** contém exclusivamente uma base sintética com clubes, competições, placares e ginásio fictícios. Ele permite que terceiros testem a interface sem depender de autorização sobre os dados da Federação. A publicação da base real depende de autorização adequada para redistribuição; a atualização automática pela fonte ainda não foi implementada. Dados demonstrativos não representam partidas oficiais.

## Publicar a edição PUBLICO via GitHub Desktop
1. Extraia somente o ZIP PUBLICO em uma nova pasta `zona40`.
2. No GitHub Desktop, crie um repositório local nessa pasta (os arquivos devem ficar na raiz, junto ao index.html). Faça o commit inicial.
3. Escolha Publish repository, desmarque Keep this code private e publique.
4. No GitHub, abra Settings > Pages. Em Build and deployment, escolha Deploy from a branch, selecione `main` (ou a branch publicada) e `/(root)`, e salve.
5. Após o deploy, abra a URL exibida na área Pages. O endereço usual é `https://SEU-USUARIO.github.io/zona40/`. O botão Compartilhar pode então enviar o link aos testadores.
6. Para atualizar, faça commit e Push origin pelo GitHub Desktop. Não misture a edição LOCAL com a PUBLICO.

## Testes
Com Node.js instalado, execute `npm test` (sem npm install). O pacote LOCAL inclui testes com a base real e o PUBLICO, testes com a base fictícia. O deploy e os testes em navegadores reais são etapas pendentes. A classificação geral da base real é o retrato coletado, não necessariamente a classificação final. O aproveitamento usa a referência de 3 pontos por jogo; datas inferidas pela temporada. Partidas antigas sem placar não são automaticamente futuras. Escudos, dados pessoais de atletas e URLs de súmulas não estão na base de chat.

## Licenciamento
O código e os dados são coisas distintas. Nenhuma licença sobre dados de terceiros é concedida aqui. Escolha uma licença de código com a qual concorde antes de abrir o repositório como software livre.
