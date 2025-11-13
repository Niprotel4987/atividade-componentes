# # -*- coding: utf-8 -*-
# App Escolhido: Calculadora Simples com Componentes Reutilizáveis
# Critério de Componente: 1 desenvolvido do zero + 1 reutilizado da biblioteca math
# ---------------------------------------------------------

import math
import click

# ---------------------------------------------------------
# Componente 1: Adição (desenvolvido do zero)
# ---------------------------------------------------------
def adicionar(a, b):
    """
    Componente de Adição
    Função reutilizável que recebe dois números e retorna sua soma.
    Pode ser usada em qualquer sistema que precise de operação de adição.
    """
    return a + b

# ---------------------------------------------------------
# Componente 2: Raiz Quadrada (reutilizado da biblioteca math)
# ---------------------------------------------------------
def raiz_quadrada(x):
    """
    Componente de Raiz Quadrada
    Reutiliza a função sqrt da biblioteca math.
    Permite calcular a raiz quadrada de um número.
    """
    return math.sqrt(x)

# ---------------------------------------------------------
# Interface de Linha de Comando (CLI) com Click
# ---------------------------------------------------------
@click.group()
def cli():
    """Interface de linha de comando para a Calculadora Simples"""
    pass

@cli.command()
@click.argument('a', type=float)
@click.argument('b', type=float)
def soma(a, b):
    """Realiza a soma de dois números"""
    resultado = adicionar(a, b)
    click.echo(f"Resultado da soma: {resultado}")

@cli.command()
@click.argument('x', type=float)
def raiz(x):
    """Calcula a raiz quadrada de um número"""
    resultado = raiz_quadrada(x)
    click.echo(f"Raiz quadrada de {x}: {resultado}")

# ---------------------------------------------------------
# Execução principal
# ---------------------------------------------------------
if __name__ == '__main__':
    cli()
