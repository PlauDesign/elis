# ELiS

Fonte tipográfica para a ELiS, a Escrita das Línguas de Sinais criada por Mariângela Estelita Barros, e o guia interativo publicado em [elis-libras.com.br](https://elis-libras.com.br).

A fonte é desenhada pela [Plau](https://plau.design) e distribuída gratuitamente sob a [SIL Open Font License 1.1](OFL.txt).

**[Baixar a ELiS 2.005](https://elis-libras.com.br/downloads/ELiS-Libras%202.005.zip)** · [Guia de uso](https://elis-libras.com.br) · [Releases](https://github.com/PlauDesign/elis/releases) · [English](#english)

## A fonte

Quatro estilos (Regular, Negrito, Itálico e Negrito Itálico), em dois formatos:

| Pasta | Formato | Para quê |
| --- | --- | --- |
| [`fonts/ttf/`](fonts/ttf) | TTF, família "ELiS" | Instalar no computador (Windows e Mac) e usar em qualquer programa |
| [`fonts/webfonts/`](fonts/webfonts) | WOFF2, família "ELiS 26" | Sites |

O pacote de download junta os dois formatos, a licença e o [guia de instalação](fonts/README.md). As mudanças de cada versão estão no [FONTLOG.txt](FONTLOG.txt).

A fonte usa alternativas contextuais do OpenType: o sublinhado que liga os visografemas muda de forma no início, no meio e no fim de uma sequência enquanto você digita.

### Licença

Você pode usar, estudar, modificar e redistribuir a fonte, inclusive em trabalhos comerciais, nos termos de [OFL.txt](OFL.txt). Não pode vender a fonte sozinha, e versões modificadas não podem usar o nome reservado "ELiS".

Os textos, as imagens e o código do site são © Plau.

### Créditos

- Sistema de escrita ELiS: Mariângela Estelita Barros (UFG)
- Desenho tipográfico: Ana Laura Ferraz e Rodrigo Saiani, Plau
- Engenharia tipográfica: Rodrigo Saiani
- Primeira fonte ELiS (2010): William Dimas

A história completa está em [elis-libras.com.br/historia.html](https://elis-libras.com.br/historia.html).

## O site

Site estático, sem build de front-end. O que é publicado fica em `dist/`.

```bash
npm install
npx playwright install chromium
python3 -m pip install -r requirements.txt
npm test
```

Use Node 20 ou mais novo e Python 3.12. `npm run build` regenera as páginas em inglês e espanhol depois de mudar `dist/index.html` ou `i18n/strings.json`. `npm run package` refaz o pacote de download a partir de `fonts/`.

O site é composto em Odisseia e Compasso, fontes comerciais da Plau que não fazem parte deste repositório nem da licença aberta. Em uma cópia local, o site aparece com as fontes de reserva do sistema, e os testes levam isso em conta.

## Contribuir

Achou um problema na fonte ou no site? Abra uma [issue](https://github.com/PlauDesign/elis/issues/new/choose). Para mandar uma mudança, leia o [guia de contribuição](CONTRIBUTING.md). Falhas de segurança vão pela [política de segurança](SECURITY.md). Todo mundo segue o [Código de Conduta](CODE_OF_CONDUCT.md).

---

## English

ELiS is a typeface for ELiS (Escrita das Línguas de Sinais), the writing system for sign languages created by Mariângela Estelita Barros. It is designed by [Plau](https://plau.design) and released for free under the [SIL Open Font License 1.1](OFL.txt). The interactive guide, in Portuguese, English and Spanish, is at [elis-libras.com.br/en.html](https://elis-libras.com.br/en.html).

- **Download:** [ELiS 2.005](https://elis-libras.com.br/downloads/ELiS-Libras%202.005.zip), or the files in [`fonts/ttf/`](fonts/ttf) (desktop) and [`fonts/webfonts/`](fonts/webfonts) (web).
- **Changes:** [FONTLOG.txt](FONTLOG.txt).
- **Issues and pull requests** are welcome in English. See [CONTRIBUTING.md](CONTRIBUTING.md).
