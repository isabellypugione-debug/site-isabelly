{
  // Aparecer ao rolar
  const els = document.querySelectorAll('.revela');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((ents) => {
      ents.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('vis'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    els.forEach((el) => io.observe(el));

    // Barra fixa do celular aparece depois do topo
    const barra = document.getElementById('barra-cel');
    const hero = document.querySelector('.hero');
    if (barra && hero) {
      const ob = new IntersectionObserver(([e]) => barra.classList.toggle('on', !e.isIntersecting));
      ob.observe(hero);
    }
  } else {
    els.forEach((el) => el.classList.add('vis'));
  }

  // Menu do celular: fecha ao escolher, ao tocar fora e com Esc
  const mc = document.querySelector('.menu-cel');
  if (mc) {
    mc.addEventListener('toggle', () => mc.querySelector('summary').setAttribute('aria-label', mc.open ? 'Fechar o menu' : 'Abrir o menu'));
    mc.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => { mc.open = false; }));
    document.addEventListener('click', (e) => { if (mc.open && !mc.contains(e.target)) mc.open = false; });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && mc.open) { mc.open = false; mc.querySelector('summary').focus(); } });
  }

  // Barra de progresso da leitura
  const prog = document.getElementById('progresso');
  if (prog) {
    let pend = false;
    const upd = () => { pend = false; const h = document.documentElement; const max = h.scrollHeight - h.clientHeight; prog.style.width = (max > 0 ? (h.scrollTop / max) * 100 : 0) + '%'; };
    addEventListener('scroll', () => { if (!pend) { pend = true; requestAnimationFrame(upd); } }, { passive: true });
    upd();
  }

  // Mentoria: abre por cima da página; o "voltar" do celular fecha
  const men = document.getElementById('mentoria'); let noHistorico = false;
  const abreMentoria = () => {
    if (!men || !men.showModal) { location.href = '/mentoria-para-escola-de-musica'; return; }
    if (men.open) return;
    men.showModal(); men.scrollTop = 0;
    try { history.pushState({ mentoria: 1 }, '', '#mentoria'); noHistorico = true; } catch (e) { noHistorico = false; }
  };
  if (men && men.showModal) {
    document.querySelectorAll('[data-mentoria]').forEach((b) => b.addEventListener('click', (e) => { e.preventDefault(); abreMentoria(); }));
    men.querySelector('[data-fecha]').addEventListener('click', () => men.close());
    men.addEventListener('click', (e) => { if (e.target === men) men.close(); });
    men.addEventListener('close', () => { if (noHistorico) { noHistorico = false; history.back(); } });
    addEventListener('popstate', () => { if (men.open) { noHistorico = false; men.close(); } });
    if (location.hash === '#mentoria') men.showModal();
  }

  // Escolha do momento: abre o serviço certo ou leva ao kit
  document.querySelectorAll('.escolha button').forEach((b) => {
    b.addEventListener('click', () => {
      if (b.dataset.vai === 'mentoria') { abreMentoria(); return; }
      if (b.dataset.vai) { document.getElementById(b.dataset.vai)?.scrollIntoView({ behavior: 'smooth' }); return; }
      const d = document.getElementById(b.dataset.abre);
      if (!d) return;
      d.open = true;
      d.scrollIntoView({ behavior: 'smooth', block: 'center' });
      d.classList.remove('pisca'); void d.offsetWidth; d.classList.add('pisca');
    });
  });

  // Setas dos carrosséis de posts
  document.querySelectorAll('[data-alvo]').forEach((b) => {
    b.addEventListener('click', () => {
      const alvo = document.getElementById(b.dataset.alvo);
      if (alvo) alvo.scrollBy({ left: Number(b.dataset.dir) * alvo.clientWidth * 0.8, behavior: 'smooth' });
    });
  });
  document.querySelectorAll('.posts').forEach((p) => {
    p.addEventListener('keydown', (ev) => {
      if (ev.key === 'ArrowRight' || ev.key === 'ArrowLeft') {
        ev.preventDefault();
        p.scrollBy({ left: (ev.key === 'ArrowRight' ? 1 : -1) * p.clientWidth * 0.8, behavior: 'smooth' });
      }
    });
  });

  // Carrosséis em sequência: escolhe um e passa arte por arte
  document.querySelectorAll('.carrosseis').forEach((c) => {
    const conta = c.querySelector('.car-conta');
    const ativa = () => c.querySelector('.seq:not([hidden])');
    const passo = (f) => f.children.length > 1 ? f.children[1].offsetLeft - f.children[0].offsetLeft : 1;
    const mostra = () => {
      const f = ativa(); const n = f.children.length; const q = f.getBoundingClientRect();
      const v = [...f.children].map((el, i) => [el.getBoundingClientRect(), i + 1]).filter(([r]) => r.left > q.left - 24 && r.right < q.right + 24).map(([, i]) => i);
      if (!v.length) return;
      const x = v[0]; const y = v[v.length - 1];
      conta.textContent = x === y ? `Arte ${x} de ${n}` : `Artes ${x} a ${y} de ${n}`;
    };
    c.querySelectorAll('.seq').forEach((f) => f.addEventListener('scroll', mostra, { passive: true }));
    c.querySelectorAll('[data-carrossel]').forEach((b) => b.addEventListener('click', () => {
      c.querySelectorAll('[data-carrossel]').forEach((o) => o.setAttribute('aria-pressed', String(o === b)));
      c.querySelectorAll('.seq').forEach((f) => { f.hidden = f.id !== b.dataset.carrossel; });
      ativa().scrollLeft = 0; mostra(); b.scrollIntoView({ block: 'nearest', inline: 'center', behavior: 'smooth' });
    }));
    c.querySelectorAll('[data-passo]').forEach((b) => b.addEventListener('click', () => {
      const f = ativa(); f.scrollBy({ left: Number(b.dataset.passo) * passo(f), behavior: 'smooth' });
    }));
    addEventListener('resize', mostra, { passive: true });
    mostra();
  });

  // Apresentação: Isabelly e Nathan, com setas ou arrastando
  document.querySelectorAll('.pessoas').forEach((f) => {
    const sec = f.closest('section'); const ant = sec.querySelector('.pes-seta.ant'); const prox = sec.querySelector('.pes-seta.prox');
    const estado = () => { const i = Math.round(f.scrollLeft / f.clientWidth); ant.hidden = i === 0; prox.hidden = i === f.children.length - 1; };
    sec.querySelectorAll('[data-pes]').forEach((b) => b.addEventListener('click', () => {
      f.scrollTo({ left: f.scrollLeft + Number(b.dataset.pes) * f.clientWidth, behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
      if (b.classList.contains('pes-link') && innerWidth < 861) sec.scrollIntoView({ behavior: 'smooth' });
    }));
    f.addEventListener('scroll', estado, { passive: true });
    let larg = f.clientWidth;
    addEventListener('resize', () => {
      if (f.clientWidth === larg) return;
      f.scrollLeft = Math.round(f.scrollLeft / larg) * f.clientWidth; larg = f.clientWidth; estado();
    }, { passive: true });
    estado();
  });

  // Depoimentos: lado a lado, com setas ou arrastando
  document.querySelectorAll('.depo-grade').forEach((f) => {
    const [ant, prox] = f.parentElement.querySelectorAll('[data-depo]');
    const estado = () => { ant.disabled = f.scrollLeft < 8; prox.disabled = f.scrollLeft > f.scrollWidth - f.clientWidth - 8; };
    [ant, prox].forEach((b) => b.addEventListener('click', () => {
      const passo = f.children[1].offsetLeft - f.children[0].offsetLeft;
      f.scrollTo({ left: (Math.round(f.scrollLeft / passo) + Number(b.dataset.depo)) * passo, behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
    }));
    const alinha = () => { f.style.scrollPaddingInline = getComputedStyle(f).paddingLeft; estado(); };
    f.addEventListener('scroll', estado, { passive: true }); addEventListener('resize', alinha, { passive: true }); alinha();
  });

  // Cases: um por vez, com setas
  document.querySelectorAll('[data-cases]').forEach((c) => {
    const L = [...c.querySelectorAll('.case')]; const abas = [...c.querySelectorAll('[data-case]')]; const nomes = abas.map((b) => b.textContent);
    const conta = c.querySelector('.cases-conta'); const fim = c.querySelector('[data-fim] b'); let i = 0;
    const mostra = (n, topo) => {
      const de = i; i = (n + L.length) % L.length;
      L.forEach((e, k) => { e.hidden = k !== i; e.classList.remove('vem-dir', 'vem-esq'); });
      c.querySelectorAll('video').forEach((v) => v.pause());
      if (de !== i) L[i].classList.add(n > de ? 'vem-dir' : 'vem-esq');
      abas.forEach((b, k) => b.setAttribute('aria-pressed', String(k === i)));
      conta.textContent = `Case ${i + 1} de ${L.length}`; fim.textContent = nomes[(i + 1) % L.length];
      fim.previousSibling.textContent = i === L.length - 1 ? 'Voltar ao case: ' : 'Próximo case: ';
      fim.closest('button').classList.toggle('volta', i === L.length - 1); c.querySelector('.ant').hidden = i === 0; c.querySelector('.prox').hidden = i === L.length - 1;
      dispatchEvent(new Event('resize'));
      if (topo || c.getBoundingClientRect().top < -40) c.scrollIntoView({ block: 'start', behavior: topo ? 'auto' : 'smooth' });
    };
    abas.forEach((b, k) => b.addEventListener('click', () => { if (k !== i) mostra(k); }));
    c.querySelectorAll('[data-vira]').forEach((b) => b.addEventListener('click', () => mostra(i + Number(b.dataset.vira), 'fim' in b.dataset)));
    c.classList.add('pronto'); mostra(0);
  });

  // Depoimento em áudio, com botão, onda e tempo
  document.querySelectorAll('[data-audio]').forEach((z) => {
    const a = z.querySelector('audio'); const b = z.querySelector('.zap-play'); const r = z.querySelector('input'); const t = z.querySelector('.zap-tempo');
    const total = Number(r.max); const nome = b.getAttribute('aria-label');
    const fmt = (s) => Math.floor(s / 60) + ':' + String(Math.floor(s % 60)).padStart(2, '0');
    const pinta = () => {
      const c = Number(r.value); z.style.setProperty('--p', (c / total) * 100 + '%');
      t.textContent = fmt(c > 0 ? c : total); r.setAttribute('aria-valuetext', fmt(c));
    };
    let quadro = 0;
    const anda = () => { r.value = a.currentTime; pinta(); if (!a.paused) quadro = requestAnimationFrame(anda); };
    b.addEventListener('click', () => { if (a.paused) a.play().catch(() => {}); else a.pause(); });
    r.addEventListener('input', () => { a.currentTime = Number(r.value); pinta(); });
    a.addEventListener('play', () => {
      document.querySelectorAll('audio, video').forEach((o) => { if (o !== a) o.pause(); });
      z.classList.add('toca'); b.setAttribute('aria-label', 'Pausar o áudio'); cancelAnimationFrame(quadro); anda();
    });
    a.addEventListener('pause', () => { z.classList.remove('toca'); b.setAttribute('aria-label', nome); });
    a.addEventListener('ended', () => { a.currentTime = 0; r.value = 0; pinta(); });
    document.querySelectorAll('video').forEach((v) => v.addEventListener('play', () => a.pause()));
    pinta();
  });

  // Kit: quando o link da Kiwify existir, coloque em data-checkout do botão #btn-kit
  const kit = document.getElementById('btn-kit');
  if (kit && kit.dataset.checkout) {
    kit.href = kit.dataset.checkout;
    const t = kit.querySelector('span'); if (t) t.textContent = 'Quero o kit'; else kit.textContent = 'Quero o kit';
    const b2 = document.getElementById('barra-2');
    if (b2) { b2.href = '#kit'; b2.textContent = 'Kit · R$ 47'; }
    const nota = document.getElementById('kit-nota');
    if (nota) nota.textContent = 'Acesso na hora pela Kiwify · Pix ou cartão · 7 dias de garantia.';
  }
}
