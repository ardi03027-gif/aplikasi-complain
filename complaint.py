import streamlit as st
import pandas as pd
import os
import uuid

from datetime import datetime

from database import (
    get_shipment,
    simpan_complaint,
    tampil_complaint,
    update_status,
    hapus_complaint
)

import os
import uuid

def complaint_page():

    st.title("📋 Complaint Management")

    # ==============================
    # Nomor Ticket Otomatis
    # ==============================

    now = datetime.now()

    nomor_tiket = "CMP-" + now.strftime("%Y%m%d-%H%M%S")

    tanggal = now.strftime("%d-%m-%Y")

    jam = now.strftime("%H:%M:%S")

    st.subheader("Informasi Complaint")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.text_input(
            "Nomor Ticket",
            value=nomor_tiket,
            disabled=True
        )

    with col2:
        st.text_input(
            "Tanggal",
            value=tanggal,
            disabled=True
        )

    with col3:
        st.text_input(
            "Jam",
            value=jam,
            disabled=True
        )

    st.divider()

    # ==============================
    # Shipment
    # ==============================

    id_shipment = st.text_input("ID Shipment")

    id_cabang = ""
    nama_pic = ""
    cabang = ""

    if id_shipment:

        data = get_shipment(id_shipment)

        if data:

            id_cabang = data[0]
            nama_pic = data[1]
            cabang = data[2]

        else:
            st.error("ID Shipment tidak ditemukan")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.text_input(
            "ID Cabang",
            value=id_cabang,
            disabled=True
        )

    with col2:
        st.text_input(
            "Nama PIC",
            value=nama_pic,
            disabled=True
        )

    with col3:
        st.text_input(
            "Cabang",
            value=cabang,
            disabled=True
        )

    st.divider()

    # ==============================
    # Complaint
    # ==============================

    jenis = st.selectbox(
        "Jenis Complaint",
        [
            "Kurang Barang",
            "Lebih Barang",
            "Barang Rusak",
            "Salah Barang",
            "Lainnya"
        ]
    )

    prioritas = st.selectbox(
        "Prioritas",
        [
            "Low",
            "Medium",
            "High",
            "Critical"
        ]
    )

    deskripsi = st.text_area(
        "Deskripsi Complaint"
    )

    st.subheader("Lampiran")

    foto_files = st.file_uploader(
        "Upload Foto",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True
    )

    video_file = st.file_uploader(
        "Upload Video",
        type=["mp4", "mov", "avi"]
    )

    status = st.selectbox(
        "Status",
        [
            "OPEN",
            "PROGRESS",
            "CLOSED"
        ]
    )

    st.divider()

    if st.button("💾 Simpan Complaint", use_container_width=True):

        if id_shipment == "":
            st.warning("Masukkan ID Shipment")
            return

        if id_cabang == "":
            st.warning("Shipment tidak ditemukan")
            return

        # =========================================
        # SIMPAN FOTO
        # =========================================

        foto_list = []

        if foto_files:

            os.makedirs("uploads/foto", exist_ok=True)

            for foto in foto_files:

                ext = foto.name.split(".")[-1]

                nama_file = f"{uuid.uuid4()}.{ext}"

                lokasi = os.path.join(
                    "uploads/foto",
                    nama_file
                )

                with open(lokasi, "wb") as f:
                    f.write(foto.getbuffer())

                foto_list.append(lokasi)

        # =========================================
        # SIMPAN VIDEO
        # =========================================

        video_path = ""

        if video_file:

            os.makedirs("uploads/video", exist_ok=True)

            ext = video_file.name.split(".")[-1]

            nama_video = f"{uuid.uuid4()}.{ext}"

            video_path = os.path.join(
                "uploads/video",
                nama_video
            )

            with open(video_path, "wb") as f:
                f.write(video_file.getbuffer())

        # =========================================
        # SIMPAN KE DATABASE
        # =========================================

        simpan_complaint(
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
                ",".join(foto_list),
                video_path,
                status,
                now.strftime("%Y-%m-%d %H:%M:%S"),
                now.strftime("%Y-%m-%d %H:%M:%S")
            )
        )

    st.success("✅ Complaint berhasil disimpan")

    st.divider()

    st.header("📄 Daftar Complaint")

    data = tampil_complaint()

    if len(data) == 0:

        st.info("Belum ada complaint")

    else:

        kolom = [
            "Nomor Tiket",
            "Tanggal",
            "Jam",
            "ID Shipment",
            "ID Cabang",
            "Nama PIC",
            "Cabang",
            "Jenis",
            "Prioritas",
            "Deskripsi",
            "Foto",
            "Video",
            "Status",
            "Created",
            "Updated"
        ]

        df = pd.DataFrame(data, columns=kolom)

        cari = st.text_input("🔍 Cari Complaint")

        if cari:

            df = df[
                df.astype(str)
                .apply(
                    lambda x: x.str.contains(
                        cari,
                        case=False,
                        na=False
                    )
                )
                .any(axis=1)
            ]

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("✏ Edit Status")

        pilih = st.selectbox(
            "Nomor Ticket",
            df["Nomor Tiket"],
            key="edit_ticket"
        )

        status_baru = st.selectbox(
            "Status Baru",
            [
                "OPEN",
                "PROGRESS",
                "CLOSED"
            ],
            key="status_baru"
        )

        if st.button("Update Status"):

            update_status(
                pilih,
                status_baru
            )

            st.success("Status berhasil diupdate")

            st.rerun()

        st.subheader("🗑 Hapus Complaint")

        hapus = st.selectbox(
            "Pilih Complaint",
            df["Nomor Tiket"],
            key="hapus"
        )

        if st.button("Hapus Complaint"):

            file = hapus_complaint(hapus)

            if file:

                foto = file[0]
                video = file[1]

                if foto:

                    for f in foto.split(","):

                        if os.path.exists(f):
                            os.remove(f)

                if video:

                    if os.path.exists(video):
                        os.remove(video)

            st.success("Complaint berhasil dihapus")

            st.rerun()