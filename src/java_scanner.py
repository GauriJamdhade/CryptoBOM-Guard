import re
import os

def scan_java_file(file_path):

    if not os.path.isfile(file_path):
        print("File not found!")
        return

    with open(file_path, "r", encoding="utf-8") as file:
        code = file.read()

    print("\n===== Java Crypto Scanner =====")

    algorithms = ["AES", "DES", "RSA", "SHA1", "SHA256", "MD5"]

    print("\nDetected Algorithms:")

    found = False

    for algorithm in algorithms:
        if re.search(r"\b" + algorithm + r"\b", code, re.IGNORECASE):
            print("-", algorithm)
            found = True

    if not found:
        print("No algorithms detected.")

    print("\nJava file scanning completed!")


file_path = input("Enter Java file path: ")
scan_java_file(file_path)