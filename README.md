# Árvore genealógica

Uma árvore genealógica portuguesa numa só página, até à 11.ª geração. Foi feita com a ajuda de IA, a ler registos antigos da igreja.

**Ver o site:** https://danielflopes.github.io/arvore-genealogica/

## O que tem

- **Árvore:** toca numa pessoa e sobe para os pais. Os dados dela (datas, terra, profissão, curiosidades, irmãos e familiares) aparecem por baixo.
- **Leque:** um anel por geração.
- **Mapa:** as terras da família.
- **Terras, Profissões, Curiosidades e Gerações.**
- **Documentos analisados** (no fim da página): os livros e as fontes.
- **Como foi feito** (no fim da página): o método e um texto pronto para dar a uma IA.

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
2. No site, abre "Como foi feito (e como repetir com uma IA)".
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
| `col` | irmãos da pessoa e os descendentes deles: `{r:"Irmão", n:"Nome", b:"data", d:"data", p:"terra", t:"nota", s:"D", kids:[filhos]}`. O grau de primo é calculado pela geração. `x:1` = morreu em criança; `u:1` = não se sabe qual dos irmãos é. De pessoas vivas, só nome e parentesco. |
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
- Os textos do topo, o título e as secções "Documentos analisados" e "Como foi feito".

## Instruções para IA

### Para pesquisar a família

Copia este texto, troca o que está entre [parênteses retos] e cola numa IA que abra páginas na internet e veja imagens.

```text
Quero que faças a minha árvore genealógica em Portugal. Responde em português simples.

O QUE SEI
- Os meus pais: [nomes, ano e terra]
- Os meus avós: [nomes dos avós, datas de nascimento]
- Terras da família: [freguesia], [concelho], [distrito]
- Outras coisas que se contam em casa: [emigração, profissões, alcunhas]

COMO PROCURAR
1. Para cada freguesia, encontra a lista de livros em tombo.pt (cada uma tem um endereço tombo.pt/f/CODIGO). Cada livro liga ao DigitArq: digitarq.arquivos.pt/fileViewer/ID_DO_LIVRO.
2. Sobe uma geração de cada vez. O batismo diz os pais e os avós. O casamento diz a idade, a terra e os pais dos noivos. As notas à margem podem dizer o casamento e a morte. O óbito ajuda a confirmar.
3. Lê primeiro as margens de muitas páginas. Lê o texto todo só nos registos que podem ser os certos.
4. O registo civil (a partir de 1911) só chega aos arquivos ao fim de 100 anos. Para esses casos, diz-me o que devo perguntar à família ou pedir à Conservatória.
5. Se uma pessoa veio de outra terra, procura os livros dessa terra. Se não há casamento na freguesia do noivo, procura na da noiva.
6. Outras fontes: índice de passaportes do teu distrito, FamilySearch, e árvores online (Geneall, Geneanet) só como pistas.

COMO VER AS IMAGENS DO DIGITARQ (sem conta)
1. Pede GET https://digitarq.arquivos.pt/api/rdigital/ID_DO_LIVRO?fromIndex=I&max=1
   A resposta é JSON. "total" é o número de imagens e "results"[0]."id" é o número da imagem I (começa em 0). Faz um pedido por cada índice.
2. Pede GET https://digitarq.arquivos.pt/rdigital/dissemination?fileId=ID
   A resposta é uma imagem JPEG (mesmo que o cabeçalho diga outro tipo).
3. Se der erro 500 ou vier uma página HTML, espera um pouco e repete.
4. Não assumas que os números das imagens são seguidos, nem que as páginas estão por ordem. Confirma o número da folha e as datas.
5. Para ler letra antiga, usa a imagem com cerca de 1600 píxeis, ou recorta e amplia a parte que interessa. Não faças muitos pedidos ao mesmo tempo.

PASSAPORTES (distrito de Aveiro, 1882 a 1966)
- Página: https://archive.org/details/PT-ADAVR-AC-GCAVR-H-D-INDICE
- Descarrega o ficheiro de texto que acaba em _djvu.txt (cerca de 39 MB) em https://archive.org/download/PT-ADAVR-AC-GCAVR-H-D-INDICE/
- Antes de procurar, junta as palavras cortadas com hífen no fim da linha e troca espaços e mudanças de linha repetidos por um só espaço.
- A data de cada entrada é a "AAAA-MM-DD PT/ADAVR" mais próxima. Confirma que é a da mesma entrada.
- O texto vem de leitura automática e tem erros. Procura também por apelido e por freguesia.

REGRAS DE PROVA
- Marca cada facto: D (vi o documento), Fam (disse a família) ou H (hipótese).
- Uma ligação de pai e filho só é D se um registo disser o nome das duas gerações.
- Nomes iguais não chegam. Árvores online e índices são pistas, não provas.
- Não inventes nomes, datas, ligações nem códigos de livros. Se não consegues ler, diz que não consegues.
- Para cada facto, indica o livro, a imagem e o endereço.
- Regista também as pesquisas sem resultado.
- Guarda uma só lista do que falta procurar.
- Guarda as imagens importantes com nomes claros (terra, tipo, ano, nome).
- No fim, faz uma segunda revisão das ligações prováveis, lendo outra vez as imagens.
- Não publiques dados de pessoas vivas sem autorização.

COMEÇA por dizer que freguesias e livros vais ver, e por que ordem. Depois avança geração a geração.
```

### Para mudar o site (IA que trabalha neste repositório)

- O site é só o `index.html`. Não há build nem dependências para instalar.
- Os dados estão em `var T`. Lê a tabela de campos acima e mantém o mesmo formato.
- Cada facto novo leva a certeza em `s`: `"D"`, `"F"` ou `"H"`. Não inventes nada.
- Uma terra nova precisa de coordenadas em `var COORD`, para aparecer no mapa.
- Onde vive um primo: campo `onde` na pessoa (só terra ou região, nunca moradas). Uma terra nova também vai para `var LUGARES`.
- Não publiques dados novos de pessoas vivas sem autorização. Não apagues pessoas nem factos sem pedirem.
- Antes de publicar, abre a página num ecrã de telemóvel (375px) e confirma que não há erros na consola.
- Escreve em português simples.

## Skill de pesquisa

O método completo está em [`skills/pesquisa-genealogica`](skills/pesquisa-genealogica/SKILL.md): como procurar, ler e provar cada registo. Para o usar no Claude, descarrega a pasta e junta-a aos teus skills. Noutra IA, cola o texto do `SKILL.md`.

## Privacidade

O site é público. Não ponhas dados de pessoas vivas sem a autorização delas.
