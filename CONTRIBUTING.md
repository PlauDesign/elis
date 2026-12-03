# Como contribuir

Obrigado por querer melhorar a ELiS. Este repositório guarda a fonte ELiS e o guia publicado em [elis-libras.com.br](https://elis-libras.com.br).

*English: issues and pull requests in English are welcome too. The guide and most of the discussion are in Portuguese.*

## Antes de começar

- **Problema na fonte** (um visografema com desenho errado, uma sequência que não se liga, um programa que não aplica as regras da fonte): abra uma issue com o modelo "Problema na fonte". Diga o programa, a versão e o sistema operacional, e mande uma captura de tela com o texto que você digitou.
- **Problema no site** (texto, tradução, acessibilidade, algo que não funciona no navegador): use o modelo "Problema no site".
- **Dúvida sobre a escrita ELiS**: a referência é o trabalho de Mariângela Estelita Barros. O guia resume o sistema, mas não substitui a obra original.
- Para mudanças grandes, abra uma issue antes do pull request para combinar o caminho.

## Rodar o projeto

Use Node 20 ou mais novo e Python 3.12.

```bash
npm install
npx playwright install chromium
python3 -m pip install -r requirements.txt
npm test
```

`npm test` roda os testes do gerador de traduções, os testes dos arquivos de fonte e os testes de navegador com Playwright.

As fontes de texto do site (Odisseia e Compasso) são comerciais e não fazem parte do repositório. Sem elas, o site usa as fontes de reserva do sistema, e os testes levam isso em conta.

## Como mudar o site

1. Escreva ou ajuste um teste que descreva o resultado esperado e confirme que ele falha.
2. Faça a mudança mínima para o teste passar.
3. Rode `npm test`.

- A página principal é `dist/index.html`, em português. `dist/en.html` e `dist/es.html` são geradas por `npm run build`; não edite essas páginas à mão.
- Todo texto novo precisa de tradução para inglês e espanhol em `i18n/strings.json`. O build falha se faltar alguma.
- Textos criados pelos scripts ficam em `dist/i18n.js`, envolvidos em `T('...')`.

## Como mudar a fonte

Os arquivos publicados ficam em `fonts/ttf/` e `fonts/webfonts/`. O site usa as mesmas WOFF2, copiadas em `dist/fonts/`.

- Toda versão nova muda o número em todos os arquivos, ganha uma entrada no `FONTLOG.txt` e um pacote novo, gerado com `python3 scripts/pacote.py`.
- Mudanças de desenho precisam passar pela autora do sistema ELiS. Descreva no pull request o que mudou e por quê.
- Versões modificadas distribuídas fora deste projeto não podem usar o nome reservado "ELiS" (veja [OFL.txt](OFL.txt)).

## Pull requests

- Abra o pull request contra `main`. A branch `staging` publica uma prévia em elis-libras.com.br/staging/ para a equipe revisar.
- O CI precisa passar. A `main` só aceita mudanças por pull request.
- Ao contribuir, você concorda em licenciar sua contribuição à fonte sob a [SIL Open Font License 1.1](OFL.txt).

## Conduta

Este projeto segue o [Código de Conduta](CODE_OF_CONDUCT.md).
