def calculate_quantum_risk(algorithm, retention_years, sensitivity):
    algorithm = algorithm.upper()
    sensitivity = sensitivity.upper()

    if algorithm in ["RSA", "ECC"]:
        crypto_score = 60
    else:
        crypto_score = 10

    if retention_years >= 10:
        retention_score = 20
    elif retention_years >= 5:
        retention_score = 10
    else:
        retention_score = 0

    if sensitivity == "HIGH":
        sensitivity_score = 20
    elif sensitivity == "MEDIUM":
        sensitivity_score = 10
    else:
        sensitivity_score = 0

    total_score = crypto_score + retention_score + sensitivity_score

    if total_score >= 70:
        risk = "HIGH RISK"
    elif total_score >= 40:
        risk = "MEDIUM RISK"
    else:
        risk = "LOW RISK"

    return total_score, risk


print("===== CryptoBOM-Guard Quantum Risk Scoring =====")

tests = [
    ("RSA", 15, "HIGH"),
    ("ECC", 5, "MEDIUM"),
    ("AES", 2, "LOW")
]

for algorithm, years, sensitivity in tests:
    score, risk = calculate_quantum_risk(algorithm, years, sensitivity)
    print(f"{algorithm} | Retention: {years} years | Sensitivity: {sensitivity} | Score: {score} | {risk}")
