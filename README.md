# KMS_python
Sistema de gestão de conhecimento(Knowledge Management System) desenvolvido em Python para projeto da faculdade.
O sistema tem como objetivo gerenciar reuniões de uma organização, as quais são registradas em atas.


O KMS será desenvolvido com base nos paradigmas da programação orientada a objetos(POO), utilizando python como linguagem de desenvolvimento e diagramas UML como base referencial para estruturação das relações entre classes.

CONTRIBUIDORES:
Maria Luiza Costa;
Lucas Sena;
Catarina de Almeida.

PROBLEMAS:
-=Reuniao=-
- Gerador de codigo pode gerar codigos repetidos. Isso é proposital para deixar o sistema mais simples em pontos menos importantes para o projeto.
- Na funcao "inserirPessoa", existe um for aninhando em outro for. Nesse caso, uma solucao simples seria destrinchar o dicionario "Pessoas" em dois: Funcionarios e Externos. Entretanto, isso mudaria muitas coisas no codigo.
- Quando salvamos a referencia de um objeto no dicionario, sempre que modificamos um valor nele, é atualizado automaticamente. Entretando, qualquer valor fixo, como self.titulo, no dicionario não é atualizado no momento em que é modificado no objeto. Dessa forma, foi preciso adicionar um "status" para que o metodo "validarReuniao" possa verificar se o objeto está igual à suas referencias. **duvida** Eu sei que, se temos um objeto com uma lista como atributo, ao colocarmos a referencia dessa lista no dicionario, é atualizada automaticamente. Podemos substituir todos os valores do dicionario por listas para contornar esse problema? Em python, uma lista é criada, por padrão, com uma quantidade rasoavel de alocamento de memoria, para criar a ilusao de lista dinamica. Então, acabaria sendo um desperdicio de memoria, mas seria relevante o suficiente para não usar essa tecnica?
- Classe PalavraChave pare inutil... so deixei o metodo validarTermo para nao ficar uma classe com apenas um atributo

REGRAS:
-=REUNIAO=-
- Reuniao só pode ser criada se tiver pelo menos um emissor e um revisor, se tiver 2 >= pessoas <= 10.