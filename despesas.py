def calcular_saldo(rendimentos, despesas):
    return rendimentos - despesas

def sugerir_poupança(saldo):
    return saldo *0.2
#entrada de dados
try:
     rendimento = float(input("digite seu rendimento mensal (em reais): "))
     if rendimento < 0:
        raise ValueError("o rendimento nao pode ser negativo.")
    
     despesas = float(input("digite o total das suas despesas mensais (em reais): "))
     if despesas < 0:
      raise ValueError("as despesas nao podem ser negativas.")

     tem_poupança = input("voce tem um plano de poupança? (sim/nao): ").strip().lower()
     if tem_poupança not in ["sim", "nao"]:
      raise ValueError("resposta invalida. digite 'sim' ou 'nao'.")
    #processamento
     saldo = calcular_saldo(rendimento, despesas)
     print(f"/nSeu saldo mensao é: RS {saldo:.2f}")

     if saldo < 0:
      print("atençao! suas despesas estao maiores que o seu rendimento.")
     elif saldo > 0:
         if tem_poupança == "sim":
             poupança_sugerida = sugerir_poupança(saldo)
             print(f"recomendamos poupar RS {poupança_sugerida:.2f} este mês.")
         else:
             print("considere criar um plano de poupança para aproveitar seu saldo positivo.")
     else:
         print("seu orçamento esta equilibrado, sem saldo restante para poupar.")
          
except ValueError as e:
    print(f"erro na entrada de dados: {e}")