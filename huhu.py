def bai1():
    omega={ 'A','B','AB','O'}
    bien_co_A={ 'A','AB'}
    bien_co_B={'B',"AB"}

    print("Không gian mẫu Ω:", omega)
    print("Biến cố A (có kháng nguyên A):", bien_co_A)
    print("Biến cố B (có kháng nguyên B):", bien_co_B)
    # Nhóm máu AB = A giao B
    AB = bien_co_A.intersection(bien_co_B)

    # Nhóm máu O = phần bù của (A hợp B)
    O = omega.difference(bien_co_A.union(bien_co_B))

    print("Biến cố 'nhóm máu AB':", AB)
    print("Biến cố 'nhóm máu O':", O)
    mau_du_lieu = ["A"]*40 + ["B"]*25 + ["AB"]*5 + ["O"]*30
    so_nguoi_nhom_O = mau_du_lieu.count("O")
    xac_suat_O = so_nguoi_nhom_O / len(mau_du_lieu)
    print(f"Xác suất chọn ngẫu nhiên người nhóm máu O: {xac_suat_O:.2f}")



def bai2 ():
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    suits = ['Cơ', 'Rô', 'Chuồn', 'Bích']
    S = [(rank, suit) for rank in ranks for suit in suits]
    n_S = len(S)
    bien_co_A = [card for card in S if card[0] == 'A']
    bien_co_B = [card for card in S if card[1] == 'Cơ']
    A_giao_B = [card for card in bien_co_A if card in bien_co_B]
    A_hop_B = list(set(bien_co_A) | set(bien_co_B))
    P_A = len(bien_co_A) / n_S
    P_B = len(bien_co_B) / n_S
    P_A_giao_B = len(A_giao_B) / n_S
    P_A_hop_B = len(A_hop_B) / n_S
    print(f"Xác suất rút được lá Át P(A): {P_A:.4f}")
    print(f"Xác suất rút được lá Cơ P(B): {P_B:.4f}")
    print(f"Xác suất rút được Át Cơ P(A ∩ B): {P_A_giao_B:.4f}")
    print(f"Xác suất rút được Át hoặc Cơ P(A ∪ B): {P_A_hop_B:.4f}")
    check = P_A + P_B - P_A_giao_B
    print(f"Kiểm tra công thức: {check:.4f} (Khớp với P(A ∪ B))")
bai2 ()
bai1()
