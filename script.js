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

  // Barra de progresso da leitura
  const prog = document.getElementById('progresso');
  if (prog) {
    let pend = false;
    const upd = () => { pend = false; const h = document.documentElement; const max = h.scrollHeight - h.clientHeight; prog.style.width = (max > 0 ? (h.scrollTop / max) * 100 : 0) + '%'; };
    addEventListener('scroll', () => { if (!pend) { pend = true; requestAnimationFrame(upd); } }, { passive: true });
    upd();
  }

  // Escolha do momento: abre o serviço certo ou leva ao kit
  document.querySelectorAll('.escolha button').forEach((b) => {
    b.addEventListener('click', () => {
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

  // Kit: quando o link da Kiwify existir, coloque em data-checkout do botão #btn-kit
  const kit = document.getElementById('btn-kit');
  if (kit && kit.dataset.checkout) {
    kit.href = kit.dataset.checkout;
    const t = kit.querySelector('span'); if (t) t.textContent = 'Quero o kit'; else kit.textContent = 'Quero o kit';
    const nota = document.getElementById('kit-nota');
    if (nota) nota.textContent = 'Acesso na hora pela Kiwify · Pix ou cartão · 7 dias de garantia.';
  }
}
