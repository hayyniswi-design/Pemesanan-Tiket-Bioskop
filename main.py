import streamlit as st
from modules.auth import login, register
from modules.movie import get_movies
from modules.booking import (
    generate_seats,
    calculate_total,
    save_booking,
    get_history,
    get_booked_seats,
    save_seat
)
from modules.payment import process_payment
from modules.ticket import create_ticket

st.set_page_config(page_title="Cinema Booking", layout="wide")

st.markdown("""
<style>
.main {
    background-color:#111111;
}
h1,h2,h3 {
    color:gold;
}
.hero {
    background: linear-gradient(135deg,#111,#440000);
    padding:30px;
    border-radius:20px;
    text-align:center;
    margin-bottom:20px;
}
.stButton > button {
    width:100%;
    border-radius:10px;
}
</style>
""", unsafe_allow_html=True)

TOTAL_SEATS = 25

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "selected_seat" not in st.session_state:
    st.session_state.selected_seat = None


if not st.session_state.logged_in:

    st.markdown("""
    <div class="hero">
        <h1>🎬 CINEMA XXI BOOKING</h1>
        <p>Pesan tiket bioskop tanpa antre</p>
    </div>
    """, unsafe_allow_html=True)

    menu = st.sidebar.selectbox(
        "Menu",
        ["Login", "Register"]
    )

    if menu == "Register":
        st.subheader("Register")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Daftar"):
            if register(username, password):
                st.success("Registrasi berhasil")
            else:
                st.error("Username sudah ada")

    else:
        st.subheader("Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if login(username, password):
                st.session_state.logged_in = True
                st.session_state.user = username
                st.rerun()
            else:
                st.error("Login gagal")


else:
    menu = st.sidebar.selectbox(
        "Menu",
        ["Booking Tiket", "Riwayat", "Logout"]
    )

    if menu == "Booking Tiket":
        st.title("🎬 Booking Tiket Bioskop")

        movies = get_movies()

        selected_movie = st.selectbox(
            "Pilih Film",
            movies["judul"]
        )

        movie_data = movies[
            movies["judul"] == selected_movie
        ].iloc[0]

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Informasi Film")
            st.write("Judul:", movie_data["judul"])
            st.write("Genre:", movie_data["genre"])
            st.write("Durasi:", f"{movie_data['durasi']} menit")

        with col2:
            st.write("Harga:", f"Rp {movie_data['harga']}")
            st.write("Studio:", movie_data["studio"])

        studio = movie_data["studio"]

        jadwal = st.selectbox(
            "Pilih Jadwal",
            movie_data["jadwal"].split(",")
        )

        booked_seats = get_booked_seats(
            selected_movie,
            jadwal
        )

        all_seats = generate_seats()

        st.subheader("Pilih Kursi")

        cols = st.columns(5)

        for i, seat in enumerate(all_seats):
            disabled = seat in booked_seats

            with cols[i % 5]:
                if st.button(
                    seat,
                    key=f"seat_{seat}",
                    disabled=disabled
                ):
                    st.session_state.selected_seat = seat

        booked_count = len(booked_seats)
        available = TOTAL_SEATS - booked_count

        st.info(
            f"Kursi terisi: {booked_count}/{TOTAL_SEATS} | "
            f"Sisa: {available}"
        )

        if st.session_state.selected_seat:
            st.success(
                f"Kursi terpilih: {st.session_state.selected_seat}"
            )

        jumlah = st.number_input(
            "Jumlah Tiket",
            min_value=1,
            max_value=10
        )

        payment_method = st.selectbox(
            "Metode Pembayaran",
            ["Cash", "Transfer", "QRIS"]
        )

        total = calculate_total(
            movie_data["harga"],
            jumlah
        )

        st.subheader("Konfirmasi Pesanan")

        st.info(f"""
Film: {selected_movie}

Studio: {studio}

Jadwal: {jadwal}

Kursi: {st.session_state.selected_seat}

Jumlah: {jumlah}

Total: Rp {total}
        """)

        confirm = st.checkbox(
            "Saya yakin data pemesanan sudah benar"
        )

        bayar = st.number_input(
            "Masukkan Nominal Pembayaran",
            min_value=0
        )

        if st.button("Bayar"):
            if not st.session_state.selected_seat:
                st.warning("Pilih kursi dulu")
                st.stop()

            if not confirm:
                st.warning("Konfirmasi dulu")
                st.stop()

            success, change = process_payment(total, bayar)

            if success:
                save_seat(
                    selected_movie,
                    jadwal,
                    st.session_state.selected_seat
                )

                save_booking(
                    st.session_state.user,
                    selected_movie,
                    studio,
                    jadwal,
                    st.session_state.selected_seat,
                    total,
                    payment_method
                )

                ticket_path = create_ticket(
                    st.session_state.user,
                    selected_movie,
                    studio,
                    jadwal,
                    st.session_state.selected_seat,
                    total
                )

                st.success("Pembayaran berhasil!")
                st.balloons()
                st.write("Kembalian:", change)

                with open(ticket_path, "rb") as file:
                    st.download_button(
                        "Cetak Tiket",
                        file,
                        file_name="ticket.pdf"
                    )
            else:
                st.error("Pembayaran gagal")

    elif menu == "Riwayat":
        st.title("Riwayat Transaksi")
        history = get_history(st.session_state.user)
        st.dataframe(history)

    elif menu == "Logout":
        st.session_state.logged_in = False
        st.session_state.selected_seat = None
        st.rerun()