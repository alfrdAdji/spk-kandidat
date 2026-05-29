from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/hitung', methods=['POST'])
def hitung():
    data = request.get_json()

    kandidat = data.get('kandidat', [])
    bobot    = data.get('bobot', {})

    if not kandidat:
        return jsonify({'error': 'Tidak ada kandidat.'}), 400

    b_skill      = float(bobot.get('skill', 0))
    b_pengalaman = float(bobot.get('pengalaman', 0))
    b_attitude   = float(bobot.get('attitude', 0))

    hasil = []
    for k in kandidat:
        nilai = (
            b_skill      * float(k.get('skill', 0)) +
            b_pengalaman * float(k.get('pengalaman', 0)) +
            b_attitude   * float(k.get('attitude', 0))
        )
        hasil.append({
            'nama' : k['nama'],
            'nilai': round(nilai, 2)
        })

    hasil.sort(key=lambda x: x['nilai'], reverse=True)

    return jsonify({'hasil': hasil})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
