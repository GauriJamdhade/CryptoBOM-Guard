
import ast
import os

CRYPTO_ALGORITHMS = [
    "AES", "DES", "3DES", "RSA",
    "SHA1", "SHA256", "SHA512",
    "MD5", "Blowfish"
]

def scan_file(file_path):
    print("\nScanning:", file_path)

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            source_code = file.read()

        tree = ast.parse(source_code)
        print("AST Parsing Successful!")

        found = set()
        key_sizes = []

        for node in ast.walk(tree):

            if isinstance(node, ast.Import):
                for item in node.names:
                    print("Import Found:", item.name)

            elif isinstance(node, ast.ImportFrom):
                print("Library Found:", node.module)

            if isinstance(node, ast.Name):
                for alg in CRYPTO_ALGORITHMS:
                    if alg.lower() in node.id.lower():
                        found.add(alg)

            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                for alg in CRYPTO_ALGORITHMS:
                    if alg.lower() in node.value.lower():
                        found.add(alg)

            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        if "key_size" in target.id.lower():
                            if isinstance(node.value, ast.Constant):
                                if isinstance(node.value.value, int):
                                    key_sizes.append(node.value.value)

        print("\nDetected Algorithms:")
        for alg in sorted(found):
            print("-", alg)

        print("\nDetected Key Sizes:")
        if key_sizes:
            for size in key_sizes:
                print("-", size, "bits")
        else:
            print("No key size detected.")

    except Exception as error:
        print("Error:", error)


print("===== CryptoBOM-Guard AST Scanner =====")
file_path = input("Enter Python file path: ")

if os.path.isfile(file_path):
    scan_file(file_path)
else:
    print("File not found!")
