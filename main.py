from util.calculate import calcul_manhattan_manual
from scipy.spatial.distance import cityblock # 

def citeste_vectori(nume_fisier):
    """citeste doi vectori dintr-un fisier txt"""
    with open(nume_fisier, 'r') as f:
        linii = f.readlines()
        v1 = [float(x) for x in linii[0].strip().split(',')]
        v2 = [float(x) for x in linii[1].strip().split(',')]
    return v1, v2

if __name__ == "__main__":
    try:
        #citire date
        vec1, vec2 = citeste_vectori("date_intrare.txt")
        
        #calcul manual
        rezultat_manual = calcul_manhattan_manual(vec1, vec2)
        
        # calcul cu scipy 
        rezultat_scipy = cityblock(vec1, vec2)
        
        print(f"Vector 1: {vec1}")
        print(f"Vector 2: {vec2}")
        print(f"dist Manhattan (manual): {rezultat_manual}")
        print(f"dist Manhattan (scipy): {rezultat_scipy}")
        
    except Exception as e:
        print(f"Eroare: {e}")