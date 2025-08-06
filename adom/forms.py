from django import forms
# forms.py
from .models import AudioRecording
class HymnSearchForm(forms.Form):
    query = forms.CharField(label='Search Hymns', max_length=100)



class AudioRecordingForm(forms.ModelForm):
    class Meta:
        model = AudioRecording
        fields = ['audio_data']




class AudioAnalysisForm(forms.Form):
    audio_file = forms.FileField(
        label="Audio File",
        help_text="Upload your audio file (MP3, WAV, etc.)"
    )
    csv_filename = forms.CharField(
        label="Output CSV Filename",
        max_length=100,
        initial="waveform_data",
        help_text="Name for the CSV file (without extension)"
    )

class AmapianoAnalysisForm(AudioAnalysisForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['audio_file'].label = "Amapiano Track"
        self.fields['audio_file'].help_text = "Upload your Amapiano audio file"
        self.fields['csv_filename'].initial = "amapiano_waveform"


class CSVAmapianoForm(forms.Form):
    short_file = forms.FileField(
        label="Short Amapiano CSV",
        help_text="Upload the shorter Amapiano waveform CSV"
    )
    long_file = forms.FileField(
        label="Long Amapiano CSV",
        help_text="Upload the longer Amapiano waveform CSV to search within"
    )




from django import forms

class TXTAmapianoForm(forms.Form):
    short_file = forms.FileField(
        label='Short Audio Clip (TXT)',
        help_text='Upload the short audio segment in TXT format'
    )
    long_file = forms.FileField(
        label='Long Audio File (TXT)',
        help_text='Upload the long audio file in TXT format'
    )