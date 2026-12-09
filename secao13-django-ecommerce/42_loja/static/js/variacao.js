// Atualiza o preço quando outra variação é escolhida.
const seletor = document.querySelector('#variacao');

function atualizarPreco() {
  const { preco, final } = seletor.selectedOptions[0].dataset;
  const normal = document.querySelector('#preco-normal');
  normal.textContent = preco;
  normal.hidden = preco === final;
  document.querySelector('#preco-final').textContent = final;
}

if (seletor) {
  seletor.addEventListener('change', atualizarPreco);
  // O navegador pode restaurar outra opção ao recarregar a página.
  atualizarPreco();
}
