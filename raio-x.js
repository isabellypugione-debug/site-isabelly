{
  const AREAS = {
    mkt: { nome: 'Marketing', servico: 'Palco Start', link: '/marketing-para-escola-de-musica', ler: ['/conteudos/como-atrair-alunos-para-escola-de-musica', 'Como atrair alunos para a sua escola'],
      fazer: ['Escreva em uma frase para quem é a sua aula e coloque na bio do Instagram.', 'Preencha o seu Perfil da Empresa no Google e peça avaliação a cinco alunos.', 'Grave um vídeo mostrando o que acontece na primeira aula.'] },
    com: { nome: 'Atendimento', servico: 'Mentoria para escolas', link: '/mentoria-para-escola-de-musica', ler: ['/conteudos/roteiro-de-whatsapp-para-escola-de-musica', 'Roteiro de WhatsApp para copiar'],
      fazer: ['Faça duas perguntas antes de passar o preço.', 'Convide para a aula experimental oferecendo dois horários.', 'Mande um retorno depois de 2 dias e outro depois de 7 para quem sumiu.'] },
    pla: { nome: 'Planos e preço', servico: 'Mentoria para escolas', link: '/mentoria-para-escola-de-musica', ler: ['/conteudos/quanto-cobrar-por-aula-de-musica', 'Quanto cobrar por aula, com calculadora'],
      fazer: ['Calcule o preço mínimo da sua hora.', 'Reduza a tabela para três planos.', 'Deixe as regras de falta, reposição e cancelamento por escrito.'] },
    per: { nome: 'Permanência', servico: 'Mentoria para escolas', link: '/mentoria-para-escola-de-musica', ler: ['/conteudos/como-evitar-que-alunos-de-musica-desistam', 'Como evitar que os alunos desistam'],
      fazer: ['Anote hoje quem faltou duas vezes seguidas e fale com cada um.', 'Grave a primeira aula de cada aluno novo para comparar depois.', 'Marque a data do próximo recital, mesmo que seja pequeno.'] },
    rot: { nome: 'Rotina e números', servico: 'Mentoria para escolas', link: '/mentoria-para-escola-de-musica', ler: ['/conteudos/como-atrair-alunos-para-escola-de-musica', 'Em que etapa os alunos se perdem'],
      fazer: ['Conte quantas pessoas chamaram, fizeram aula e se matricularam no mês.', 'Escreva quem é responsável por atender, cobrar e postar.', 'Reserve 30 minutos fixos por semana para olhar esses números.'] },
  };
  const PERG = [
    ['mkt', 'Quem entra no seu Instagram entende em poucos segundos para quem é a sua aula?'],
    ['mkt', 'Todo mês chegam alunos novos que não vieram por indicação?'],
    ['com', 'Quem chama no WhatsApp recebe resposta no mesmo dia?'],
    ['com', 'Você tem um passo a passo para levar o contato até a aula experimental?'],
    ['pla', 'Você sabe qual é o preço mínimo que paga a sua hora e os seus custos?'],
    ['pla', 'As regras de falta, reposição e cancelamento estão por escrito?'],
    ['per', 'A maioria dos alunos novos continua depois do terceiro mês?'],
    ['per', 'O aluno consegue ver o quanto evoluiu, com etapas, vídeos ou recital?'],
    ['rot', 'Você sabe quantos alunos entraram e quantos saíram no mês passado?'],
    ['rot', 'A escola funcionaria bem por uma semana sem você?'],
  ];
  const OPC = [['Sim', 2], ['Mais ou menos', 1], ['Não', 0]];
  const form = document.getElementById('rx'), alvo = document.getElementById('rx-perg'), barra = document.getElementById('rx-barra'), res = document.getElementById('rx-res');
  const resp = [];
  let i = 0;

  const pergunta = (focar) => {
    barra.style.width = (i / PERG.length) * 100 + '%';
    alvo.innerHTML = `<fieldset><legend tabindex="-1"><small>Pergunta ${i + 1} de ${PERG.length}</small>${PERG[i][1]}</legend>` +
      OPC.map(([t, v]) => `<button type="button" data-v="${v}"${resp[i] === v ? ' aria-pressed="true"' : ''}>${t}</button>`).join('') +
      '</fieldset>' + (i ? '<button type="button" class="rx-volta">← Voltar</button>' : '');
    if (focar) alvo.querySelector('legend').focus({ preventScroll: true });
  };

  const resultado = () => {
    const notas = Object.keys(AREAS).map((k) => ({ k, n: PERG.reduce((s, p, j) => s + (p[0] === k ? resp[j] : 0), 0) }));
    const total = notas.reduce((s, x) => s + x.n, 0);
    const pior = notas.reduce((a, b) => (b.n < a.n ? b : a));
    const a = AREAS[pior.k];
    const cheio = total === 20;
    const frase = total >= 16 ? 'A sua escola tem uma base boa.' : total >= 9 ? 'A base existe, mas tem aluno se perdendo no caminho.' : 'Tem bastante coisa para organizar, e dá para começar por uma só.';
    const msg = () => {
      const v = (id) => document.getElementById(id).value.trim();
      const quem = [v('rx-escola') && `Escola: ${v('rx-escola')}`, v('rx-cidade') && `Cidade: ${v('rx-cidade')}`, v('rx-alunos') && `Alunos hoje: ${v('rx-alunos')}`].filter(Boolean).join('\n');
      return `Oi, Isabelly! Fiz o raio-x da escola no seu site.\n\nResultado: ${total} de 20\n${notas.map((x) => `${AREAS[x.k].nome}: ${x.n} de 4`).join('\n')}${cheio ? '' : `\nPonto para começar: ${a.nome}`}${quem ? '\n\n' + quem : ''}\n\nQuero conversar sobre isso.`;
    };
    form.hidden = true;
    res.hidden = false;
    res.innerHTML = `<p class="rx-nota"><b>${total}</b> de 20</p><h2>${frase}</h2>
      <div class="rx-areas">${notas.map((x) => `<div${x === pior && !cheio ? ' class="pior"' : ''}><span>${AREAS[x.k].nome}</span><i><em style="width:${x.n * 25}%"></em></i><b>${x.n} de 4</b></div>`).join('')}</div>
      <p class="rx-ja"><a class="btn b-terra" data-rxwa target="_blank" rel="noopener" href="#">Enviar no WhatsApp</a></p>
      ${cheio ? '<p>Você marcou o máximo em tudo. Se ainda assim sobra vaga, vale uma conversa para olhar com mais calma.</p>' : `<h3>Comece por: ${a.nome}</h3><ol>${a.fazer.map((f) => `<li>${f}</li>`).join('')}</ol>
      <p>Para ir mais fundo: <a href="${a.ler[0]}">${a.ler[1]}</a>. Se quiser ajuda, o serviço para esse ponto é <a href="${a.link}">${a.servico}</a>.</p>`}
      <div class="rx-envia"><h3>Quer que eu olhe o seu resultado?</h3><p>Me manda pelo WhatsApp e eu te digo por onde faz sentido começar. Os campos são opcionais.</p>
      <div class="campos"><label>Nome da escola<input id="rx-escola" autocomplete="organization"></label><label>Cidade<input id="rx-cidade" autocomplete="address-level2"></label><label>Quantos alunos hoje<input id="rx-alunos" inputmode="numeric"></label></div>
      <a class="btn b-terra" id="rx-wa" target="_blank" rel="noopener" href="#">Enviar resultado no WhatsApp</a>
      <button type="button" class="rx-volta" id="rx-refaz">Refazer o raio-x</button></div>`;
    res.querySelectorAll('a[href^="/"]').forEach((l) => { if (window.LINKS) l.setAttribute('href', window.LINKS(l.getAttribute('href'))); });
    const wa = document.getElementById('rx-wa');
    const ja = res.querySelector('[data-rxwa]');
    const liga = () => { wa.href = 'https://wa.me/5531972480675?text=' + encodeURIComponent(msg()); ja.href = wa.href; };
    liga();
    res.querySelectorAll('input').forEach((x) => x.addEventListener('input', liga));
    document.getElementById('rx-refaz').addEventListener('click', () => { resp.length = 0; i = 0; res.hidden = true; form.hidden = false; pergunta(true); form.scrollIntoView({ block: 'center' }); });
    res.focus({ preventScroll: true });
    res.scrollIntoView({ block: 'start' });
  };

  if (form) {
    form.hidden = false;
    pergunta(false);
    form.addEventListener('submit', (e) => e.preventDefault());
    alvo.addEventListener('click', (e) => {
      const b = e.target.closest('button');
      if (!b) return;
      if (b.classList.contains('rx-volta')) { i -= 1; pergunta(true); return; }
      resp[i] = Number(b.dataset.v);
      i += 1;
      if (i < PERG.length) pergunta(true); else resultado();
    });
  }
}
