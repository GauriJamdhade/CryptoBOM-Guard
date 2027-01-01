def check_tls_config(version, cipher):
    print("\n===== CryptoBOM-Guard Auto-Remediation Bot =====")

    weak_versions = ["TLSv1.0", "TLSv1.1"]
    weak_ciphers = ["RC4", "3DES", "DES", "MD5"]

    issues = []

    if version in weak_versions:
        issues.append("Weak TLS version detected")

    for item in weak_ciphers:
        if item in cipher.upper():
            issues.append("Weak cipher detected: " + item)
            break

    if issues:
        print("\nSecurity Issues Found:")

        for issue in issues:
            print("-", issue)

        print("\nSuggested Remediation:")
        print("- Upgrade TLS to version 1.2 or 1.3")
        print("- Use a strong cipher suite such as AES-GCM")
        print("- Review the server configuration before applying changes")

    else:
        print("\nNo weak TLS configuration detected.")
        print("Configuration passed this basic check.")

    print("\n===== Scan Completed =====")


check_tls_config("TLSv1.0", "RC4-SHA")
check_tls_config("TLSv1.3", "TLS_AES_256_GCM_SHA384")
