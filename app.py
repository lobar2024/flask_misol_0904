from flask import Flask, render_template

app = Flask(__name__)

mahsulotlar = ["Noutbuk", "Telefon", "Planshet", "Qulaqchin", "Kamera"]

@app.route('/')
def home():
    return render_template('index.html', mahsulotlar=mahsulotlar)

@app.route('/mahsulot/<int:indeks>')
def mahsulot(indeks):
    if 0 <= indeks < len(mahsulotlar):
        mah = mahsulotlar[indeks]
    else:
        mah = 'Xatolik yuz berdi'

    return render_template('mahsulot.html', mah=mah)

@app.route('/mah/qidiruv/<name>')
def find(name):
    if name.lower() in list(map(lambda mah: mah.lower(), mahsulotlar)):
        res = f'Topildi: {name.capitalize()}'
    else:
        res = f'Bu {name.capitalize()} nom topilmadi'

    return render_template('find.html', res=res)

if __name__ == '__main__':
    app.run(debug=True)
