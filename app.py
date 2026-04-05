from flask import Flask, render_template, request
app = Flask(__name__)

def hitung_pph(pendapatan_tahunan):
    # Contoh tarif pajak progresif sederhana (asumsi dalam Rupiah)
    # 0 - 60jt: 5%
    # 60jt - 250jt: 15%
    # > 250jt: 25%
    
    pajak = 0
    if pendapatan_tahunan <= 60000000:
        pajak = pendapatan_tahunan * 0.05
    elif pendapatan_tahunan <= 250000000:
        pajak = (60000000 * 0.05) + ((pendapatan_tahunan - 60000000) * 0.15)
    else:
        pajak = (60000000 * 0.05) + (190000000 * 0.15) + ((pendapatan_tahunan - 250000000) * 0.25)
    
    return pajak

@app.route('/', methods=['GET', 'POST'])
def index():
    hasil_pajak = None
    pendapatan = None
    
    if request.method == 'POST':
        pendapatan = float(request.form.get('pendapatan', 0))
        hasil_pajak = hitung_pph(pendapatan)
        
    return render_template('index.html', pajak=hasil_pajak, pendapatan=pendapatan)

if __name__ == '__main__':
    app.run(debug=True)