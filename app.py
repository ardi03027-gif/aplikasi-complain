import streamlit as st
from database import create_database
from config import APP_NAME
from complaint import complaint_page

# ==============================
# Konfigurasi Halaman
# ==============================
st.set_page_config(
    page_title=APP_NAME,
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================
# Membuat database jika belum ada
# ==============================
create_database()

# ==============================
# Session Login
# ==============================
if "login" not in st.session_state:
    st.session_state.login = False

if "user" not in st.session_state:
    st.session_state.user = ""

# ==============================
# Halaman Login (sementara)
# ==============================
if not st.session_state.login:

    st.markdown(
        "<h1 style='text-align:center;'>📦 Warehouse Complaint Management System</h1>",
        unsafe_allow_html=True
    )

    st.markdown("---")

    col1, col2, col3 = st.columns([1,2,1])

    with col2:

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login", use_container_width=True):

            if username == "admin" and password == "admin123":

                st.session_state.login = True
                st.session_state.user = username

                st.rerun()

            else:
                st.error("Username atau Password salah")

    st.stop()

# ==============================
# Sidebar
# ==============================
st.sidebar.success(f"Login : {st.session_state.user}")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Dashboard",
        "Complaint",
        "Shipment",
        "Report",
        "KPI",
        "Setting"
    ]
)

if st.sidebar.button("Logout"):

    st.session_state.login = False
    st.session_state.user = ""

    st.rerun()

# ==============================
# Dashboard
# ==============================

if menu == "Dashboard":

    st.title("📊 Dashboard")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Complaint", 0)
    c2.metric("Open", 0)
    c3.metric("Progress", 0)
    c4.metric("Closed", 0)

    st.divider()

    st.info("Grafik Dashboard akan dibuat pada Sprint berikutnya.")

# ==============================

elif menu == "Complaint":
    complaint_page()
# ==============================

elif menu == "Shipment":

    import pandas as pd

    from database import (
        tambah_shipment,
        tampil_shipment,
        hapus_shipment
    )

    st.title("🚚 Master Shipment")

    st.divider()

    with st.form("shipment"):

        col1,col2 = st.columns(2)

        with col1:

            id_shipment = st.text_input("ID Shipment")

            id_cabang = st.text_input("ID Cabang")

            nama_pic = st.text_input("Nama PIC")

            cabang = st.text_input("Cabang")

        with col2:

            tanggal = st.date_input("Tanggal Kirim")

            jumlah_box = st.number_input(
                "Jumlah Box",
                min_value=1,
                value=1
            )

            status = st.selectbox(
                "Status",
                [
                    "READY",
                    "LOADING",
                    "DELIVERED"
                ]
            )

        simpan = st.form_submit_button("💾 Simpan Shipment")

        if simpan:

            try:

                tambah_shipment((
                    id_shipment,
                    id_cabang,
                    nama_pic,
                    cabang,
                    str(tanggal),
                    jumlah_box,
                    status
                ))

                st.success("Shipment berhasil disimpan")

                st.rerun()

            except Exception as e:

                st.error(e)

    st.divider()

    st.subheader("Data Shipment")

    data = tampil_shipment()

    if len(data)>0:

        df = pd.DataFrame(
            data,
            columns=[
                "ID Shipment",
                "ID Cabang",
                "Nama PIC",
                "Cabang",
                "Tanggal",
                "Jumlah Box",
                "Status"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True
        )

        st.download_button(
            "📥 Export Excel",
            data=df.to_csv(index=False),
            file_name="shipment.csv",
            mime="text/csv"
        )

        st.subheader("Hapus Shipment")

        pilih = st.selectbox(
            "Pilih Shipment",
            df["ID Shipment"]
        )

        if st.button("🗑 Hapus"):

            hapus_shipment(pilih)

            st.success("Data berhasil dihapus")

            st.rerun()

    else:

        st.info("Belum ada data Shipment")