import numpy as np
from scipy.integrate import quad

def velocidade(t, v0, a):
    return v0 + a * t

def main():
    print("=== Simulação Lombada Eletrônica 24h ===\n")
    
    t0 = float(input("Tempo inicial (horas): "))
    t1 = float(input("Tempo final (horas): "))
    v_max = float(input("Velocidade máxima permitida (km/h): "))
    
    carros = []
    n_carros = int(input("\nQuantos carros deseja simular? "))
    
    for i in range(n_carros):
        print(f"\nCarro {i+1}:")
        v0 = float(input("Velocidade inicial (km/h): "))
        a = float(input("Aceleração (km/h²): "))
        carros.append({"v0": v0, "a": a})
    

    for i, carro in enumerate(carros, 1):
        distancia, _ = quad(lambda t: velocidade(t, carro["v0"], carro["a"]), t0, t1)
            
        v_final = velocidade(t1, carro["v0"], carro["a"])
        v_inicial = velocidade(t0, carro["v0"], carro["a"])
        vmax_carro = max(v_inicial, v_final)
            
        print(f"\nCarro {i}:")
        print(f"Distância percorrida: {distancia:.2f} km")
        print(f"Velocidade máxima: {vmax_carro:.2f} km/h")
            
        if vmax_carro > v_max:
            print("STATUS: ⚠️ MULTA aplicada!")
        else:
            print("STATUS: ✅ Dentro do limite")

if __name__ == "__main__":
    main()