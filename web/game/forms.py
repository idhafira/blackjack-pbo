# =============================================================================
# BAGIAN TUGAS : Rizma Sabina (C050425045)
# FILE         : web/game/forms.py
# DESKRIPSI    : Form Django NamaForm untuk input dan validasi nama pemain.
# =============================================================================
"""forms.py - Form input nama pemain Blackjack."""

from django import forms

from .pemain import validasi_nama


class NamaForm(forms.Form):
    """Form input nama pemain dengan validasi huruf & spasi dari pemain.py."""

    nama = forms.CharField(
        label="Nama Pemain",
        max_length=50,
        required=True,
        widget=forms.TextInput(
            attrs={
                "class": "form-control form-control-lg",
                "placeholder": "Contoh: Budi Santoso",
                "autocomplete": "off",
                "autofocus": "autofocus",
            }
        ),
    )

    def clean_nama(self):
        data_mentah = self.cleaned_data.get("nama", "")
        nama_bersih, pesan_error = validasi_nama(data_mentah)
        if pesan_error:
            raise forms.ValidationError(pesan_error)
        return nama_bersih
