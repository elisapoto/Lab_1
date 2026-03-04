def calcul_manhattan_manual(v1, v2):
    """Calculeaza distanta Manhattan intre doi vectori manual

    Args:
        v1 (list): primul vector de nr
        v2 (list): al doilea vector de nr

    Ret:
        float: suma dif absolute dupa formula d(X,Y) = Σ|Xi - Yi|.
    """
    
    distanta = sum(abs(a - b) for a, b in zip(v1, v2))
    return distanta