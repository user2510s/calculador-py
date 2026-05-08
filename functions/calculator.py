expressao = ""

def sum(valor, entrada):
    global expressao

    expressao += str(valor)

    entrada.delete(0, "end")
    entrada.insert(0, expressao)


def calcular(entrada):
    global expressao

    try:
        resultado = str(eval(expressao))

        entrada.delete(0, "end")
        entrada.insert(0, resultado)

        expressao = resultado

    except:
        entrada.delete(0, "end")
        entrada.insert(0, "Erro")

        expressao = ""


def limpar(entrada):
    global expressao

    expressao = ""

    entrada.delete(0, "end")