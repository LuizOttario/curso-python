"""Posts do blog, no lugar de um banco de dados."""

posts: list[dict] = [
    {
        'id': 1,
        'titulo': 'Por que aprender Python',
        'texto': 'Python tem sintaxe simples e serve para web, dados e automação.',
    },
    {
        'id': 2,
        'titulo': 'Primeiros passos com Django',
        'texto': 'URLs levam a views, e views renderizam templates com um contexto.',
    },
    {
        'id': 3,
        'titulo': 'Herança de templates',
        'texto': 'Um arquivo base define blocos que as outras páginas preenchem.',
    },
]
