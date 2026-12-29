{
  // Preço mínimo = (renda + custos) / (horas por semana x 4, menos a margem de faltas)
  const v = (id) => Number(document.getElementById(id).value) || 0;
  const brl = (n) => 'R$ ' + Math.round(n).toLocaleString('pt-BR');
  const conta = () => {
    const horas = v('c-horas') * 4 * (1 - Math.min(v('c-margem'), 80) / 100);
    const hora = horas > 0 ? (v('c-renda') + v('c-custos')) / horas : 0;
    document.getElementById('r-hora').textContent = horas > 0 ? brl(hora) : '–';
    document.getElementById('r-mes').textContent = horas > 0 ? brl(hora * 4) : '–';
  };
  document.querySelectorAll('[data-calc] input').forEach((i) => i.addEventListener('input', conta));
  if (document.querySelector('[data-calc]')) conta();
}
