import streamlit as st

st.set_page_config(page_title="Kasir Sederhana", page_icon="🧾")

# produk
PRODUK = {
    "Mie instan": 3500,
    "Kopi sachet": 2000,
    "Susu UHT 1 L": 19000,
}

def hitung_diskon(subtotal, member):
    """Hitung persen diskon dari total belanja + bonus member."""
    if subtotal >= 200000:
        persen = 15
    elif subtotal >= 100000:
        persen = 10
    elif subtotal >= 50000:
        persen = 5
    else:
        persen = 0

    return persen


def rupiah(angka):
    return "Rp {:,.0f}".format(angka).replace(",", ".")


#keranjang
if "keranjang" not in st.session_state:
    st.session_state.keranjang = []


st.title("🧾 Kasir Sederhana")
st.caption("Pilih barang, tambahkan ke keranjang, lalu lihat diskon otomatis."
)
nama = st.text_input("Nama pelanggan", placeholder="Contoh: Budi")
member = st.radio("Status member", ["Non-member", "Silver", "Gold"], horizontal=True)
col1, col2 = st.columns([3, 1])
with col1:
    barang = st.selectbox("Pilih barang", list(PRODUK.keys()))
with col2:
    jumlah = st.number_input("Jumlah", min_value=1, max_value=100, value=1, step=1)

tombol1, tombol2 = st.columns(2)
if tombol1.button("➕ Tambah ke keranjang", use_container_width=True):
    st.session_state.keranjang.append(
        {
            "Barang": barang,
            "Harga": PRODUK[barang],
            "Jumlah": jumlah,
            "Total": PRODUK[barang] * jumlah,
        }
    )

st.divider()

if len(st.session_state.keranjang) == 0:
    st.info("Keranjang masih kosong.")
else:
    st.subheader("Keranjang belanja")
    st.table(st.session_state.keranjang)

    subtotal = 0
    for item in st.session_state.keranjang:
        subtotal += item["Total"]

    persen = hitung_diskon(subtotal, member)
    potongan = subtotal * persen / 100
    total_bayar = subtotal - potongan

    
    m1, m2, m3 = st.columns(3)
    m1.metric("Subtotal", rupiah(subtotal))
    m2.metric("Diskon", f"{persen}%", delta=f"-{rupiah(potongan)}", delta_color="inverse")
    m3.metric("Total bayar", rupiah(total_bayar))

    if persen == 0:
        st.caption("Belanja minimal Rp 50.000 untuk mendapat diskon.")

    st.divider()
    uang = st.number_input("Uang dibayarkan (Rp)", min_value=0, step=1000, value=0)

    if uang == 0:
        pass
    elif uang >= total_bayar:
        sapaan = nama if nama else "Pelanggan"
        st.success(f"Terima kasih, {sapaan}! Kembalian: {rupiah(uang - total_bayar)}")
    else:
        st.error(f"Uang kurang {rupiah(total_bayar - uang)}")