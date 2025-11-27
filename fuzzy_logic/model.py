import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Fungsi untuk mendefinisikan variabel fuzzy

define_fuzzy_variables = None
def define_fuzzy_variables():
    """
    Mendefinisikan variabel Antecedent (input) dan Consequent (output) untuk sistem fuzzy.
    Mengembalikan:
        tuple: (waktu_pengiriman, kualitas_produk, respon_cs, harga_produk, kejelasan_deskripsi, kesesuaian_produk, kepuasan)
    """
    # Rentang Universe
    waktu_pengiriman = ctrl.Antecedent(np.arange(0, 11, 1), 'waktu_pengiriman') # 0 hari hingga 10 hari
    kualitas_produk = ctrl.Antecedent(np.arange(1, 6, 1), 'kualitas_produk') # 1 bintang hingga 5 bintang
    respon_cs = ctrl.Antecedent(np.arange(0, 101, 1), 'respon_cs')
    harga_produk = ctrl.Antecedent(np.arange(0, 11, 1), 'harga_produk')
    kejelasan_deskripsi = ctrl.Antecedent(np.arange(0, 11, 1), 'kejelasan_deskripsi')
    kesesuaian_produk = ctrl.Antecedent(np.arange(0, 11, 1), 'kesesuaian_produk')

    kepuasan = ctrl.Consequent(np.arange(0, 101, 1), 'kepuasan')
    return waktu_pengiriman, kualitas_produk, respon_cs, harga_produk, kejelasan_deskripsi, kesesuaian_produk, kepuasan

# Fungsi untuk mendefinisikan fungsi keanggotaan

def define_membership_functions(wp, kp, rcs, hp, kd, ks, kep):
    """
    Mendefinisikan fungsi keanggotaan (membership functions) untuk setiap variabel fuzzy.
    """
    # Waktu Pengiriman (Dalam Hari: 0=cepat, 10=lambat)
    wp['cepat'] = fuzz.trimf(wp.universe, [0, 0, 3])
    wp['sedang'] = fuzz.trimf(wp.universe, [2, 5, 8])
    wp['lambat'] = fuzz.trimf(wp.universe, [7, 10, 10])

    # Kualitas Produk (Dalam Bintang: 1=buruk, 5=sangat baik)
    kp['buruk'] = fuzz.trimf(kp.universe, [1, 1, 2])
    kp['baik'] = fuzz.trimf(kp.universe, [1, 3, 5])
    kp['sangat_baik'] = fuzz.trimf(kp.universe, [4, 5, 5])

    # Respon Customer Service (0=cepat, 100=lambat)
    rcs['cepat'] = fuzz.trimf(rcs.universe, [0, 0, 30])
    rcs['sedang'] = fuzz.trimf(rcs.universe, [20, 50, 80])
    rcs['lambat'] = fuzz.trimf(rcs.universe, [70, 100, 100])

    # Harga Produk (0=murah, 10=mahal)
    hp['murah'] = fuzz.trimf(hp.universe, [0, 0, 4])
    hp['sedang'] = fuzz.trimf(hp.universe, [3, 6, 9])
    hp['mahal'] = fuzz.trimf(hp.universe, [8, 10, 10])

    # Kejelasan Deskripsi (0=tidak jelas, 10=jelas)
    kd['tidak_jelas'] = fuzz.trimf(kd.universe, [0, 0, 4])
    kd['cukup'] = fuzz.trimf(kd.universe, [3, 6, 9])
    kd['jelas'] = fuzz.trimf(kd.universe, [8, 10, 10])

    # Kesesuaian Produk (0=tidak sesuai, 10=sesuai)
    ks['tidak_sesuai'] = fuzz.trimf(ks.universe, [0, 0, 4])
    ks['cukup_sesuai'] = fuzz.trimf(ks.universe, [3, 6, 9])
    ks['sangat_sesuai'] = fuzz.trimf(ks.universe, [8, 10, 10])

    # Tingkat Kepuasan Pelanggan (0=tidak puas, 100=puas)
    kep['tidak_puas'] = fuzz.trimf(kep.universe, [0, 0, 50])
    kep['cukup_puas'] = fuzz.trimf(kep.universe, [30, 60, 80])
    kep['puas'] = fuzz.trimf(kep.universe, [70, 100, 100])

# Fungsi untuk membuat sistem kontrol fuzzy

def create_control_system(rules):
    """
    Membuat sistem kontrol fuzzy Mamdani lengkap dengan variabel, fungsi keanggotaan, dan aturan.
    Parameter:
        rules (list): Daftar objek ctrl.Rule.
    Mengembalikan:
        tuple: (ctrl.ControlSystemSimulation, kepuasan_consequent, *antecedent_variables)
    """
    # Definisikan variabel dan fungsi keanggotaan
    wp, kp, rcs, hp, kd, ks, kep = define_fuzzy_variables()
    define_membership_functions(wp, kp, rcs, hp, kd, ks, kep)

    customer_satisfaction_ctrl = ctrl.ControlSystem(rules)
    customer_satisfaction_sim = ctrl.ControlSystemSimulation(customer_satisfaction_ctrl)

    return customer_satisfaction_sim, kep, wp, kp, rcs, hp, kd, ks

# Fungsi untuk mengklasifikasikan skor kepuasan

def classify_satisfaction(score):
    """
    Mengklasifikasikan skor kepuasan numerik ke dalam label linguistik.
    """
    if 0 <= score < 40:
        return "Tidak Puas"
    elif 40 <= score < 75:
        return "Cukup Puas"
    else: # 75 <= score <= 100
        return "Puas" 