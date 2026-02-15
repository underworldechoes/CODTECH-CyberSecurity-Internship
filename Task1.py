# 1) Import required library
import hashlib
import os

# 2) Function to calculate hash of a file
def calculate_hash(file_path):
    hash_algo = hashlib.sha256()  # you can also use md5()

    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(4096):  # read file in chunks
                hash_algo.update(chunk)
        return hash_algo.hexdigest()

    except FileNotFoundError:
        return None


# 3) Save initial hashes of files
def generate_baseline(folder_path, baseline_file="baseline.txt"):
    with open(baseline_file, "w") as f:
        for file in os.listdir(folder_path):
            file_path = os.path.join(folder_path, file)

            if os.path.isfile(file_path):
                file_hash = calculate_hash(file_path)
                f.write(f"{file_path}|{file_hash}\n")

    print("Baseline created successfully!")


# 4) Check integrity by comparing hashes
def check_integrity(baseline_file="baseline.txt"):
    with open(baseline_file, "r") as f:
        for line in f:
            file_path, old_hash = line.strip().split("|")

            current_hash = calculate_hash(file_path)

            if current_hash is None:
                print(f"[DELETED] {file_path}")

            elif current_hash != old_hash:
                print(f"[MODIFIED] {file_path}")

            else:
                print(f"[OK] {file_path}")


# 5) Main program
if __name__ == "__main__":
    folder = input("Enter folder path: ")

    print("\n1. Generate Baseline")
    print("2. Check Integrity")

    choice = input("Enter choice: ")

    if choice == "1":
        generate_baseline(folder)

    elif choice == "2":
        check_integrity()

    else:
        print("Invalid choice")

