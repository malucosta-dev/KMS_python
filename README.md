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