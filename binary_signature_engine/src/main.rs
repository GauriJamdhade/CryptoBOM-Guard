use std::env;
use std::fs;

fn main() {
    println!("===== CryptoBOM-Guard Binary Signature Engine =====");

    let args: Vec<String> = env::args().collect();

    if args.len() < 2 {
        println!("Usage: cargo run -- <binary_file_path>");
        return;
    }

    let file_path = &args[1];

    match fs::read(file_path) {
        Ok(data) => {
            println!("File: {}", file_path);
            println!("File Size: {} bytes", data.len());

            let signatures: [(&str, &[u8], &str); 3] = [
                ("AES S-Box", &[0x63, 0x7c, 0x77, 0x7b], "INFORMATIONAL"),
                ("SHA-256 Constant", &[0x42, 0x8a, 0x2f, 0x98], "INFORMATIONAL"),
                ("MD5 Constant", &[0xd7, 0x6a, 0xa4, 0x78], "REVIEW REQUIRED"),
            ];

            println!("\nDetected Signatures:");

            let mut total_found = 0;

            for (name, pattern, category) in signatures {
                let positions: Vec<usize> = data
                    .windows(pattern.len())
                    .enumerate()
                    .filter(|(_, window)| *window == pattern)
                    .map(|(position, _)| position)
                    .collect();

                if !positions.is_empty() {
                    println!("\nSignature: {}", name);
                    println!("Occurrences: {}", positions.len());
                    println!("Category: {}", category);

                    for position in positions {
                        println!("Found at byte position: {}", position);
                    }

                    total_found += 1;
                }
            }

            if total_found == 0 {
                println!("No known signatures detected.");
            }

            println!("\nTotal signature types found: {}", total_found);
        }

        Err(error) => {
            println!("File Error: {}", error);
        }
    }
}
