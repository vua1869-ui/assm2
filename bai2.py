import math

# -----------------------------
# Tham số bài toán
# -----------------------------
n = 20        # số người dùng
p = 0.25     # xác suất nhấp (CTR)
k = 5        # số người nhấp cần tính

print("BÀI 2 – A/B TESTING NÚT 'MUA NGAY'")
print("-" * 40)

# -----------------------------
# a) Mô hình phân phối nhị thức
# -----------------------------
print("a) Mô hình phân phối nhị thức:")
print("Biến ngẫu nhiên X là số người nhấp nút trong 20 người dùng")
print(f"X ~ B(n = {n}, p = {p})")

# -----------------------------
# Hàm tổ hợp C(n, k)
# -----------------------------
def combination(n, k):
    return math.factorial(n) // (math.factorial(k) * math.factorial(n - k))

# -----------------------------
# b) Tính P(X = 5)
# -----------------------------
C_nk = combination(n, k)
prob_equal_5 = C_nk * (p ** k) * ((1 - p) ** (n - k))

print("\nb) Xác suất đúng 5 người nhấp:")
print(f"P(X = {k}) = {prob_equal_5:.4f}")

# -----------------------------
# c) Tính P(X ≥ 3)
# -----------------------------
def binomial_pmf(n, k, p):
    return combination(n, k) * (p ** k) * ((1 - p) ** (n - k))

# P(X ≥ 3) = 1 - [P(0) + P(1) + P(2)]
prob_less_equal_2 = (
    binomial_pmf(n, 0, p) +
    binomial_pmf(n, 1, p) +
    binomial_pmf(n, 2, p)
)

prob_at_least_3 = 1 - prob_less_equal_2

print("\nc) Xác suất ít nhất 3 người nhấp:")
print(f"P(X ≥ 3) = {prob_at_least_3:.4f}")

# -----------------------------
# d) Kỳ vọng & nhận xét
# -----------------------------
expected_value = n * p

print("\nd) Kỳ vọng số người nhấp:")
print(f"E(X) = {expected_value}")

observed = 1
print("\nThực tế quan sát được:", observed, "người nhấp")

if observed < expected_value:
    print("Nhận xét: Kết quả thấp hơn kỳ vọng đáng kể.")
    print("=> Có cơ sở nghi ngờ nút mới kém hiệu quả.")
else:
    print("Nhận xét: Kết quả phù hợp hoặc tốt hơn kỳ vọng.")
