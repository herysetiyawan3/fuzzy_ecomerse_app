from skfuzzy import control as ctrl

def define_customer_satisfaction_rules(wp, kp, rcs, hp, kd, ks, kep):
    """
    Mendefinisikan semua aturan fuzzy untuk sistem inferensi Mamdani kepuasan pelanggan.
    Aturan disusun untuk mencakup berbagai skenario input.
    Parameter:
        wp (ctrl.Antecedent): waktu_pengiriman
        kp (ctrl.Antecedent): kualitas_produk
        rcs (ctrl.Antecedent): respon_cs
        hp (ctrl.Antecedent): harga_produk
        kd (ctrl.Antecedent): kejelasan_deskripsi
        ks (ctrl.Antecedent): kesesuaian_produk
        kep (ctrl.Consequent): kepuasan
    Mengembalikan:
        list: Daftar objek ctrl.Rule.
    """
    rules = []

    # --- Kategori: PUAS ---
    rules.append(ctrl.Rule(
        wp['cepat'] & kp['sangat_baik'] & rcs['cepat'] & hp['murah'] & kd['jelas'] & ks['sangat_sesuai'],
        kep['puas']
    ))
    rules.append(ctrl.Rule(
        kp['sangat_baik'] & rcs['cepat'] & kd['jelas'] & ks['sangat_sesuai'],
        kep['puas']
    ))
    rules.append(ctrl.Rule(
        wp['cepat'] & hp['murah'] & ks['sangat_sesuai'],
        kep['puas']
    ))
    rules.append(ctrl.Rule(
        kp['sangat_baik'] & ~hp['mahal'] & ~rcs['lambat'] & ks['sangat_sesuai'],
        kep['puas']
    ))
    rules.append(ctrl.Rule(
        wp['cepat'] & ~rcs['lambat'] & ~kd['tidak_jelas'] & ks['sangat_sesuai'],
        kep['puas']
    ))
    rules.append(ctrl.Rule(
        (wp['cepat'] | rcs['cepat']) & kp['sangat_baik'] & ks['sangat_sesuai'],
        kep['puas']
    ))

    # --- Kategori: CUKUP PUAS ---
    rules.append(ctrl.Rule(
        wp['sedang'] & kp['baik'] & rcs['sedang'] & ks['cukup_sesuai'],
        kep['cukup_puas']
    ))
    rules.append(ctrl.Rule(
        hp['sedang'] & kd['cukup'] & ks['cukup_sesuai'],
        kep['cukup_puas']
    ))
    rules.append(ctrl.Rule(
        wp['cepat'] & kp['baik'] & hp['mahal'] & ks['cukup_sesuai'],
        kep['cukup_puas']
    ))
    rules.append(ctrl.Rule(
        wp['lambat'] & kp['sangat_baik'] & hp['murah'] & ks['cukup_sesuai'],
        kep['cukup_puas']
    ))
    rules.append(ctrl.Rule(
        rcs['cepat'] & kp['baik'] & ks['cukup_sesuai'],
        kep['cukup_puas']
    ))
    rules.append(ctrl.Rule(
        rcs['lambat'] & kp['baik'] & ks['cukup_sesuai'],
        kep['cukup_puas']
    ))
    rules.append(ctrl.Rule(
        kd['cukup'] & ~kp['buruk'] & ~hp['mahal'] & ks['cukup_sesuai'],
        kep['cukup_puas']
    ))
    rules.append(ctrl.Rule(
        (wp['sedang'] | rcs['sedang']) & ks['cukup_sesuai'],
        kep['cukup_puas']
    ))
    rules.append(ctrl.Rule(
        kp['baik'] & (hp['sedang'] | kd['cukup']) & ks['cukup_sesuai'],
        kep['cukup_puas']
    ))

    # --- Kategori: TIDAK PUAS ---
    rules.append(ctrl.Rule(
        wp['lambat'] & kp['buruk'] & ks['tidak_sesuai'],
        kep['tidak_puas']
    ))
    rules.append(ctrl.Rule(
        rcs['lambat'] & kp['buruk'] & ks['tidak_sesuai'],
        kep['tidak_puas']
    ))
    rules.append(ctrl.Rule(
        hp['mahal'] & kp['buruk'] & ks['tidak_sesuai'],
        kep['tidak_puas']
    ))
    rules.append(ctrl.Rule(
        kd['tidak_jelas'] & ks['tidak_sesuai'],
        kep['tidak_puas']
    ))
    rules.append(ctrl.Rule(
        wp['lambat'] & rcs['lambat'] & ks['tidak_sesuai'],
        kep['tidak_puas']
    ))
    rules.append(ctrl.Rule(
        (kp['buruk'] | rcs['lambat'] | wp['lambat'] | kd['tidak_jelas'] | ks['tidak_sesuai']),
        kep['tidak_puas']
    ))
    return rules 