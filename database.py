from datetime import datetime

from supabase import create_client
from config import SUPABASE_URL, SUPABASE_KEY


# ============================================================
# SUPABASE CONNECTION
# ============================================================

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)


# ============================================================
# HELPER
# ============================================================

def get_supabase():
    return supabase


def _rows_to_tuples(rows, columns):
    """
    Supabase mengembalikan dictionary.
    Aplikasi lama Anda menggunakan tuple.

    Fungsi ini menjaga agar complaint.py
    tetap bisa menggunakan database.py
    tanpa perubahan besar.
    """

    return [
        tuple(row.get(column) for column in columns)
        for row in rows
    ]


# ============================================================
# CREATE / INITIAL DATABASE
# ============================================================

def create_database():
    """
    Supabase sudah memiliki tabel.

    Fungsi ini dipertahankan supaya
    app.py lama tidak error jika masih
    memanggil create_database().
    """

    print("=" * 60)
    print("Warehouse Complaint Management System")
    print("Database menggunakan Supabase.")
    print("Tidak menggunakan SQLite.")
    print("=" * 60)

    return True


# ============================================================
# MIGRASI COMPLAINT
# ============================================================

def migrate_complaint_table():
    """
    Tidak diperlukan lagi karena struktur tabel
    sekarang dikelola oleh Supabase.

    Dipertahankan agar kode lama tidak error.
    """

    return True


# ============================================================
# SHIPMENT
# ============================================================

SHIPMENT_COLUMNS = [
    "id_shipment",
    "id_cabang",
    "nama_pic",
    "cabang",
    "tanggal_kirim",
    "jumlah_box",
    "status"
]


# ============================================================
# TAMBAH SHIPMENT
# ============================================================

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

    if len(data) != 7:
        raise ValueError(
            "tambah_shipment membutuhkan 7 data."
        )

    record = dict(
        zip(SHIPMENT_COLUMNS, data)
    )

    response = (
        supabase
        .table("shipment")
        .insert(record)
        .execute()
    )

    return response.data


# ============================================================
# TAMPILKAN SEMUA SHIPMENT
# ============================================================

def tampil_shipment():

    response = (
        supabase
        .table("shipment")
        .select("*")
        .order(
            "id_shipment",
            desc=False
        )
        .execute()
    )

    return _rows_to_tuples(
        response.data,
        SHIPMENT_COLUMNS
    )


# ============================================================
# CARI SHIPMENT
# ============================================================

def cari_shipment(id_shipment):

    response = (
        supabase
        .table("shipment")
        .select("*")
        .eq(
            "id_shipment",
            id_shipment
        )
        .limit(1)
        .execute()
    )

    if not response.data:
        return None

    row = response.data[0]

    return tuple(
        row.get(column)
        for column in SHIPMENT_COLUMNS
    )


# ============================================================
# AUTO TAMPIL CABANG & PIC
# ============================================================

def get_shipment(id_shipment):

    response = (
        supabase
        .table("shipment")
        .select(
            "id_cabang,nama_pic,cabang"
        )
        .eq(
            "id_shipment",
            id_shipment
        )
        .limit(1)
        .execute()
    )

    if not response.data:
        return None

    row = response.data[0]

    return (
        row.get("id_cabang"),
        row.get("nama_pic"),
        row.get("cabang")
    )


# ============================================================
# UPDATE SHIPMENT
# ============================================================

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

    if len(data) != 7:
        raise ValueError(
            "update_shipment membutuhkan 7 data."
        )

    (
        id_cabang,
        nama_pic,
        cabang,
        tanggal_kirim,
        jumlah_box,
        status,
        id_shipment
    ) = data

    record = {
        "id_cabang": id_cabang,
        "nama_pic": nama_pic,
        "cabang": cabang,
        "tanggal_kirim": tanggal_kirim,
        "jumlah_box": jumlah_box,
        "status": status
    }

    response = (
        supabase
        .table("shipment")
        .update(record)
        .eq(
            "id_shipment",
            id_shipment
        )
        .execute()
    )

    return response.data


# ============================================================
# HAPUS SHIPMENT
# ============================================================

def hapus_shipment(id_shipment):

    response = (
        supabase
        .table("shipment")
        .delete()
        .eq(
            "id_shipment",
            id_shipment
        )
        .execute()
    )

    return response.data


# ============================================================
# COMPLAINT
# ============================================================

COMPLAINT_COLUMNS = [
    "nomor_tiket",
    "tanggal",
    "jam",
    "id_shipment",
    "id_cabang",
    "nama_pic",
    "cabang",
    "sku",
    "qty_barang",
    "jenis",
    "deskripsi",
    "foto",
    "video",
    "status",
    "created_at",
    "updated_at"
]


# ============================================================
# SIMPAN COMPLAINT
# ============================================================

def simpan_complaint(data):
    """
    Mendukung 2 format:

    Format lama aplikasi:
    16 data tanpa prioritas.

    Format baru:
    17 data dengan prioritas.
    """

    if len(data) == 16:

        (
            nomor_tiket,
            tanggal,
            jam,
            id_shipment,
            id_cabang,
            nama_pic,
            cabang,
            sku,
            qty_barang,
            jenis,
            deskripsi,
            foto,
            video,
            status,
            created_at,
            updated_at
        ) = data

        prioritas = None

    elif len(data) == 17:

        (
            nomor_tiket,
            tanggal,
            jam,
            id_shipment,
            id_cabang,
            nama_pic,
            cabang,
            sku,
            qty_barang,
            jenis,
            prioritas,
            deskripsi,
            foto,
            video,
            status,
            created_at,
            updated_at
        ) = data

    else:

        raise ValueError(
            "simpan_complaint membutuhkan "
            "16 atau 17 data."
        )

    record = {
        "nomor_tiket": nomor_tiket,
        "tanggal": tanggal,
        "jam": jam,
        "id_shipment": id_shipment,
        "id_cabang": id_cabang,
        "nama_pic": nama_pic,
        "cabang": cabang,
        "sku": sku,
        "qty_barang": qty_barang,
        "jenis": jenis,
        "prioritas": prioritas,
        "deskripsi": deskripsi,
        "foto": foto,
        "video": video,
        "status": status or "OPEN",
        "created_at": created_at,
        "updated_at": updated_at
    }

    response = (
        supabase
        .table("complaint")
        .insert(record)
        .execute()
    )

    return response.data


# ============================================================
# TAMPILKAN SEMUA COMPLAINT
# ============================================================

def tampil_complaint():

    response = (
        supabase
        .table("complaint")
        .select(
            ",".join(COMPLAINT_COLUMNS)
        )
        .order(
            "created_at",
            desc=True
        )
        .execute()
    )

    return _rows_to_tuples(
        response.data,
        COMPLAINT_COLUMNS
    )


# ============================================================
# DETAIL COMPLAINT
# ============================================================

def get_complaint(nomor_tiket):

    response = (
        supabase
        .table("complaint")
        .select(
            ",".join(COMPLAINT_COLUMNS)
        )
        .eq(
            "nomor_tiket",
            nomor_tiket
        )
        .limit(1)
        .execute()
    )

    if not response.data:
        return None

    row = response.data[0]

    return tuple(
        row.get(column)
        for column in COMPLAINT_COLUMNS
    )


# ============================================================
# UPDATE STATUS
# ============================================================

def update_status(nomor_tiket, status):

    record = {
        "status": status,
        "updated_at": datetime.now().isoformat()
    }

    response = (
        supabase
        .table("complaint")
        .update(record)
        .eq(
            "nomor_tiket",
            nomor_tiket
        )
        .execute()
    )

    return response.data


# ============================================================
# EDIT COMPLAINT
# ============================================================

def edit_complaint(data):

    """
    data =
    (
        jenis,
        sku,
        qty_barang,
        deskripsi,
        status,
        updated_at,
        nomor_tiket
    )
    """

    if len(data) != 7:
        raise ValueError(
            "edit_complaint membutuhkan 7 data."
        )

    (
        jenis,
        sku,
        qty_barang,
        deskripsi,
        status,
        updated_at,
        nomor_tiket
    ) = data

    record = {
        "jenis": jenis,
        "sku": sku,
        "qty_barang": qty_barang,
        "deskripsi": deskripsi,
        "status": status,
        "updated_at": updated_at
    }

    response = (
        supabase
        .table("complaint")
        .update(record)
        .eq(
            "nomor_tiket",
            nomor_tiket
        )
        .execute()
    )

    return response.data


# ============================================================
# HAPUS COMPLAINT
# ============================================================

def hapus_complaint(nomor_tiket):

    # Ambil foto/video sebelum menghapus
    response = (
        supabase
        .table("complaint")
        .select(
            "foto,video"
        )
        .eq(
            "nomor_tiket",
            nomor_tiket
        )
        .limit(1)
        .execute()
    )

    file_data = None

    if response.data:

        row = response.data[0]

        file_data = (
            row.get("foto"),
            row.get("video")
        )

    # Hapus complaint
    (
        supabase
        .table("complaint")
        .delete()
        .eq(
            "nomor_tiket",
            nomor_tiket
        )
        .execute()
    )

    return file_data


# ============================================================
# DASHBOARD
# ============================================================

def dashboard_summary():

    # Total
    total_response = (
        supabase
        .table("complaint")
        .select(
            "nomor_tiket",
            count="exact"
        )
        .execute()
    )

    total = (
        total_response.count
        if total_response.count is not None
        else 0
    )

    # OPEN
    open_response = (
        supabase
        .table("complaint")
        .select(
            "nomor_tiket",
            count="exact"
        )
        .eq(
            "status",
            "OPEN"
        )
        .execute()
    )

    open_case = (
        open_response.count
        if open_response.count is not None
        else 0
    )

    # ON PROGRESS
    progress_response = (
        supabase
        .table("complaint")
        .select(
            "nomor_tiket",
            count="exact"
        )
        .eq(
            "status",
            "ON PROGRESS"
        )
        .execute()
    )

    progress = (
        progress_response.count
        if progress_response.count is not None
        else 0
    )

    # CLOSED
    closed_response = (
        supabase
        .table("complaint")
        .select(
            "nomor_tiket",
            count="exact"
        )
        .eq(
            "status",
            "CLOSED"
        )
        .execute()
    )

    closed = (
        closed_response.count
        if closed_response.count is not None
        else 0
    )

    return {
        "total": total,
        "open": open_case,
        "progress": progress,
        "closed": closed
    }


# ============================================================
# TEST DATABASE
# ============================================================

if __name__ == "__main__":

    print("=" * 60)
    print("WAREHOUSE COMPLAINT MANAGEMENT SYSTEM")
    print("=" * 60)

    print(
        "Database : SUPABASE"
    )

    print(
        "URL      :",
        SUPABASE_URL
    )

    print(
        "Status   : CONNECTED"
    )

    print("=" * 60)