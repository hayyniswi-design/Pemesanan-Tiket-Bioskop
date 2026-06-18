from fpdf import FPDF
import os

def create_ticket(username, film, studio, jadwal, kursi, total):
    if not os.path.exists("tickets"):
        os.makedirs("tickets")

    filename = f"tickets/{username}_{film}.pdf"

    pdf = FPDF('P','mm',(80,180))
    pdf.add_page()

    pdf.set_font("Arial",'B',16)
    pdf.cell(60,10,"CINEMA XXI",ln=True,align="C")

    pdf.set_font("Arial",'',11)
    pdf.cell(60,8,"====================",ln=True,align="C")
    pdf.cell(60,8,f"Film: {film}",ln=True)
    pdf.cell(60,8,f"Studio: {studio}",ln=True)
    pdf.cell(60,8,f"Jadwal: {jadwal}",ln=True)
    pdf.cell(60,8,f"Kursi: {kursi}",ln=True)
    pdf.cell(60,8,f"Nama: {username}",ln=True)
    pdf.cell(60,8,f"Total: Rp {total}",ln=True)
    pdf.cell(60,8,"====================",ln=True,align="C")
    pdf.cell(60,8,"Enjoy Your Movie!",ln=True,align="C")

    pdf.output(filename)
    return filename