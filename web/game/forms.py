from django import forms

from .pemain import validasi_nama


class NamaForm(forms.Form):
    nama = forms.CharField(label="Nama pemain", required=False)

    def clean_nama(self):
        nama, error = validasi_nama(self.cleaned_data["nama"])
        if error:
            raise forms.ValidationError(error)
        return nama