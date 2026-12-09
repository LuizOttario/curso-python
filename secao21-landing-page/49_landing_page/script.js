const botaoMenu = document.querySelector('.hamburguer');
const links = document.querySelector('#links');
const voltar = document.querySelector('.voltar');
const formulario = document.querySelector('form');

function abrirMenu(aberto) {
  links.classList.toggle('aberto', aberto);
  botaoMenu.setAttribute('aria-expanded', aberto);
}

botaoMenu.addEventListener('click', () => abrirMenu(!links.classList.contains('aberto')));
links.addEventListener('click', () => abrirMenu(false));
document.addEventListener('keydown', (evento) => {
  if (evento.key === 'Escape') abrirMenu(false);
});

window.addEventListener('scroll', () => {
  voltar.classList.toggle('visivel', window.scrollY > 600);
}, { passive: true });

formulario.addEventListener('submit', (evento) => {
  evento.preventDefault();
  document.querySelector('.retorno').textContent = 'Mensagem de demonstração: nada foi enviado.';
  formulario.reset();
});
