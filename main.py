from evento import simular_fila

if __name__ == "__main__":
    # exercicio 1 -> Fila G/G/1/5
    resultado1 = simular_fila(c=1, K=5)
    
    print("\n=== Resultados G/G/1/5 ===")
    
    for estado, tempo in resultado1["tempo_estado"].items():
        print(f"Fila com {estado} clientes: {tempo:.2f}")
        
    print("\nDistribuição de probabilidade:")
    
    for estado, prob in resultado1["distribuicao"].items():
        print(f"P({estado}) = {prob:.4f}")
        
    print(f"Clientes perdidos: {resultado1['perdas']}")
    print(f"Tempo global: {resultado1['tempo_global']:.2f}")

    # exercicio 2 -> Fila G/G/2/5
    
    resultado2 = simular_fila(c=2, K=5)
    
    print("\n=== Resultados G/G/2/5 ===")
    
    for estado, tempo in resultado2["tempo_estado"].items():
        print(f"Fila com {estado} clientes: {tempo:.2f}")
        
    print("\nDistribuição de probabilidade:")
    
    for estado, prob in resultado2["distribuicao"].items():
        print(f"P({estado}) = {prob:.4f}")
        
    print(f"Clientes perdidos: {resultado2['perdas']}")
    print(f"Tempo global: {resultado2['tempo_global']:.2f}")