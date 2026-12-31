---
name: pesquisa-genealogica
description: "Método de pesquisa da árvore genealógica: achar e ler registos antigos, provar ligações, marcar a certeza e guardar resultados. Usar ao procurar ou rever antepassados e familiares."
---

# Pesquisa genealógica

Objetivo: subir uma geração de cada vez, com registos lidos na imagem e a certeza escrita ao lado de cada facto. Uma árvore pequena e provada vale mais do que uma grande e adivinhada.

## Regras fixas

1. **Modelo:** a pesquisa e a leitura de registos fazem-se sempre com Sonnet. Opus só para planear. Não uses Opus nem Fable para pesquisar, a não ser que a pessoa o peça.
2. **Só fontes grátis.** Não proponhas certidões pagas. Se só uma conservatória tiver a resposta, sugere um pedido de consulta, feito pela pessoa.
3. **Nomes iguais não chegam** para ligar duas pessoas.
4. **Árvores online e índices são pistas**, nunca prova.
5. **Não inventes** nomes, datas, ligações nem códigos de livros. O que não se lê fica "não lido". Se a imagem não abriu, não há leitura.
6. **Vai devagar nos arquivos:** no máximo 3 downloads ou leituras ao mesmo tempo, somando todos os agentes. Se o site bloquear, para e diz.
7. **Palavras-passe:** não as escrevas. Abre a página de entrada e pede à pessoa que entre.

## Antes de começar

Guarda as notas numa pasta `pesquisa/`. Se a árvore for pública, essa pasta fica fora do repositório.

1. Lê `pesquisa/RETOMA.md`, se existir, e começa pelo próximo passo que lá está.
2. Lê as notas do ramo em `pesquisa/` (`ramo-*.md`, `revisao-*.md`). Vê o que já se sabe, o que já deu zero e o que já foi refutado.
3. Escolhe o alvo. Se a pessoa não pediu um, começa pela **ligação fraca que segura mais antepassados**: para cada ligação que não está Confirmada, conta quantas pessoas cairiam com ela.
4. Escreve o alvo numa frase: que pessoa, que registo, que freguesia, que anos.
5. Se faltar um dado que só a família sabe, pergunta-o e continua com o resto.

## Como procurar

1. **Parte do que a família sabe:** nomes, datas, terras, alcunhas, quem emigrou.
2. **Encontra o livro** em `tombo.pt/f/<código da freguesia>`. Cada livro liga ao DigitArq.
3. **Segue os registos que dão mais:**
   - Batismo: pais e, muitas vezes, os quatro avós.
   - Casamento: idade, terra e pais dos noivos.
   - Notas na margem: casamento e morte.
   - Óbito: ajuda a confirmar.
4. **Lê primeiro as margens**, que costumam ter número, lugar e nome. Lê o texto todo só nos candidatos.
5. **Se não estiver lá:** alarga os anos (as idades declaradas falham), tenta a freguesia da noiva e depois as vizinhas.
6. **Emigrantes:** índice de passaportes do distrito, por apelido e por freguesia. O texto é automático e tem erros.
7. **Limite dos 100 anos:** o registo civil começa em 1911 e só chega aos arquivos cerca de 100 anos depois. Para datas mais recentes, o caminho é a família ou a conservatória.
8. **Quando encravar:** uma pessoa de cada vez. Procura irmãos, padrinhos e outros casamentos da mesma família.

## Antes de escrever "não encontrei"

Um zero só conta depois deste teste:

1. **Pesquisa de controlo:** procura, no mesmo livro e da mesma maneira, um registo que sabes que lá está. Se também não aparecer, o problema é a pesquisa. Num livro sem nenhum registo conhecido, confirma as datas no princípio, no meio e no fim do intervalo.
2. **Imagens:** confirma que viste todas as do intervalo, as duas metades de cada imagem dupla e os registos que passam para a página seguinte.
3. **Nomes:** tenta grafias antigas e trocas comuns (José/João, Manuel/Manoel), e procura também pelos pais.
4. **Livro:** as datas do título podem estar erradas ou ter falhas. Vê se há outra cópia, outro arquivo ou o FamilySearch.

Escreve o resultado como **zero firme** (tudo visto e controlo positivo) ou **zero fraco** (só margens, imagens em falta, letra difícil ou sem controlo). Um zero fraco volta à lista de pistas. Nunca escrevas "não existe".

## Como ler as imagens do DigitArq

Funciona sem conta:

1. `GET https://digitarq.arquivos.pt/api/rdigital/<ID_DO_LIVRO>?fromIndex=I&max=1` devolve JSON. `total` é o número de imagens e `results[0].id` é o número da imagem I, a contar do 0.
2. `GET https://digitarq.arquivos.pt/rdigital/dissemination?fileId=<ID>` devolve o JPEG.
3. Erro 500 ou página HTML: espera e repete.
4. Os números das imagens nem sempre são seguidos e os livros podem ser mistos. Confirma sempre a data no próprio assento.
5. Lê a cerca de 1600 píxeis, ou recorta e amplia. Roda a imagem se vier deitada.

Se puderes correr programas, há dois na pasta `scripts/` deste skill:

- `python3 -I scripts/dlbook.py <ID_DO_LIVRO> <pasta>` traz um livro (precisa de Pillow).
- `bash scripts/margens.sh <pasta> <pasta de saída>` junta as margens de 10 páginas por imagem (precisa de ImageMagick).

## Segunda leitura às cegas

Faz-se antes de marcar Confirmado numa ligação nova da linha direta, e sempre que a letra é difícil.

1. Outro Sonnet, numa conversa ou agente novo, recebe só a imagem, com um nome de ficheiro neutro. Não lhe digas os nomes esperados nem a primeira leitura.
2. Pede a transcrição tal como está, com `[?]` nas dúvidas.
3. Compara nomes, datas, lugares e parentescos. Onde diferem, volta à imagem.
4. Se a dúvida ficar, marca Em dúvida. Duas leituras iguais ajudam, mas podem errar as duas.

Se não puderes lançar outro leitor, escreve "uma só leitura" na nota.

## Certeza

Marca cada facto e cada ligação, sempre com a fonte:

| Etiqueta | Quando usar |
|---|---|
| **Confirmado** | Registo lido na imagem. Numa ligação pai-filho, um só registo nomeia as duas gerações. |
| **Provável** | Vários dados independentes batem (pais, lugar, idade), mas nenhum registo fecha a ligação. |
| **Só índice** | Vem de um índice, catálogo ou transcrição; a imagem ainda não foi vista. |
| **Em dúvida** | Leitura incerta, ou registos que se contradizem. |
| **Hipótese** | Ideia por testar, ou ligação só por nomes. |
| **Refutado** | Testado e errado. Não apagues: escreve porquê, para ninguém repetir. |
| **Família** | Dito pela família, sem documento. |

Cópias do mesmo registo contam uma só vez.

No site usam-se as letras D (documento), Fam (família) e H (hipótese). Só o que foi lido na imagem leva D. As outras etiquetas ficam nas notas.

Separa sempre duas perguntas: o que diz o registo, e se a pessoa do registo é mesmo a nossa. A primeira pode estar Confirmada e a segunda ser só Provável.

Se dois registos se contradizem, guarda as duas versões com as fontes. Não escolhas a que dá mais jeito.

## Armadilhas: vê antes de ligar duas pessoas

- **Bebé que morre:** o irmão seguinte recebe muitas vezes o mesmo nome. Procura mais batismos do mesmo casal.
- **Pai e filho com o mesmo nome:** se a mulher não bate, pensa primeiro em duas gerações ou num segundo casamento.
- **Casais com nomes iguais** na mesma terra: separa-os pelos pais, lugar, ofício e datas.
- **Apelidos que mudam:** podem vir da mãe, da avó ou do padrinho. "de Jesus" e "da Conceição" variam muito.
- **Letras parecidas:** José/João, Ferreira/Pereira, sessenta/setenta. Amplia a palavra que decide.
- **Registo do lado:** confirma que o nome, a data e os pais são todos do mesmo assento.
- **Batismo não é nascimento:** guarda as duas datas.
- **Datas impossíveis:** mãe com mais de 45 anos, filho nascido depois de a mãe morrer, mais de 60 anos entre gerações.
- **Padrinhos com nomes iguais aos da família** não provam parentesco. Só conta se o registo o disser.
- **Pai incógnito:** lê a margem e o fim do assento, que às vezes o nomeiam.
- **Fonte circular:** uma árvore online pode ter copiado a nossa. Não é uma segunda prova.

## Guardar

- **Notas:** um ficheiro por ramo. Para cada achado: freguesia, tipo e anos do livro, imagem, número do assento, data, o que diz e a certeza.
- **Pesquisas sem resultado:** livro, anos, imagens vistas, o que se procurava, o controlo usado, zero firme ou fraco, e o que ficou por ver.
- **Pistas abertas:** uma só lista, em `pistas-abertas.md`, por prioridade, com o próximo passo de cada uma.
- **Imagens dos registos:** nome claro com terra, tipo, ano e pessoa, por exemplo `freguesia-batismo-maria-1875.jpg`.

### Nota "onde parei"

No fim de cada sessão, atualiza `pesquisa/RETOMA.md`. Cabe num ecrã e tem uma secção por ramo:

- última coisa feita;
- livro e imagem onde paraste;
- **um** próximo passo;
- o que só a pessoa pode fazer;
- o que não vale a pena repetir.

Lê o ficheiro de novo antes de gravar e muda só a secção do teu ramo, porque outras conversas também o podem usar.

## Rever

Depois de uma ronda, relê as ligações que não estão Confirmadas, a começar pelas que seguram mais antepassados:

1. Abre outra vez a imagem original, sem partir da leitura anterior.
2. Pergunta o que faria cair a ligação e procura isso.
3. Faz uma tabela: ligação, antes, depois, fonte, notas.
4. Sobe ou desce a certeza conforme o que leste. Descer também é um bom resultado.
5. Se uma leitura mudou, revê tudo o que dependia dela.

## Publicar

Não publiques dados de pessoas vivas sem a autorização delas. Este método não muda o design do site.

## Responder à pessoa

Português simples e curto. Começa pelo que se descobriu, com a certeza e a fonte. Junta um facto curioso, se houver, e um só próximo passo. Se não se encontrou nada, diz onde se procurou e o que falta ver.

---

Algumas ideias de verificação foram adaptadas de [genealogia-portuguesa](https://github.com/sipearba-byte/genealogia-portuguesa), de Simão Barros (licença MIT).
