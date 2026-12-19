
import json
import uuid
from datetime import datetime, timezone

cbom = {
    "bomFormat": "CycloneDX",
    "specVersion": "1.6",
    "serialNumber": f"urn:uuid:{uuid.uuid4()}",
    "version": 1,

    "metadata": {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "tools": [
            {
                "vendor": "CryptoBOM-Guard",
                "name": "CBOM Engine",
                "version": "1.0.0"
            }
        ]
    },

    "components": [
        {
            "type": "cryptographic-asset",
            "bom-ref": "crypto/algorithm/aes-256",
            "name": "AES-256",

            "cryptoProperties": {
                "assetType": "algorithm",

                "algorithmProperties": {
                    "primitive": "block-cipher",
                    "parameterSetIdentifier": "256",
                    "executionEnvironment": "software-plain-ram"
                }
            }
        }
    ]
}

with open("crypto_cbom.json", "w", encoding="utf-8") as file:
    json.dump(cbom, file, indent=4)

print("CryptoBOM-Guard CBOM Generated Successfully!")
print("Output File: crypto_cbom.json")
