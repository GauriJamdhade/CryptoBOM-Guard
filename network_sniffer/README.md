# CryptoBOM-Guard Network TLS Scanner

## Overview
A Go-based network scanner that connects to a server and collects TLS connection information.

## Features
- Establishes TLS connections.
- Detects TLS version.
- Identifies cipher suite.
- Displays certificate issuer.
- Displays certificate subject.
- Shows certificate expiry date.
- Uses default TLS certificate verification.

## Requirements
- Go 1.27 or later

## Usage

Run the scanner:

go run main.go google.com:443

## Validation

Run:

go vet ./...

## Project
CryptoBOM-Guard: Automated Cryptographic Inventory & Crypto-Agility Engine
