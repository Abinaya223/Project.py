users = {
    "Abin": "12345",
    "Syvai": "54321"
}

MAX_LOGIN = 3
Leave_action = "keluar"


# Register
def register_user():
    print("\n=== register ===")
    print(f"Ketik '{Leave_action}' untuk kembali.")
    username = input("Masukkan username: ")

    if username == Leave_action:
        print("Batal register. Kembali ke menu.")
        return
    if username == "":
        print("Username tidak boleh kosong.")
        return

    password = input("Masukkan password: ")
    if password == Leave_action:
        print("Batal register. Kembali ke menu.")
        return
    if password == "":
        print("Password tidak boleh kosong.")
        return

    users[username] = password
    print("Register berhasil. Silakan login.")


# Login
def login_user():
    print("\n=== Login ===")
    print(f"Ketik '{Leave_action}' untuk kembali.")
    attempts = MAX_LOGIN

    while attempts > 0:
        username = input("Username: ")
        if username == Leave_action:
            print("Batal login. Kembali ke menu.")
            return False

        password = input("Password: ")
        if password == Leave_action:
            print("Batal login. Kembali ke menu.")
            return False

        if username == "" or password == "":
            print("Username dan password tidak boleh kosong.")
            attempts -= 1
            print(f"Sisa percobaan: {attempts}")
            continue

        if username in users and users[username] == password:
            print(f"Login berhasil. Halo, {username}!")
            return True

        attempts -= 1
        
        print(f"Sisa percobaan: {attempts}")

    print("Anda sudah gagal 3 kali. Kembali ke menu.")
    return False


# display menu
def display_menu():
    print("\n=== Sistem Login & register ===")
    print("1. register")
    print("2. Login")
    print("3. Keluar")


def main():
    while True:
        display_menu()
        choice = input("Pilih menu (1-3): ")

        if choice == "1":
            register_user()
        elif choice == "2":
            if login_user():
                break
        elif choice == "3":
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Pilihan salah.")


if __name__ == "__main__":
    main()