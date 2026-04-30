import json, os, datetime, hashlib

DB_FILE = "ayamku_db.json"

# ======================
# COLOR
# ======================
class C:
    END = "\033[0m"
    BOLD = "\033[1m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"

# ======================
# HASH PASSWORD
# ======================
def hash_pw(pw):
    return hashlib.sha256(pw.encode()).hexdigest()

# ======================
# LOAD DB
# ======================
def load_db():
    if not os.path.exists(DB_FILE):
        db = {
            "users": {
                "admin": {
                    "password": hash_pw("4dm1n"),
                    "role": "admin"
                },
                "krwn": {
                    "password": hash_pw("k4ry4w4n"),
                    "role": "karyawan"
                }
            },
            "kandang": [],
            "pengiriman": []
        }
        save_db(db)
        return db

    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_db(db):
    with open(DB_FILE, "w") as f:
        json.dump(db, f, indent=2)

DB = load_db()

# ======================
# UTIL
# ======================
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

def header(title):
    print(C.CYAN + "="*60 + C.END)
    print(C.BOLD + title.center(60) + C.END)
    print(C.CYAN + "="*60 + C.END)

def pause():
    input(C.YELLOW + "\nENTER untuk lanjut..." + C.END)

# ======================
# LOGIN
# ======================
def login():
    while True:
        clear()
        header("🐔 AYAMKU 2026 LOGIN")

        u = input("Username : ")
        p = input("Password : ")

        user = DB["users"].get(u)

        if user and user["password"] == hash_pw(p):
            print(C.GREEN + "\n✔ Login berhasil!" + C.END)
            pause()
            return u, user["role"]
        else:
            print(C.RED + "\n✖ Login gagal!" + C.END)
            pause()

# ======================
# ADMIN
# ======================
def admin_menu(username):
    while True:
        clear()
        header(f"👑 ADMIN PANEL ({username})")

        print("1. Dashboard")
        print("2. Kelola User")
        print("3. Lihat Data")
        print("0. Logout")

        p = input("\nPilih: ")

        if p == "1": dashboard()
        elif p == "2": kelola_user()
        elif p == "3": lihat_data()
        elif p == "0": break

# ======================
# DASHBOARD
# ======================
def dashboard():
    clear()
    header("📊 DASHBOARD")

    k = DB["kandang"]
    p = DB["pengiriman"]

    hidup = k[-1]["hidup"] if k else 0
    mati  = sum(x["mati"] for x in k)
    kirim = sum(x["jumlah"] for x in p)

    print(C.GREEN + f"Hidup : {hidup}" + C.END)
    print(C.RED   + f"Mati  : {mati}" + C.END)
    print(C.YELLOW+ f"Kirim : {kirim}" + C.END)

    pause()

# ======================
# KELOLA USER
# ======================
def kelola_user():
    while True:
        clear()
        header("👥 KELOLA USER")

        print("1. Lihat User")
        print("2. Tambah User")
        print("3. Hapus User")
        print("0. Kembali")

        p = input("\nPilih: ")

        if p == "1": list_user()
        elif p == "2": tambah_user()
        elif p == "3": hapus_user()
        elif p == "0": break

def list_user():
    clear()
    header("📋 LIST USER")

    for u, data in DB["users"].items():
        print(f"- {u} ({data['role']})")

    pause()

def tambah_user():
    clear()
    header("➕ TAMBAH USER")

    u = input("Username: ")
    if u in DB["users"]:
        print(C.RED + "User sudah ada!" + C.END)
        pause()
        return

    p = input("Password: ")
    r = input("Role (admin/karyawan): ").lower()

    if r not in ["admin", "karyawan"]:
        print(C.RED + "Role tidak valid!" + C.END)
        pause()
        return

    DB["users"][u] = {
        "password": hash_pw(p),
        "role": r
    }

    save_db(DB)
    print(C.GREEN + "✔ User ditambahkan!" + C.END)
    pause()

def hapus_user():
    clear()
    header("❌ HAPUS USER")

    u = input("Username: ")

    if u not in DB["users"]:
        print(C.RED + "User tidak ditemukan!" + C.END)
        pause()
        return

    del DB["users"][u]
    save_db(DB)

    print(C.GREEN + "✔ User dihapus!" + C.END)
    pause()

# ======================
# DATA
# ======================
def lihat_data():
    clear()
    header("📦 DATA")

    print("Kandang:", len(DB["kandang"]))
    print("Pengiriman:", len(DB["pengiriman"]))

    pause()

# ======================
# KARYAWAN
# ======================
def karyawan_menu(username):
    while True:
        clear()
        header(f"🧑‍🌾 KARYAWAN ({username})")

        print("1. Input Kandang")
        print("2. Input Pengiriman")
        print("0. Logout")

        p = input("\nPilih: ")

        if p == "1": input_kandang(username)
        elif p == "2": input_pengiriman(username)
        elif p == "0": break

# ======================
# INPUT
# ======================
def input_kandang(user):
    clear()
    header("🏠 INPUT KANDANG")

    try:
        hidup = int(input("Hidup: "))
        mati  = int(input("Mati: "))
    except:
        print(C.RED + "Harus angka!" + C.END)
        pause()
        return

    DB["kandang"].append({
        "tgl": now(),
        "hidup": hidup,
        "mati": mati,
        "by": user
    })

    save_db(DB)
    print(C.GREEN + "✔ Tersimpan!" + C.END)
    pause()

def input_pengiriman(user):
    clear()
    header("🚚 INPUT PENGIRIMAN")

    try:
        jumlah = int(input("Jumlah: "))
    except:
        print(C.RED + "Harus angka!" + C.END)
        pause()
        return

    DB["pengiriman"].append({
        "tgl": now(),
        "jumlah": jumlah,
        "by": user
    })

    save_db(DB)
    print(C.GREEN + "✔ Tersimpan!" + C.END)
    pause()

# ======================
# MAIN
# ======================
def main():
    while True:
        user, role = login()

        if role == "admin":
            admin_menu(user)
        else:
            karyawan_menu(user)

if __name__ == "__main__":
    main()
