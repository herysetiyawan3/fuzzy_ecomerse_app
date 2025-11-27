from flask import Flask, render_template, request, redirect, url_for, flash, session
import sys
import os

from fuzzy_logic.model import define_fuzzy_variables, define_membership_functions, create_control_system, classify_satisfaction
from fuzzy_logic.rules import define_customer_satisfaction_rules

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_super_secret_key_here' # Ganti dengan kunci rahasia yang kuat!

# Inisialisasi sistem fuzzy sekali saat aplikasi dimulai
try:
    wp, kp, rcs, hp, kd, ks, kep = define_fuzzy_variables()
    define_membership_functions(wp, kp, rcs, hp, kd, ks, kep)
    rules = define_customer_satisfaction_rules(wp, kp, rcs, hp, kd, ks, kep)
    # Simpan sistem kontrol fuzzy di global scope atau sebagai atribut app
    fuzzy_sim, kepuasan_output, _, _, _, _, _, _ = create_control_system(rules)
    print("Sistem Fuzzy berhasil diinisialisasi.")
except Exception as e:
    print(f"Error saat inisialisasi sistem fuzzy: {e}")
    fuzzy_sim = None # Set None jika inisialisasi gagal

@app.route('/')
def root():
    return redirect(url_for('beranda'))

@app.route('/beranda')
def beranda():
    return render_template('beranda.html')

@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/calculate_satisfaction', methods=['POST'])
def calculate_satisfaction():
    if fuzzy_sim is None:
        flash("Sistem fuzzy tidak dapat diinisialisasi. Mohon periksa konfigurasi server.", "error")
        return redirect(url_for('index'))

    try:
        # Ambil data dari form
        waktu_pengiriman_val = int(request.form['waktu_pengiriman'])
        kualitas_produk_val = int(request.form['kualitas_produk'])
        respon_cs_val = int(request.form['respon_cs'])
        harga_produk_val = int(request.form['harga_produk'])
        kejelasan_deskripsi_val = int(request.form['kejelasan_deskripsi'])
        kesesuaian_produk_val = int(request.form['kesesuaian_produk'])

        # Validasi rentang input
        if not (1 <= waktu_pengiriman_val <= 10):
            raise ValueError("Waktu Pengiriman harus antara 1 dan 10 hari.")
        if not (1 <= kualitas_produk_val <= 5):
            raise ValueError("Kualitas Produk harus antara 1 dan 5 bintang.")
        if not (0 <= respon_cs_val <= 100):
            raise ValueError("Respon Customer Service harus antara 0 dan 100.")
        if not (1 <= harga_produk_val <= 10):
            raise ValueError("Harga Produk harus antara 1 dan 10.")
        if not (1 <= kejelasan_deskripsi_val <= 10):
            raise ValueError("Kejelasan Deskripsi harus antara 1 dan 10.")
        if not (1 <= kesesuaian_produk_val <= 10):
            raise ValueError("Kesesuaian Produk harus antara 1 dan 10.")

        # Set input ke sistem fuzzy
        fuzzy_sim.input['waktu_pengiriman'] = waktu_pengiriman_val
        fuzzy_sim.input['kualitas_produk'] = kualitas_produk_val
        fuzzy_sim.input['respon_cs'] = respon_cs_val
        fuzzy_sim.input['harga_produk'] = harga_produk_val
        fuzzy_sim.input['kejelasan_deskripsi'] = kejelasan_deskripsi_val
        fuzzy_sim.input['kesesuaian_produk'] = kesesuaian_produk_val

        # Komputasi hasil
        fuzzy_sim.compute()

        # Dapatkan skor dan klasifikasikan
        satisfaction_score = fuzzy_sim.output['kepuasan']
        satisfaction_level = classify_satisfaction(satisfaction_score)

        # Simpan jawaban dan hasil ke session
        session['hasil_jawaban'] = {
            'Berapa hari waktu pengiriman pesanan Anda?': waktu_pengiriman_val,
            'Beri nilai kualitas produk yang Anda terima (bintang):': kualitas_produk_val,
            'Berapa menit respon customer service?': respon_cs_val,
            'Beri nilai harga produk menurut Anda:': harga_produk_val,
            'Beri nilai kejelasan deskripsi produk:': kejelasan_deskripsi_val,
            'Seberapa sesuai produk dengan deskripsi?': kesesuaian_produk_val
        }
        session['hasil_score'] = satisfaction_score
        session['hasil_level'] = satisfaction_level
        return redirect(url_for('hasil'))

    except ValueError as e:
        error_message = f"Input tidak valid: {e}. Mohon masukkan angka sesuai rentang yang diminta."
        return render_template('index.html', error_message=error_message)
    except KeyError as e:
        error_message = f"Terjadi kesalahan komputasi fuzzy (KeyError: {e}). Sistem tidak dapat menentukan skor. Ini mungkin berarti kombinasi input tidak memicu aturan apa pun atau aktivasi terlalu rendah. Periksa kembali aturan fuzzy dan fungsi keanggotaan Anda."
        return render_template('index.html', error_message=error_message)
    except Exception as e:
        error_message = f"Terjadi kesalahan tak terduga: {e}"
        return render_template('index.html', error_message=error_message)

@app.route('/hasil')
def hasil():
    jawaban = session.get('hasil_jawaban', {})
    score = session.get('hasil_score', None)
    level = session.get('hasil_level', None)
    return render_template('hasil.html', jawaban=jawaban, satisfaction_score=score, satisfaction_level=level)

if __name__ == '__main__':
    app.run(debug=True)