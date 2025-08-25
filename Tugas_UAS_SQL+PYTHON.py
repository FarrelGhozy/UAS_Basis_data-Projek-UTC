import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="UTC"
)
cursor = conn.cursor()

def tambah_pelanggan():
    nama = input("Nama pelanggan: ")
    no_hp = input("No HP: ")
    status = input("Status (Mahasiswa/Dosen): ")
    cursor.execute("INSERT INTO pelanggan (nama_pelanggan, no_hp, status) VALUES (%s, %s, %s)",
                   (nama, no_hp, status))
    conn.commit()
    print("Data pelanggan berhasil ditambahkan.\n")

def lihat_pelanggan():
    cursor.execute("SELECT * FROM pelanggan")
    for row in cursor.fetchall():
        print(row)
    print()

def ubah_pelanggan():
    id_pelanggan = input("ID pelanggan yang ingin diubah: ")
    nama = input("Nama baru: ")
    no_hp = input("No HP baru: ")
    status = input("Status baru: ")
    cursor.execute("UPDATE pelanggan SET nama_pelanggan=%s, no_hp=%s, status=%s WHERE id_pelanggan=%s",
                   (nama, no_hp, status, id_pelanggan))
    conn.commit()
    print("Data pelanggan berhasil diubah.\n")

def hapus_pelanggan():
    id_pelanggan = input("ID pelanggan yang ingin dihapus: ")
    cursor.execute("DELETE FROM pelanggan WHERE id_pelanggan=%s", (id_pelanggan,))
    conn.commit()
    print("Data pelanggan berhasil dihapus.\n")

def lihat_servis_join():
    tanggal_awal = input("Masukkan tanggal awal (YYYY-MM-DD): ")
    tanggal_akhir = input("Masukkan tanggal akhir (YYYY-MM-DD): ")
    
    query = """
    SELECT s.id_servis, p.nama_pelanggan, pr.merk, t.nama_teknisi, s.tanggal_masuk, s.total_biaya
    FROM servis s
    JOIN perangkat pr ON s.id_perangkat = pr.id_perangkat
    JOIN pelanggan p ON pr.id_pelanggan = p.id_pelanggan
    JOIN teknisi t ON s.id_teknisi = t.id_teknisi
    WHERE DATE(s.tanggal_masuk) BETWEEN %s AND %s
    ORDER BY s.tanggal_masuk ASC;
    """
    cursor.execute(query, (tanggal_awal, tanggal_akhir))
    results = cursor.fetchall()

    print("\nDaftar Servis:")
    print("-" * 80)
    for row in results:
        print(f"ID Servis : {row[0]}")
        print(f"Pelanggan : {row[1]}")
        print(f"Perangkat : {row[2]}")
        print(f"Teknisi   : {row[3]}")
        print(f"Tanggal   : {row[4]}")
        print(f"Biaya     : Rp {row[5]:,.0f}")
        print("-" * 80)
    print()

def menu():
    while True:
        print("\n=== MENU BENGKEL U3 ===")
        print("1. Tambah Pelanggan")
        print("2. Lihat Pelanggan")
        print("3. Ubah Pelanggan")
        print("4. Hapus Pelanggan")
        print("5. Lihat Transaksi Servis (JOIN)")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_pelanggan()
        elif pilihan == "2":
            lihat_pelanggan()
        elif pilihan == "3":
            ubah_pelanggan()
        elif pilihan == "4":
            hapus_pelanggan()
        elif pilihan == "5":
            lihat_servis_join()
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid.\n")

menu()

cursor.close()
conn.close()
