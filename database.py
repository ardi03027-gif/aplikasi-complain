import sqlite3
from config import DATABASE_NAME


# =====================================================
# KONEKSI DATABASE
# =====================================================

def get_connection():
    return sqlite3.connect(
        DATABASE_NAME,
        check_same_thread=False
    )


# =====================================================
# MEMBUAT DATABASE
# =====================================================

def create_database():

    conn = get_connection()
    cursor = conn.cursor()

    # =================================================
    # TABEL USERS
    # =================================================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        nama TEXT,
        role TEXT
    )
    """)

    # =================================================
    # TABEL SHIPMENT
    # =================================================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS shipment (
        id_shipment TEXT PRIMARY KEY,
        id_cabang TEXT,
        nama_pic TEXT,
        cabang TEXT,
        tanggal_kirim TEXT,
        jumlah_box INTEGER,
        status TEXT
    )
    """)

    # --- TAMBAHKAN BAGIAN INI (MIGRASI KOLOM SHIPMENT) ---
    try:
        cursor.execute("ALTER TABLE shipment ADD COLUMN tanggal_kirim TEXT;")
    except sqlite3.OperationalError:
        pass  # Kolom sudah ada di database, abaikan error

    # =================================================
    # TABEL COMPLAINT
    # =================================================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS complaint (
        nomor_tiket TEXT PRIMARY KEY,
        tanggal TEXT,
        jam TEXT,
        id_shipment TEXT,
        id_cabang TEXT,
        nama_pic TEXT,
        cabang TEXT,
        jenis TEXT,
        prioritas TEXT,
        deskripsi TEXT,
        foto TEXT,
        video TEXT,
        status TEXT,
        created_at TEXT,
        updated_at TEXT
    )
    """)

    # =================================================
    # TABEL ATTACHMENT
    # =================================================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attachment (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nomor_tiket TEXT,
        nama_file TEXT,
        tipe TEXT,
        lokasi TEXT
    )
    """)

    # =================================================
    # ADMIN DEFAULT
    # =================================================

    cursor.execute("""
    INSERT OR IGNORE INTO users
    (
        id,
        username,
        password,
        nama,
        role
    )
    VALUES
    (
        1,
        'admin',
        'admin123',
        'Administrator',
        'Admin'
    )
    """)

    conn.commit()
    conn.close()
    # =====================================================
# CRUD SHIPMENT
# =====================================================

def tambah_shipment(data):
    """
    data =
    (
        id_shipment,
        id_cabang,
        nama_pic,
        cabang,
        tanggal_kirim,
        jumlah_box,
        status
    )
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO shipment
    (
        id_shipment,
        id_cabang,
        nama_pic,
        cabang,
        tanggal_kirim,
        jumlah_box,
        status
    )
    VALUES
    (
        ?,?,?,?,?,?,?
    )
    """, data)

    conn.commit()
    conn.close()


# =====================================================
# TAMPILKAN SEMUA SHIPMENT
# =====================================================

def tampil_shipment():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id_shipment,
        id_cabang,
        nama_pic,
        cabang,
        tanggal_kirim,
        jumlah_box,
        status
    FROM shipment
    ORDER BY id_shipment ASC
    """)

    data = cursor.fetchall()

    conn.close()

    return data


# =====================================================
# CARI SHIPMENT BERDASARKAN ID
# =====================================================

def cari_shipment(id_shipment):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id_shipment,
        id_cabang,
        nama_pic,
        cabang,
        tanggal_kirim,
        jumlah_box,
        status
    FROM shipment
    WHERE id_shipment=?
    """, (id_shipment,))

    data = cursor.fetchone()

    conn.close()

    return data


# =====================================================
# AUTO TAMPILKAN CABANG & PIC
# Digunakan pada complaint.py
# =====================================================

def get_shipment(id_shipment):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id_cabang,
        nama_pic,
        cabang
    FROM shipment
    WHERE id_shipment=?
    """, (id_shipment,))

    data = cursor.fetchone()

    conn.close()

    return data


# =====================================================
# UPDATE SHIPMENT
# =====================================================

def update_shipment(data):

    """
    data =
    (
        id_cabang,
        nama_pic,
        cabang,
        tanggal_kirim,
        jumlah_box,
        status,
        id_shipment
    )
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE shipment
    SET

        id_cabang=?,
        nama_pic=?,
        cabang=?,
        tanggal_kirim=?,
        jumlah_box=?,
        status=?

    WHERE id_shipment=?
    """, data)

    conn.commit()
    conn.close()


# =====================================================
# HAPUS SHIPMENT
# =====================================================

def hapus_shipment(id_shipment):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM shipment
    WHERE id_shipment=?
    """, (id_shipment,))

    conn.commit()
    conn.close()

    # =====================================================
# CRUD COMPLAINT
# =====================================================

def simpan_complaint(data):
    """
    data =
    (
        nomor_tiket,
        tanggal,
        jam,
        id_shipment,
        id_cabang,
        nama_pic,
        cabang,
        jenis,
        prioritas,
        deskripsi,
        foto,
        video,
        status,
        created_at,
        updated_at
    )
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO complaint
    (
        nomor_tiket,
        tanggal,
        jam,
        id_shipment,
        id_cabang,
        nama_pic,
        cabang,
        jenis,
        prioritas,
        deskripsi,
        foto,
        video,
        status,
        created_at,
        updated_at
    )
    VALUES
    (
        ?,?,?,?,?,?,?,?,?,?,?,?,?,?,?
    )
    """, data)

    conn.commit()
    conn.close()


# =====================================================
# TAMPILKAN SEMUA COMPLAINT
# =====================================================

def tampil_complaint():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        nomor_tiket,
        tanggal,
        jam,
        id_shipment,
        id_cabang,
        nama_pic,
        cabang,
        jenis,
        prioritas,
        deskripsi,
        foto,
        video,
        status,
        created_at,
        updated_at
    FROM complaint
    ORDER BY created_at DESC
    """)
    

    data = cursor.fetchall()

    conn.close()

    return data


# =====================================================
# DETAIL COMPLAINT
# =====================================================

def get_complaint(nomor_tiket):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM complaint
    WHERE nomor_tiket=?
    """, (nomor_tiket,))

    data = cursor.fetchone()

    conn.close()

    return data


# =====================================================
# UPDATE STATUS
# =====================================================

def update_status(nomor_tiket, status):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE complaint
        SET
            status = ?,
            updated_at = datetime('now','localtime')
        WHERE nomor_tiket = ?
    """, (status, nomor_tiket))

    conn.commit()
    conn.close()


# =====================================================
# EDIT COMPLAINT
# =====================================================

def edit_complaint(data):

    """
    data =
    (
        jenis,
        prioritas,
        deskripsi,
        status,
        updated_at,
        nomor_tiket
    )
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE complaint
    SET

        jenis=?,
        prioritas=?,
        deskripsi=?,
        status=?,
        updated_at=?

    WHERE nomor_tiket=?
    """, data)

    conn.commit()
    conn.close()


# =====================================================
# HAPUS COMPLAINT
# =====================================================

def hapus_complaint(nomor_tiket):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        foto,
        video
    FROM complaint
    WHERE nomor_tiket=?
    """, (nomor_tiket,))

    file = cursor.fetchone()

    cursor.execute("""
    DELETE FROM complaint
    WHERE nomor_tiket=?
    """, (nomor_tiket,))

    conn.commit()
    conn.close()

    return file


# =====================================================
# DASHBOARD
# =====================================================

def dashboard_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM complaint")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM complaint WHERE status='OPEN'")
    open_case = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM complaint WHERE status='PROGRESS'")
    progress = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM complaint WHERE status='CLOSED'")
    closed = cursor.fetchone()[0]

    conn.close()

    return {
        "total": total,
        "open": open_case,
        "progress": progress,
        "closed": closed
    }


# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":

    create_database()

    print("=" * 50)
    print("Warehouse Complaint Management System")
    print("Database berhasil dibuat.")
    print("=" * 50)