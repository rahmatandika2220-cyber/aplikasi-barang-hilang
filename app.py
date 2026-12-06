
import streamlit as st
import pandas as pd
from datetime import date

# KONFIGURASI HALAMAN
st.set_page_config(
    page_title="Aplikasi Barang Hilang",
    page_icon="🔎",
    layout="wide"
)

# DATA SEMENTARA
if "barang" not in st.session_state:
    st.session_state.barang = [
        {
            "ID": 1,
            "Nama Barang": "Dompet Hitam",
            "Kategori": "Aksesoris",
            "Jenis": "Hilang",
            "Lokasi": "Kantin Kampus",
            "Tanggal": "2026-12-01",
            "Deskripsi": "Dompet berwarna hitam",
            "Status": "Belum ditemukan",
            "Kontak": "081234567890"
        },
        {
            "ID": 2,
            "Nama Barang": "Botol Minum",
            "Kategori": "Peralatan",
            "Jenis": "Temuan",
            "Lokasi": "Ruang Kelas",
            "Tanggal": "2026-12-02",
            "Deskripsi": "Botol minum warna biru",
            "Status": "Menunggu pemilik",
            "Kontak": "082345678901"
        }
    ]

# CSS TAMPILAN
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
}
[data-testid="stSidebar"] {
    background-color: #163b65;
}
[data-testid="stSidebar"] * {
    color: white;
}
.main-title {
    color: #163b65;
    font-size: 32px;
    font-weight: bold;
}
.subtitle {
    color: #64748b;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR NAVIGASI
st.sidebar.title("🔎 FIND IT")
st.sidebar.write("Aplikasi Barang Hilang")

halaman = st.sidebar.radio(
    "MENU UTAMA",
    [
        "🏠 Home",
        "📦 Barang Hilang",
        "🔍 Barang Temuan",
        "📋 Detail Barang"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Lost & Found Application")
st.sidebar.caption("Versi 1.0")

# DATAFRAME
df = pd.DataFrame(st.session_state.barang)

# HALAMAN 1: HOME
if halaman == "🏠 Home":

    st.markdown(
        '<p class="main-title">Selamat Datang di FIND IT</p>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<p class="subtitle">Platform untuk membantu menemukan barang yang hilang dan mengembalikan barang temuan.</p>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Barang", len(df))

    with col2:
        st.metric(
            "Barang Hilang",
            len(df[df["Jenis"] == "Hilang"])
        )

    with col3:
        st.metric(
            "Barang Temuan",
            len(df[df["Jenis"] == "Temuan"])
        )

    st.markdown("### 📌 Informasi Aplikasi")

    st.info(
        "FIND IT merupakan aplikasi sederhana "
        "yang membantu mahasiswa melaporkan barang "
        "yang hilang maupun barang yang ditemukan."
    )

    st.markdown("### 📋 Barang Terbaru")

    st.dataframe(
        df[["Nama Barang", "Jenis", "Lokasi", "Status"]],
        use_container_width=True,
        hide_index=True
    )

# HALAMAN 2: BARANG HILANG
elif halaman == "📦 Barang Hilang":

    st.markdown(
        '<p class="main-title">📦 Laporan Barang Hilang</p>',
        unsafe_allow_html=True
    )

    st.write("Laporkan barang yang kamu kehilangan.")

    with st.form("form_hilang"):

        nama = st.text_input("Nama Barang")
        kategori = st.selectbox(
            "Kategori Barang",
            ["Elektronik", "Aksesoris", "Dokumen",
             "Peralatan", "Lainnya"]
        )

        lokasi = st.text_input("Lokasi Terakhir")
        tanggal = st.date_input("Tanggal Kehilangan")
        deskripsi = st.text_area("Deskripsi Barang")
        kontak = st.text_input("Nomor Kontak")

        submit = st.form_submit_button(
            "Kirim Laporan Barang Hilang"
        )

        if submit:
            if nama and lokasi and deskripsi and kontak:
                st.session_state.barang.append({
                    "ID": len(st.session_state.barang) + 1,
                    "Nama Barang": nama,
                    "Kategori": kategori,
                    "Jenis": "Hilang",
                    "Lokasi": lokasi,
                    "Tanggal": str(tanggal),
                    "Deskripsi": deskripsi,
                    "Status": "Belum ditemukan",
                    "Kontak": kontak
                })

                st.success("Laporan barang hilang berhasil disimpan!")
                st.rerun()
            else:
                st.warning("Mohon lengkapi semua data.")

    st.markdown("### Daftar Barang Hilang")

    df = pd.DataFrame(st.session_state.barang)
    data_hilang = df[df["Jenis"] == "Hilang"]

    st.dataframe(
        data_hilang[["Nama Barang", "Kategori",
                     "Lokasi", "Tanggal", "Status"]],
        use_container_width=True,
        hide_index=True
    )

# HALAMAN 3: BARANG TEMUAN
elif halaman == "🔍 Barang Temuan":

    st.markdown(
        '<p class="main-title">🔍 Laporan Barang Temuan</p>',
        unsafe_allow_html=True
    )

    st.write(
        "Masukkan informasi barang yang kamu temukan "
        "agar pemiliknya dapat mengetahui keberadaan barang tersebut."
    )

    with st.form("form_temuan"):

        nama = st.text_input("Nama Barang yang Ditemukan")

        kategori = st.selectbox(
            "Kategori Barang",
            ["Elektronik", "Aksesoris", "Dokumen",
             "Peralatan", "Pakaian", "Lainnya"]
        )

        lokasi = st.text_input("Lokasi Barang Ditemukan")

        tanggal = st.date_input(
            "Tanggal Ditemukan",
            value=date.today()
        )

        deskripsi = st.text_area(
            "Deskripsi Barang",
            placeholder="Contoh: Botol minum warna biru..."
        )

        kontak = st.text_input(
            "Nomor Kontak Penemu"
        )

        submit = st.form_submit_button(
            "Simpan Barang Temuan"
        )

        if submit:
            if nama and lokasi and deskripsi and kontak:

                st.session_state.barang.append({
                    "ID": len(st.session_state.barang) + 1,
                    "Nama Barang": nama,
                    "Kategori": kategori,
                    "Jenis": "Temuan",
                    "Lokasi": lokasi,
                    "Tanggal": str(tanggal),
                    "Deskripsi": deskripsi,
                    "Status": "Menunggu pemilik",
                    "Kontak": kontak
                })

                st.success("Data barang temuan berhasil disimpan!")
                st.rerun()

            else:
                st.warning("Mohon lengkapi semua data terlebih dahulu.")

    st.markdown("---")
    st.markdown("### 📋 Daftar Barang Temuan")

    df = pd.DataFrame(st.session_state.barang)
    data_temuan = df[df["Jenis"] == "Temuan"]

    st.dataframe(
        data_temuan[
            ["ID", "Nama Barang", "Kategori",
             "Lokasi", "Tanggal", "Status"]
        ],
        use_container_width=True,
        hide_index=True
    )

# HALAMAN 4: DETAIL BARANG
elif halaman == "📋 Detail Barang":

    st.markdown(
        '<p class="main-title">📋 Detail Barang</p>',
        unsafe_allow_html=True
    )

    st.write("Lihat informasi lengkap barang hilang dan temuan.")

    df = pd.DataFrame(st.session_state.barang)

    if not df.empty:

        pilihan = st.selectbox(
            "Pilih Barang",
            df["ID"].tolist(),
            format_func=lambda x: (
                f'{x} - {df[df["ID"] == x]["Nama Barang"].iloc[0]}'
            )
        )

        detail = df[df["ID"] == pilihan].iloc[0]

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Informasi Barang")
            st.write("**Nama Barang:**", detail["Nama Barang"])
            st.write("**Kategori:**", detail["Kategori"])
            st.write("**Jenis:**", detail["Jenis"])
            st.write("**Lokasi:**", detail["Lokasi"])
            st.write("**Tanggal:**", detail["Tanggal"])

        with col2:
            st.markdown("### Informasi Tambahan")
            st.write("**Deskripsi:**", detail["Deskripsi"])
            st.write("**Status:**", detail["Status"])
            st.write("**Kontak:**", detail["Kontak"])

        st.markdown("---")

        status_baru = st.selectbox(
            "Ubah Status Barang",
            [
                "Belum ditemukan",
                "Menunggu pemilik",
                "Sudah ditemukan",
                "Sudah dikembalikan"
            ],
            index=[
                "Belum ditemukan",
                "Menunggu pemilik",
                "Sudah ditemukan",
                "Sudah dikembalikan"
            ].index(detail["Status"])
            if detail["Status"] in [
                "Belum ditemukan",
                "Menunggu pemilik",
                "Sudah ditemukan",
                "Sudah dikembalikan"
            ] else 0
        )

        if st.button("Update Status"):
            for barang in st.session_state.barang:
                if barang["ID"] == pilihan:
                    barang["Status"] = status_baru

            st.success("Status barang berhasil diperbarui!")
            st.rerun()

    else:
        st.info("Belum ada data barang.")
