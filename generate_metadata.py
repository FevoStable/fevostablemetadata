import csv
import json
import os

CSV_FILE = "FevoStable_metadata.csv"
OUTPUT_DIR = "metadata"
IMAGE_BASE_URI = "https://raw.githubusercontent.com/FevoStable/fevostableimage/main/images/"

def generate_metadata():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    with open(CSV_FILE, mode='r', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            token_id = str(row['tokenID']).strip()
            
            name = row.get('name', "").strip()
            if not name:
                name = f"FevoStable #{token_id}"
                
            description = row.get('description', "").strip()
            if not description:
                description = "FevoStable NFT Collection"
            
            file_name = row.get('file_name', "").strip()
            if not file_name:
                file_name = f"{token_id}.jpg"
                
            image_url = f"{IMAGE_BASE_URI}{file_name}"

            attributes = []
            for key, value in row.items():
                if key.startswith("attributes[") and key.endswith("]"):
                    trait_type = key.replace("attributes[", "").replace("]", "").strip()
                    val = str(value).strip()
                    if val:
                        attributes.append({
                            "trait_type": trait_type,
                            "value": val
                        })

            metadata = {
                "name": name,
                "description": description,
                "image": image_url,
                "attributes": attributes
            }

            output_path = os.path.join(OUTPUT_DIR, token_id)
            with open(output_path, 'w', encoding='utf-8') as out_file:
                json.dump(metadata, out_file, indent=4)

    print("Metadata generated successfully.")

if __name__ == "__main__":
    generate_metadata()
