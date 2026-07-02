import os
import hashlib

# Folder containing all images
IMAGE_FOLDER = "images"


def generate_sha256(image_path):
    """
    Generate SHA-256 hash for a single image
    """
    sha256 = hashlib.sha256()

    with open(image_path, "rb") as file:
        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            sha256.update(chunk)

    return sha256.hexdigest()


def main():

    print("=" * 80)
    print("SHA-256 DUPLICATE IMAGE DETECTOR")
    print("=" * 80)

    hashes = {}

    for image_name in os.listdir(IMAGE_FOLDER):

        image_path = os.path.join(IMAGE_FOLDER, image_name)

        if not os.path.isfile(image_path):
            continue

        hash_value = generate_sha256(image_path)

        if hash_value in hashes:

            print(f"\n❌ DUPLICATE FOUND")
            print(f"Original  : {hashes[hash_value]}")
            print(f"Duplicate : {image_name}")

        else:

            hashes[hash_value] = image_name

            print(f"\n✅ UNIQUE")
            print(f"Image : {image_name}")

    print("\n")
    print("=" * 80)
    print(f"Total Unique Images : {len(hashes)}")
    print("=" * 80)

if __name__ == "__main__":
    main()