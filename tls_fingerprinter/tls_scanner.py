import ssl
import socket

def scan_tls(domain):

    print("\n===== TLS Fingerprinter =====")

    try:
        context = ssl.create_default_context()

        with socket.create_connection((domain, 443), timeout=5) as connection:

            with context.wrap_socket(connection, server_hostname=domain) as secure_socket:

                certificate = secure_socket.getpeercert()

                print("Website:", domain)
                print("TLS Version:", secure_socket.version())
                print("Cipher:", secure_socket.cipher()[0])
                print("Certificate:", "Found")

                print("\nTLS Scanning Completed!")

    except Exception as error:
        print("Error:", error)


domain = input("Enter Website Domain: ")
scan_tls(domain)