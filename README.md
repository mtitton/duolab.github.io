# Duolab — site institucional

Site oficial: https://duolabdigital.com.br/

Contato comercial: contato@duolabdigital.com.br

Suporte: suporte@duolabdigital.com.br

## Desenvolvimento
Site estático HTML, CSS e JavaScript. Execute `python3 -m http.server 8000` no macOS ou `py -m http.server 8000` no Windows.

## Publicação
A branch main dispara o workflow de deploy SFTP para a Locaweb, usando os Secrets FTP_SERVER, FTP_USERNAME e FTP_PASSWORD. O acesso SSH deve estar habilitado no painel da hospedagem durante a execução (janela de três horas). A chave do servidor é validada antes da autenticação. O GitHub Pages permanece como alternativa.

## Personalização
Produtos e links das lojas em apps.js; estilo em style.css; contatos em index.html e contact.js; capturas reais em assets/screenshots. O formulário comercial encaminha a mensagem ao WhatsApp, sem backend próprio.

## V5
Páginas estáticas de serviços e portfólio com URLs próprias e metadados individuais. Atualize sitemap.xml ao adicionar rotas. O deploy inclui explicitamente os diretórios públicos. A página 404 personalizada na Locaweb depende do suporte a ErrorDocument. O Analytics mantém a coleta opcional por consentimento.
