# Futsal360 — V1.0
Central independente de informações de futsal, mobile first. Interface inspirada no protótipo azul-marinho e dourado fornecido. Sem chat, conta, favoritos, notificações ou cadastro. Tema claro/escuro salvo somente no navegador.

## Executar
Na pasta que contém index.html: `py -m http.server 8000 --bind 127.0.0.1`. Abra http://localhost:8000. Não precisa instalar dependências.

## Dados
A distribuição local usa data/local.json (coleta 10–11/12/2026). A distribuição pública usa data/public.json, dados inteiramente sintéticos. Não publique a base real sem autorização para redistribuição. A base real não é atualizada automaticamente. Jogos antigos sem placar não são considerados futuros. Classificação geral preservada da fonte; sem inferência de regras oficiais. Escudos são iniciais ilustrativas, não marcas oficiais.

## Atualização local
Depois de atualizar os CSVs da Silver com os extratores existentes, compacte-os e execute `py pipeline/export.py caminho/do/silver.zip`. O exportador gera data/local.json. A data de coleta é lida dos nomes dos arquivos, não da data de execução. O orquestrador de coleta e GitHub Actions ainda não estão implementados.

## GitHub Pages
Use apenas o pacote PUBLICO. Crie o repositório futsal360, publique e em Settings > Pages selecione Deploy from a branch, main, /(root). A pasta com index.html deve ser a raiz. O modo público não contém os dados reais. Não há integração com contas nem backend. Fotos/vídeos e rankings especiais foram adiados até existir uma fonte verificável e autorização apropriada.
