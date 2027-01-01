# Como publicar um texto novo
1. Crie `fonte/conteudos/endereco-do-texto.html`, no mesmo formato dos outros (primeira linha em JSON, depois `---`, depois o texto).
2. Faça as imagens (seção 11 do manual). Rode `python3 -I fonte/revisar.py` e depois `python3 -I fonte/construir.py`. A lista de conteúdos, o "leia também" e o sitemap se atualizam sozinhos.
3. Envie para `main`. O Cloudflare publica em cerca de 1 minuto.

A página inicial fica em `fonte/home/`. Não edite o `index.html` direto: ele é gerado.

# Regras dos textos
**Ler antes de escrever: `fonte/MANUAL-DE-REDACAO.md`.** Antes de enviar, `python3 -I fonte/revisar.py` precisa terminar sem erro.
- Primeira pessoa da Isabelly, linguagem simples, frases curtas, sem jargão de marketing.
- Nada inventado: sem casos, números, clientes ou depoimentos que não existam. Dado de fora leva link para a fonte.
- Cada texto responde uma dúvida real de dono de escola ou professor, com algo para copiar ou fazer no mesmo dia.
- Não repetir assunto que já tem texto. Se o assunto cresceu, melhorar o texto existente e pôr o campo `atualizado`.
- Não citar o nome da faculdade onde o Nathan trabalha. Não citar preço de serviço. Kit: R$ 37.
- Todo texto leva, dentro do assunto, 1 ou 2 links para os serviços que resolvem aquele problema. A lista completa de serviços entra sozinha no fim de cada texto (fica em `SERVICOS`, no construtor).
- Dois textos não podem responder à mesma pergunta, porque um atrapalha o outro no Google.
- `cta`: `raio-x`, `mentoria` ou `kit`.
- Boas-vindas a links para outros textos do site. O construtor avisa se algum link estiver quebrado.

# Pauta
- [ ] Como fazer uma aula experimental que vira matrícula
- [ ] Perfil da Empresa no Google para escola de música: passo a passo
- [ ] O que postar no Instagram da escola de música (30 ideias)
- [x] Contrato e regras de falta e reposição: o que combinar com o aluno
- [ ] Como organizar um recital pequeno
- [ ] Como conseguir alunos sendo professor particular
- [ ] Aula em turma ou individual: qual compensa
- [ ] Rematrícula do 2º semestre
- [x] MEI para professor de música em 2027 (rever em janeiro: sanção do orçamento e valor da guia)
- [ ] Escola de música paga Ecad no recital? (base: REsp 1.575.225/SP do STJ, Lei 9.610/98 e site do Ecad)
- [ ] Aplicativos de inteligência artificial para professor de música: o que usar e o que evitar
- [ ] Quanto investir em anúncio para escola de música
- [ ] Como contratar e organizar professores
- [ ] Musicalização infantil: como falar com os pais
- [ ] Como montar uma escola de música
- [ ] Como responder "está caro" sem dar desconto
- [ ] Bio do Instagram para professor de música: o que escrever
- [ ] Como gravar vídeo de aula com o celular
- [ ] Como pedir depoimento de aluno e autorização de imagem
- [ ] O que fazer quando muita gente chama e ninguém marca aula
- [ ] Como cobrar aluno atrasado sem perder o aluno
- [ ] Aula de música online: como organizar e vender
- [ ] Como atrair alunos adultos
- [ ] Como atrair alunos de canto
- [ ] Parcerias locais para escola de música: escolas, igrejas e lojas
- [ ] Férias e meses fracos: como não perder alunos
- [ ] Quais números uma escola de música precisa acompanhar
- [ ] Como montar o plano de ensino que o aluno entende
- [ ] Posicionamento para escola de música: como se diferenciar
- [ ] Vale a pena contratar alguém para cuidar do Instagram da escola?
