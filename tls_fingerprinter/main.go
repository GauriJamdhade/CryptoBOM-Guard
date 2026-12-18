
package main

import (
	"crypto/tls"
	"fmt"
	"net"
	"time"
)

func main() {
	var domain string

	fmt.Print("Enter Website Domain: ")
	fmt.Scanln(&domain)

	fmt.Println("\n===== Go TLS Fingerprinter =====")

	config := &tls.Config{
		ServerName: domain,
	}

	dialer := &net.Dialer{
		Timeout: 10 * time.Second,
	}

	connection, err := tls.DialWithDialer(
		dialer, "tcp", domain+":443", config,
	)

	if err != nil {
		fmt.Println("Connection Error:", err)
		return
	}
	defer connection.Close()

	state := connection.ConnectionState()

	fmt.Println("Website:", domain)
	fmt.Println("TLS Version:", versionName(state.Version))
	fmt.Println("Cipher:", tls.CipherSuiteName(state.CipherSuite))

	if len(state.PeerCertificates) > 0 {
		cert := state.PeerCertificates[0]
		fmt.Println("Certificate: Found")
		fmt.Println("Issuer:", cert.Issuer.CommonName)
		fmt.Println("Expiry Date:", cert.NotAfter.Format(time.DateOnly))
	}
}

func versionName(version uint16) string {
	switch version {
	case tls.VersionTLS12:
		return "TLS 1.2"
	case tls.VersionTLS13:
		return "TLS 1.3"
	default:
		return "Unknown"
	}
}
