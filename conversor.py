# ---------------------------------------------------------
# App Escolhido: Conversor de Unidades Modulável
# Critério de Componente: 1 desenvolvido do zero + 1 reutilizado da biblioteca Pint
# ---------------------------------------------------------

import click
from pint import UnitRegistry

# Criando o registro de unidades do Pint
ureg = UnitRegistry()

# ---------------------------------------------------------
# Componente 1: Conversão de temperatura (desenvolvido do zero)
# ---------------------------------------------------------
def converter_celsius_para_fahrenheit(celsius):
    """
    Componente de Conversão de Temperatura
    Desenvolvido do zero.
    Recebe um valor em Celsius e retorna em Fahrenheit.
    """
    return (celsius * 9/5) + 32

# ---------------------------------------------------------
# Componente 2: Conversão de distância (reutilizado do Pint)
# ---------------------------------------------------------
def converter_distancia(valor, unidade_origem, unidade_destino):
    """
    Componente de Conversão de Distância
    Reutiliza a biblioteca Pint.
    Permite converter valores entre diferentes unidades de distância.
    Exemplo: metros -> milhas, quilômetros -> metros, etc.
    """
    quantidade = valor * ureg(unidade_origem)
    return quantidade.to(unidade_destino)

# ---------------------------------------------------------
# Interface de Linha de Comando (CLI) com Click
# ---------------------------------------------------------
@click.group()
def cli():
    """Interface de linha de comando para o Conversor de Unidades"""
    pass

@cli.command()
@click.argument('celsius', type=float)
def temp(celsius):
    """Converte Celsius para Fahrenheit"""
    resultado = converter_celsius_para_fahrenheit(celsius)
    click.echo(f"{celsius} °C = {resultado:.2f} °F")

@cli.command()
@click.argument('valor', type=float)
@click.argument('origem', type=str)
@click.argument('destino', type=str)
def distancia(valor, origem, destino):
    """Converte distância entre unidades (ex.: metros para milhas)"""
    resultado = converter_distancia(valor, origem, destino)
    click.echo(f"{valor} {origem} = {resultado:.2f} {destino}")

# ---------------------------------------------------------
# Execução principal
# ---------------------------------------------------------
if __name__ == '__main__':
    cli()
