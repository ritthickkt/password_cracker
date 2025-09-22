import openpyxl
import io
import msoffcrypto
import openpyxl


file1 = "./doc1.xlsx"
file2 = "./doc2.xlsx"
file3 = "./doc3.xlsx"
file4 = "./doc4.xlsx"
file5 = "./doc5.xlsx"
file6 = "./doc6.xlsx"
file7 = "./doc7.xlsx"
file8 = "./doc8.xlsx"
file9 = "./doc9.xlsx"
password_file = "./idk.txt"

files = [file1, file2, file3, file4, file5, file6, file7, file8, file9]

passwords = []
def get_passwords_from_file(password_file):
    try:
        with open(password_file, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                password = line.strip()  # Remove whitespace and newlines
                if password:  # Only add non-empty passwords
                    passwords.append(password)
        return passwords
    except FileNotFoundError:
        print(f"Password file {password_file} not found!")
        return []
    
passwords = get_passwords_from_file(password_file)

for file_path in files:
  print(f"Trying to crack {file_path}...")
  found_password = False

  for password in passwords:
    try: 
       decrypted_workbook = io.BytesIO()
       with open(file, 'rb') as file:
        office_file = msoffcrypto.OfficeFile(file)
        office_file.load_key(password=password)
        office_file.decrypt(decrypted_workbook)

       decrypted_workbook.seek(0)
       workbook = openpyxl.load_workbook(filename=decrypted_workbook)

       print(f"SUCCESS! Password for {file_path} is: {password}")
       found_password = True
       break
    except Exception as e:
      continue
  
  if not found_password:
     print(f"Could not crack {file_path} using given passwords")
