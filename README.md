# Árvore genealógica

Uma árvore genealógica portuguesa numa só página, até à 11.ª geração. Foi feita com a ajuda de IA, a ler registos antigos da igreja.

**Ver o site:** https://danielflopes.github.io/arvore-genealogica/

## O que tem

- **Árvore:** toca numa pessoa e sobe para os pais.
- **Leque:** um anel por geração.
- **Mapa:** as terras da família.
- **Terras, Profissões, Curiosidades e Gerações.**
- **Documentos analisados** (no fim da página): as fontes, o método e um texto pronto para dar a uma IA.

## Certeza da informação

- **D:** visto em documento.
- **Fam:** dito pela família.
- **H:** hipótese.

Uma ligação de pai e filho só está confirmada se um registo disser o nome das duas gerações. A informação pode ter erros.

## Fontes

- Registos paroquiais (batismos, casamentos, óbitos) em [tombo.pt](https://tombo.pt/) e [DigitArq](https://digitarq.arquivos.pt/).
- Passaportes: [índice de Aveiro, 1882 a 1966](https://archive.org/details/PT-ADAVR-AC-GCAVR-H-D-INDICE) e [FamilySearch](https://www.familysearch.org/search/collection/1923672).
- A família.
- [Geneall](https://geneall.net/pt/) e [Geneanet](https://pt.geneanet.org/), só como pistas.

## Como fazer a tua

### 1. Pesquisar

1. Aponta o que a família sabe: nomes, datas e terras dos pais e avós.
2. No site, abre "Documentos analisados" e depois "Como foi feito".
3. Carrega em **Copiar**, preenche o que está entre [parênteses retos] e cola numa IA que abra páginas na internet e veja imagens.

### 2. Publicar

1. Faz um **fork** deste repositório no GitHub.
2. Muda os dados no `index.html` (ou pede à IA para o fazer).
3. No GitHub, vai a **Settings > Pages** e escolhe **Deploy from a branch**, ramo `main`, pasta `/ (root)`.
4. O site fica em `https://O-TEU-NOME.github.io/arvore-genealogica/`.

Não precisa de instalar nada. Para testar, abre o `index.html` no browser.

### 3. O que mudar no `index.html`

- `var T = P(...)`: a árvore. Cada pessoa é `P("Nome", {...})`.

| Campo | O que é |
| --- | --- |
| `b` / `d` | data de nascimento / morte |
| `p` | terra |
| `j` | profissão |
| `s` | certeza: `"D"`, `"F"` (família) ou `"H"` |
| `sibs` | irmãos e outros familiares (lista de texto) |
| `cur` | curiosidades (lista de texto) |
| `anc` | os pais (lista com duas pessoas) |
| `unk: 1` | por descobrir |

Exemplo:

```js
var T = P("Eu", {root:1, anc:[
  P("Nome do pai", {b:"1960", p:"Terra", s:"F"}),
  P("Nome da mãe", {s:"F"})
]});
```

- `var COORD`: coordenadas das terras, para o mapa.
- `var ANOS`: anos aproximados de cada geração.
- Os textos do topo, o título e a secção "Documentos analisados".

## Privacidade

O site é público. Não ponhas dados de pessoas vivas sem a autorização delas.
