package main

import (
	"crypto/tls"
	"fmt"
	"os"
	"time"
)

func main() {
	fmt.Println("===== CryptoBOM-Guard Network TLS Scanner =====")

	if len(os.Args) < 2 {
		fmt.Println("Usage: go run main.go example.com:443")
		return
	}

	address := os.Args[1]

	conn, err := tls.Dial("tcp", address, nil)

	if err != nil {
		fmt.Println("Connection Error:", err)
		return
	}
	defer conn.Close()

	state := conn.ConnectionState()

	fmt.Println("Server:", address)
	fmt.Printf("TLS Version: 0x%04x\n", state.Version)
	fmt.Printf("Cipher Suite: %s\n", tls.CipherSuiteName(state.CipherSuite))

	if len(state.PeerCertificates) > 0 {
		cert := state.PeerCertificates[0]

		fmt.Println("Certificate Issuer:", cert.Issuer)
		fmt.Println("Certificate Subject:", cert.Subject)
		fmt.Println("Certificate Expiry:", cert.NotAfter.Format(time.RFC3339))
	}

	fmt.Println("===== Scan Completed =====")
}
