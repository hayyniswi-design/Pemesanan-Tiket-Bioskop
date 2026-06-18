import pandas as pd
import os

BOOKING_FILE = "database/bookings.csv"
SEAT_FILE = "database/seats.csv"


def generate_seats():
    seats = []
    rows = ["A", "B", "C", "D", "E"]

    for row in rows:
        for number in range(1, 6):
            seats.append(f"{row}{number}")

    return seats


def calculate_total(price, qty):
    return price * qty


def save_booking(username, film, studio, jadwal, kursi, total, payment):
    if os.path.exists(BOOKING_FILE):
        try:
            df = pd.read_csv(BOOKING_FILE)
        except:
            df = pd.DataFrame(columns=[
                "username",
                "film",
                "studio",
                "jadwal",
                "kursi",
                "total",
                "payment"
            ])
    else:
        df = pd.DataFrame(columns=[
            "username",
            "film",
            "studio",
            "jadwal",
            "kursi",
            "total",
            "payment"
        ])

    new_data = pd.DataFrame(
        [[username, film, studio, jadwal, kursi, total, payment]],
        columns=[
            "username",
            "film",
            "studio",
            "jadwal",
            "kursi",
            "total",
            "payment"
        ]
    )

    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(BOOKING_FILE, index=False)


def get_history(username):
    if not os.path.exists(BOOKING_FILE):
        return pd.DataFrame()

    df = pd.read_csv(BOOKING_FILE)
    return df[df["username"] == username]


def get_booked_seats(film, jadwal):
    if not os.path.exists(SEAT_FILE):
        return []

    try:
        df = pd.read_csv(SEAT_FILE)
    except:
        return []

    booked = df[
        (df["film"] == film) &
        (df["jadwal"] == jadwal)
    ]

    return booked["kursi"].tolist()


def save_seat(film, jadwal, kursi):
    if os.path.exists(SEAT_FILE):
        try:
            df = pd.read_csv(SEAT_FILE)
        except:
            df = pd.DataFrame(columns=[
                "film", "jadwal", "kursi", "status"
            ])
    else:
        df = pd.DataFrame(columns=[
            "film", "jadwal", "kursi", "status"
        ])

    existing = df[
        (df["film"] == film) &
        (df["jadwal"] == jadwal) &
        (df["kursi"] == kursi)
    ]

    if not existing.empty:
        return False

    new_row = pd.DataFrame(
        [[film, jadwal, kursi, "booked"]],
        columns=["film", "jadwal", "kursi", "status"]
    )

    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(SEAT_FILE, index=False)

    return True