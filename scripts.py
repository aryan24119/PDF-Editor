import os
import fitz
from googletrans import Translator
from tqdm import tqdm
import time


def extract_text_from_pdf(pdf_path):
    try:
        doc = fitz.open(pdf_path)
        text = ""
        for page_num in range(doc.page_count):
            page = doc.load_page(page_num)
            text += page.get_text()
        return text
    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
        return ""

def translate_text(text, target_language='es'):
    try:
        translator = Translator()
        translation = translator.translate(text, src='en', dest=target_language)
        return translation.text
    except Exception as e:
        print(f"Error during translation: {e}")
        return text

def rotate_pdf(pdf_path, angle):
    try:
        doc = fitz.open(pdf_path)
        for page_num in range(doc.page_count):
            page = doc.load_page(page_num)
            page.set_rotation(angle)  
        output_pdf_path = pdf_path.replace('.pdf', f'_rotated_{angle}.pdf')
        doc.save(output_pdf_path)
        print(f"PDF rotated and saved as: {output_pdf_path}")
    except Exception as e:
        print(f"Error rotating PDF {pdf_path}: {e}")


def encrypt_pdf(pdf_path, password):
    try:
        doc = fitz.open(pdf_path)
        output_pdf_path = pdf_path.replace('.pdf', '_encrypted.pdf')
        doc.save(output_pdf_path, encryption=fitz.PDF_ENCRYPT_AES_256, owner_pw=password, user_pw=password)
        print(f"PDF encrypted and saved as: {output_pdf_path}")
    except Exception as e:
        print(f"Error encrypting PDF {pdf_path}: {e}")

def change_password(pdf_path, old_password, new_password):
    try:
        doc = fitz.open(pdf_path)
        if doc.is_encrypted:
            if not doc.authenticate(old_password):
                print("Incorrect old password.")
                return
            else:
                print("Old password authenticated successfully.")
    
        new_pdf_path = pdf_path.replace('.pdf', '_password_changed.pdf')
        doc.save(new_pdf_path, encryption=fitz.PDF_ENCRYPT_AES_256, owner_pw=new_password, user_pw=new_password)

        doc.close()

        time.sleep(1)
        os.remove(pdf_path)
        os.rename(new_pdf_path, pdf_path)

        print(f"Password changed successfully for {pdf_path}")
    
    except Exception as e:
        print(f"Error changing password for {pdf_path}: {e}")

def decrypt_pdf(pdf_path, password):
    try:
        doc = fitz.open(pdf_path)
        if doc.is_encrypted:
            if not doc.authenticate(password):
                print("Incorrect password.")
                return
            else:
                print("PDF decrypted successfully.")
        temp_pdf_path = pdf_path.replace('.pdf', '_decrypted_temp.pdf')
        doc.save(temp_pdf_path)  
        doc.close()
        os.remove(pdf_path)
        os.rename(temp_pdf_path, pdf_path)

        print(f"PDF decrypted and saved as: {pdf_path}")
    
    except Exception as e:
        print(f"Error decrypting PDF {pdf_path}: {e}")

import os

def main():
    print("Welcome to PDF Manipulation Script!")
    print("Please ensure the PDF is in the same directory as this script.")

    pdf_file = input("Enter the name of the PDF file (with .pdf extension): ").strip()

    if not os.path.isfile(pdf_file) or not pdf_file.endswith('.pdf'):
        print("Error: File not found or not a valid PDF.")
        return

    while True:
        print('''Choose the operation you want to perform:
        1) Translate PDF
        2) Rotate PDF
        3) Encrypt PDF
        4) Change Password for Encrypted PDF
        5) Decrypt PDF
        6) Exit
        ''')

        operation = input("Enter the operation number: ").strip()

        if operation == '1': 
            print('''Choose the language from the following dropdown menu:
            
            1.) Spanish
            2.) French
            3.) German
            4.) Portuguese
            5.) Chinese
            6.) Japanese
            7.) Korean
            
            ''')
            x = int(input("Enter the number for the language: "))

            if x == 1:
                lang = 'es'
            elif x == 2:
                lang = 'fr'
            elif x == 3:
                lang = 'de'
            elif x == 4:
                lang = 'pt'
            elif x == 5:
                lang = 'zh-cn'
            elif x == 6:
                lang = 'ja'
            elif x == 7:
                lang = 'ko'
            else:
                print("Invalid selection.")
                continue

            pdf_text = extract_text_from_pdf(pdf_file)
            if pdf_text:
                translated_text = translate_text(pdf_text, lang)
                translated_pdf_name = pdf_file.replace('.pdf', f'_translated_{lang}.txt')
                with open(translated_pdf_name, 'w', encoding='utf-8') as f:
                    f.write(translated_text)
                print(f"Translated text saved as: {translated_pdf_name}")
        
        elif operation == '2':  
            angle = int(input("Enter the rotation angle (90, 180, 270): ").strip())
            rotate_pdf(pdf_file, angle)

        elif operation == '3': 
            password = input("Enter the password to encrypt the PDF: ").strip()
            encrypt_pdf(pdf_file, password)

        elif operation == '4':  
            old_password = input("Enter the old password: ").strip()
            new_password = input("Enter the new password: ").strip()
            change_password(pdf_file, old_password, new_password)

        elif operation == '5':
            password = input("Enter the password to decrypt the PDF: ").strip()
            decrypt_pdf(pdf_file, password)

        elif operation == '6':  # Exit
            print("Exiting the program.")
            break
        
        else:
            print("Invalid selection. Please try again.")

main()
