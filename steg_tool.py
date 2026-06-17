#!/usr/bin/env python3
import os

class StegTool:
    def __init__(self):
        # We use a unique custom signature to easily locate where our hidden data begins
        self.delimiter = b"==SECURE_PAYLOAD_START=="

    def inject_data(self, cover_image, payload_file, output_image):
        """Injects a payload file cleanly past the image footer."""
        try:
            # Read the original innocent image bytes
            with open(cover_image, "rb") as img:
                image_bytes = img.read()

            # Read the secret encrypted data bytes
            with open(payload_file, "rb") as payload:
                payload_bytes = payload.read()

            # Construct the combined file: Image + Delimiter Tag + Secret Payload
            combined_data = image_bytes + self.delimiter + payload_bytes

            with open(output_image, "wb") as out:
                out.write(combined_data)

            print(f"[+] Success: Embedded '{payload_file}' into '{output_image}'")
            print(f"    Original Size: {len(image_bytes)} bytes | New Size: {len(combined_data)} bytes")
            return True
        except Exception as e:
            print(f"[-] Injection failed: {e}")
            return False

    def extract_data(self, carrier_image, extracted_output):
        """Scans the image binary for the delimiter and extracts the hidden payload."""
        try:
            with open(carrier_image, "rb") as img:
                carrier_bytes = img.read()

            # Find the exact starting index of our delimiter token
            if self.delimiter not in carrier_bytes:
                print("[-] Extraction failed: No hidden secure payload signature found in this image.")
                return False

            # Split the file at the delimiter; index 1 contains everything after it
            parts = carrier_bytes.split(self.delimiter)
            hidden_payload_bytes = parts[1]

            # Write the isolated data back out to its native file format
            with open(extracted_output, "wb") as f:
                f.write(hidden_payload_bytes)

            print(f"[+] Success: Extracted hidden data from '{carrier_image}' -> '{extracted_output}'")
            return True
        except Exception as e:
            print(f"[-] Extraction error: {e}")
            return False

if __name__ == "__main__":
    steg = StegTool()
    print("[*] Initializing Steganographic Exfiltration Tool...")

    # Define our assets
    original_img = "logo.jpg"     # <--- Make sure this matches your file extension (.jpg or .png)!
    steg_img = "steg_logo.jpg"
    secret_payload = "payload.enc"
    recovered_payload = "recovered_data.enc"

    if not os.path.exists(original_img):
        print(f"[-] Error: Please make sure '{original_img}' is inside your current folder.")
    else:
        # 1. Run Injection Test
        print("\n[*] Step 1: Executing data injection pipeline...")
        if steg.inject_data(original_img, secret_payload, steg_img):
            
            # 2. Run Extraction Test
            print("\n[*] Step 2: Executing data forensic extraction loop...")
            steg.extract_data(steg_img, recovered_payload)
