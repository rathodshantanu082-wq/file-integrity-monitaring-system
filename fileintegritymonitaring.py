# =================================================================== #
#     TITLE : FILE INTEGRTY MONITARING SYSTEM                         # 
# =================================================================== #

import os
import hashlib     
import json

# FOLDER WHICH WE WANT TO MONITOR
folder_to_monitor = "monitor_folder"

# FILE TO STORE THE HASH VALUES
baseline_file = "baseline.json"

# FUNCTION TO GENERATE THE SHA256 HASH OF A FILE
def genarate_hash(file_path): 

    hash_object = hashlib.sha256()
    
    try : 
        with open(file_path, "rb") as f:
            while True:
                data = f.read(4096)
                if not data :
                    break
                hash_object.update(data)

        return hash_object.hexdigest()
    
    except:
        print("error reading file:" , file_path)
        return None
    

# FUNCTION TO SCAN ALL FILES IN FOLDER

def scan_all_files():

    file_hash_dictinory = {}

    for root, directories, files in os.walk(folder_to_monitor):

        for file in files : 
            full_path = os.path.join(root, file)

            file_hash = genarate_hash(full_path)

            if file_hash is not None:
                file_hash_dictinory[full_path] = file_hash


            return file_hash_dictinory
        

# FUNCTION TO CRETE THE BASELINE

def create_baseline(): 

    print("Creating baseline. . .")  

    all_hashes = scan_all_files()

    with open(baseline_file, "w") as f:
        json.dump(all_hashes, f, indent=4)

        print("Baseline created successfully!")

# FUNCTION TO CHECK THE INTEGRITY OF FILES

def check_files():

    if not os.path.exists(baseline_file):
        print("Baseline not found. Please create baseline first.")
        return

    print("\nChecking file integrity...\n")

    with open(baseline_file, "r") as file:
        old_hashes = json.load(file)

    new_hashes = scan_all_files()


    # Check for deleted or modified files

    for file_path in old_hashes:

        if file_path not in new_hashes:
            print("File Deleted:", file_path)

        elif old_hashes[file_path] != new_hashes[file_path]:
            print("File Modified:", file_path)


    # Check for new files

    for file_path in new_hashes:

        if file_path not in old_hashes:
            print("New File Added:", file_path)

    print("\nScan Completed.\n")



# Main Menu

def main():

    while True:

        print("=================================")
        print(" Simple File Integrity Monitor ")
        print("=================================")
        print("1. Create Baseline")
        print("2. Check Files")
        print("3. Exit")
        print("=================================")

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            create_baseline()

        elif choice == "2":
            check_files()

        elif choice == "3":
            print("Exiting Program...")
            break

        else:
            print("Invalid choice. Try again.\n")


# Run the program

if __name__ == "__main__":
    main()