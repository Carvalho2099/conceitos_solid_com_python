# S.O.L.I.D

São 5 princípios de design de classes orientado a objetos.
Esses 5 princípios nos ajudam a entender a necessidade de determinados padrões de projetos e arquitetura de software em geral.
SOLID foram apresentados pela primeira vez pelo famoso cientista da computação Robert J. Martin (Uncle Bob).

## Os 5 Princípios

- **S** -> Princípio da Responsabilidade Única
- **O** -> Princípio Aberto/Fechado
- **L** -> Princípio da Substituição de Liskov
- **I** -> Princípio da Segregação de Interfaces
- **D** -> Princípio da Inversão da Dependência

### Princípio da Responsabilidade Única (SRP)

> "Um módulo deve ter um, e apenas um, motivo para alteração"

Um módulo deve ser especializado em um único assunto e possuir apenas uma única responsabilidade dentro do seu software.

> "Um módulo é apenas um conjunto coeso de funções e estruturas de dados"

### Princípio Aberto/Fechado (OCP)

> "Um artefato de software deve estar aberto para extensão mas fechado para modificação"

> "Em outras palavras, o componente de um artefato de software deve ser extensível, sem ter que modificar esse artefato"

### Princípio de Substituição de Liskov (LSP)

Objetos podem ser substituídos por seus subtipos sem que isso afete a execução correta do programa.

> "O LSP pode e deve ser estendido da arquitetura. Uma simples violação de substituição, pode fazer com que a arquitetura de um sistema seja poluída com uma quantidade significativa de mecanismo extras."

### Princípio da Segregação de Interfaces (ISP)

Uma classe não deve ser forçada a implementar interface que ela não utiliza.

> "Em vez disso, as interfaces devem ser segregadas em conjuntos menores e mais específicos de métodos"

### Princípio da Inversão da Dependência (DIP)

Módulos de alto nível não devem depender diretamente dos módulos de baixo nível.

> "O Princípio da Inversão da Dependência nos diz que os sistemas mais flexíveis são aqueles em que as dependências do código fonte referem-se apenas a abstrações, não a concreções."
