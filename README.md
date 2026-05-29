
#### Manuela Lopes 


# Relatório Técnico de Desenvolvimento de Algoritmos em Python
## Introdução
Este relatório apresenta o detalhamento lógico, estrutural e operacional de onze exercícios computacionais propostos. Cada atividade foi desenhada para aplicar conceitos de lógica de programação utilizando a linguagem Python, cobrindo estruturas de repetição, condicionais, vetores (listas), mapeamentos (dicionários) e validação rigorosa de dados.

### Exercício 1: Identificação de Números Pares e Ímpares (0 a 100)
Objetivo: Identificar e classificar todos os números inteiros no intervalo de 0 a 100.

Lógica Aplicada: Utiliza-se um laço de repetição determinado (estrutura for) configurado para iterar de 0 até 100. A cada iteração, o algoritmo aplica o operador de módulo (resto da divisão por 2). Se o resto for exatamente zero, o sistema imprime o número acompanhado da mensagem "é PAR". Caso contrário, o fluxo é desviado para a condição alternativa, exibindo que o número "é ÍMPAR".

### Exercício 2: Maior e Menor Número com Uso de Lista
Objetivo: Capturar três valores numéricos fornecidos pelo utilizador e determinar os extremos (maior e menor valor).

Lógica Aplicada: O programa cria uma lista inicialmente vazia. Através de um laço que se repete três vezes, o sistema solicita que o utilizador digite um número, convertend
a entrada para o formato decimal (ponto flutuante) e inserindo o valor diretamente na lista através do método de anexação (append). Após preencher a lista, o algoritmo utiliza as funções nativas de análise estatística de coleções (max e min) para extrair e exibir instantaneamente o maior e o menor elemento armazenados.

### Exercício 3: Nome em Formato de Escada Vertical
Objetivo: Exibir o nome introduzido pelo utilizador de forma incremental, letra por letra, simulando o efeito visual de uma escada.

Lógica Aplicada: O algoritmo recebe o nome do utilizador e, por conveniência estética, transforma todas as letras em maiúsculas. Em seguida, calcula-se o comprimento total do texto. Um laço for é iniciado variando de 1 até o número total de caracteres do nome. A cada passo, o algoritmo utiliza a técnica de fatiamento de texto (slicing) para imprimir apenas o fragmento que vai do início do nome até o índice atual da repetição, gerando o crescimento progressivo da palavra.

### Exercício 4: Gerador da Série de Fibonacci
Objetivo: Construir a sequência matemática de Fibonacci até o enésimo termo definido pelo utilizador.

Lógica Aplicada: O utilizador define quantos termos deseja visualizar. O programa trata exceções iniciais: se o valor for menor ou igual a zero, exibe um aviso; se for igual a um, exibe apenas o primeiro termo. Para valores maiores, o algoritmo inicializa uma lista com os dois primeiros termos da série (1 e 1). Entra-se em um laço de repetição condicional (while) que permanece ativo enquanto o tamanho da lista for menor que o número solicitado. A cada ciclo, o programa soma os dois últimos elementos da lista e anexa o resultado como o novo termo, exibindo a sequência completa ao final.

### Exercício 5: Validação de Dados Cadastrais
Objetivo: Forçar a inserção correta de cinco campos de um registo biográfico através de validação em tempo de execução.

Lógica Aplicada: Cada campo possui uma estrutura de repetição infinita (while True) que só é interrompida (break) quando o utilizador cumpre os critérios matemáticos ou textuais estipulados:

Nome: A função de contagem de caracteres verifica se o comprimento do texto é estritamente maior que 3.

Idade: O valor inteiro digitado deve estar contido obrigatoriamente no intervalo fechado entre 0 e 150.

Salário: O montante financeiro informado deve ser numericamente superior a zero.

Sexo: A entrada é convertida para letras minúsculas e comparada com os caracteres permitidos ('f' ou 'm').

Estado Civil: A entrada é validada contra uma lista de opções válidas contendo apenas as letras 's' (solteiro), 'c' (casado), 'v' (viúvo) e 'd' (divorciado).
Uma vez superados todos os bloqueios, o sistema confirma o sucesso da operação e exibe a ficha cadastral limpa.

### Exercício 6: Verificador de Números Primos
Objetivo: Determinar se um número inteiro fornecido pelo utilizador é classificado como primo.

Lógica Aplicada: Por definição, números menores ou iguais a 1 não são primos. Para números maiores, o algoritmo inicia um contador de divisores zerado e executa um laço que vai do número 1 até o próprio número digitado. O operador de resto da divisão (%) avalia cada número do intervalo: se o resto for zero, significa que o número é um divisor e o contador incrementa em uma unidade. Ao término do laço, se o contador de divisores marcar exatamente 2 (divisível apenas por 1 e por ele mesmo), o sistema declara o número como primo; se houver mais divisores, ele nega a propriedade de número primo.

### Exercício 7: Cálculo de Fatorial com Laço FOR
Objetivo: Calcular o produto fatorial de um número inteiro utilizando obrigatoriamente a estrutura for.

Lógica Aplicada: O programa avalia se o número é negativo (caso em que não existe fatorial). Se for zero ou um, o resultado padrão é imediatamente definido como um. Para números superiores, o programa cria uma variável acumuladora inicializada com o valor 1. O laço for percorre todos os números inteiros partindo de 1 até chegar ao número estipulado pelo utilizador. A cada passagem, a variável acumuladora multiplica o seu próprio valor pelo número corrente do laço, acumulando o produto final.

### Exercício 8: Análise Estatística de uma Lista de Dados
Objetivo: Extrair propriedades específicas da lista pré-definida de elementos: 5, 7, 2, 9, 4, 1 e 3.

Lógica Aplicada: A partir do vetor estático preenchido, o algoritmo processa as requisições utilizando ferramentas de análise nativas:

a) Tamanho da lista: Retorna a contagem total de elementos mapeados na estrutura (resultado: 7).

b) Maior valor: Examina a lista e aponta o ápice numérico (resultado: 9).

c) Menor valor: Examina a lista e aponta o valor mínimo (resultado: 1).

d) Soma: Realiza a adição aritmética consecutiva de todos os componentes (resultado: 31).

e) Ordem crescente: Reorganiza os elementos do menor para o maior, gerando a sequência: 1, 2, 3, 4, 5, 7, 9.

f) Ordem decrescente: Reorganiza os elementos do maior para o menor, gerando a sequência inverso-linear: 9, 7, 5, 4, 3, 2, 1.

### Exercício 9: Representação de Tabela por meio de Dicionário
Objetivo: Traduzir uma tabela de dados visuais para uma estrutura de dados indexada em memória.

Lógica Aplicada: Para representar dados tabulares complexos, o algoritmo utiliza um conceito chamado "dicionário aninhado". Uma chave externa principal (que funciona como o identificador único ou ID da linha da tabela) aponta para um segundo dicionário interno. Este dicionário interno mapeia os nomes das colunas da tabela como chaves textuais (ex: "Item", "Quantidade", "Preço") e guarda os respetivos registos como os valores associados. Isto permite a busca instantânea e organizada de qualquer informação da planilha através de coordenadas de texto.

### Exercício 10: Sistema de Autenticação com Laço While
Objetivo: Restringir o acesso a uma funcionalidade, liberando-a apenas mediante a inserção de um código numérico específico de segurança ("676767").

Lógica Aplicada: É implementado um laço de repetição de fluxo contínuo e indeterminado (while). O programa solicita repetidamente a senha ao utilizador. Dentro do laço, uma estrutura condicional avalia o texto introduzido: se a frase digitada for idêntica à sequência de caracteres cadastrada como correta, o sistema imprime o aviso de "Acesso liberado" e executa o comando de quebra de laço (break), encerrando o programa. Se o utilizador errar, o fluxo exibe uma mensagem de erro e retorna ao início do ciclo, bloqueando o avanço.

### Exercício 11: Gerador de Tabuada (1 a 10)
Objetivo: Apresentar a tabuada completa de multiplicação para um número de escolha do utilizador.

Lógica Aplicada: Inicialmente, um laço de validação garante que o utilizador forneça um dígito estritamente posicionado no intervalo de 1 a 10. Confirmado o número válido, o algoritmo aciona uma estrutura for programada para contar de 1 até 10. A cada passo deste contador, o sistema efetua o cálculo multiplicando o número base escolhido pelo multiplicador atual da contagem, exibindo na tela o resultado formatado de forma linear e organizada.

Conclusão
A resolução das tarefas demonstra a versatilidade e a clareza da linguagem Python no processamento de lógicas estruturadas. O uso combinado de laços determinados para varreduras previsíveis, laços indeterminados para tratamento de erros e validações, e coleções dinâmicas (como listas e dicionários) confere eficiência técnica no tratamento de fluxos de dados e requisitos acadêmicos corporativos.
