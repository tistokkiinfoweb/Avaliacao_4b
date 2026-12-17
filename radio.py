def localizar(faixas, codigo):
    """Recebe o código exato. Devolva o registro ou None."""
    codigo = faixas["codigo"] 

    if codigo in faixas == True:
        return faixas 

    else:
        return None

def minutos_restantes(faixas):
    """O número atual do painel está errado. Corrija o cálculo."""
    numero = faixas["minutos"]

    musicas = []

    if faixas["tocada"] == False:
        musicas.append(numero)
        return numero
    
    if faixas["tocadas"] == True:
        return "0"

    for numero in musicas:
        return len(faixas)


def registrar(faixas, texto):
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
    texto = {"registro": texto}

    faixa = texto["resgistro"].strip()

    if faixa == False:
        return "inexistente"
    
    if faixa == None:
        return None

    if faixa == True in faixas["titulo"]:
        return "repetida"

    if faixa == False in faixas["titulo"]:
        return "ok"
    
    return "pendente"


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
#
# 2. Total após o primeiro envio e motivo:
#
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
#
