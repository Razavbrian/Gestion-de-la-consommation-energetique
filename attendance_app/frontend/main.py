from kivy.config import Config

# Spécifiez GLFW comme fournisseur de fenêtre
Config.set('graphics', 'window_provider', 'glfw')
Config.write()

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.image import Image
from kivy.core.window import Window
from pyzbar.pyzbar import decode
from PIL import Image as PILImage
import qrcode

class AddEmployeeScreen(Screen):
    def __init__(self, **kwargs):
        super(AddEmployeeScreen, self).__init__(**kwargs)
        layout = BoxLayout(orientation='vertical')

        # Formulaire d'ajout d'employé
        self.name_input = TextInput(hint_text='Nom de l\'employé', multiline=False)
        layout.add_widget(self.name_input)

        self.id_input = TextInput(hint_text='ID de l\'employé', multiline=False)
        layout.add_widget(self.id_input)

        submit_button = Button(text='Enregistrer et générer QR code', on_press=self.generate_qr_code)
        layout.add_widget(submit_button)

        self.add_widget(layout)

    def generate_qr_code(self, instance):
        name = self.name_input.text
        emp_id = self.id_input.text
        employee_info = {'name': name, 'id': emp_id}

        # Génération du QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(employee_info)
        qr.make(fit=True)

        img = qr.make_image(fill='black', back_color='white')
        img.save(f"{name}_qr_code.png")
        print("QR code généré et sauvegardé !")

class ScanQRCodeScreen(Screen):
    def __init__(self, **kwargs):
        super(ScanQRCodeScreen, self).__init__(**kwargs)
        layout = BoxLayout(orientation='vertical')

        self.file_path_input = TextInput(hint_text="Chemin de l'image à scanner", multiline=False)
        layout.add_widget(self.file_path_input)

        scan_button = Button(text="Scanner le QR code", on_press=self.scan_qr_code)
        layout.add_widget(scan_button)

        self.result_label = Label(text="Résultat du scan")
        layout.add_widget(self.result_label)

        self.add_widget(layout)

    def scan_qr_code(self, instance):
        image_path = self.file_path_input.text
        try:
            # Charger l'image contenant le QR code
            image = PILImage.open(image_path)

            # Décoder le QR code
            decoded_objects = decode(image)

            if decoded_objects:
                for obj in decoded_objects:
                    qr_data = obj.data.decode('utf-8')
                    print(f"QR Code data: {qr_data}")
                    self.result_label.text = f"QR Code data: {qr_data}"
                    # Traiter les données du QR code ici (par ex. enregistrer la présence)
                    self.process_qr_data(qr_data)
            else:
                self.result_label.text = "Aucun QR code détecté."
        except Exception as e:
            self.result_label.text = f"Erreur lors du scan : {e}"
            print(f"Erreur lors du scan du QR code : {e}")

    def process_qr_data(self, data):
        # Fonction pour traiter les données du QR code (enregistrer la présence, etc.)
        print(f"Données du QR code: {data}")
        # Enregistrez la présence ou toute autre logique

class ViewScannedEmployeesScreen(Screen):
    def __init__(self, **kwargs):
        super(ViewScannedEmployeesScreen, self).__init__(**kwargs)
        layout = BoxLayout(orientation='vertical')

        self.label = Label(text="Liste des employés scannés")
        layout.add_widget(self.label)

        # Placeholder for the list of scanned employees
        self.employee_list = Label(text="Aucun employé scanné pour le moment.")
        layout.add_widget(self.employee_list)

        self.add_widget(layout)

class AttendanceApp(App):
    def build(self):
        Window.size = (400, 600)
        sm = ScreenManager()

        # Ajout des écrans
        sm.add_widget(AddEmployeeScreen(name='add_employee'))
        sm.add_widget(ScanQRCodeScreen(name='scan_qr_code'))
        sm.add_widget(ViewScannedEmployeesScreen(name='view_scanned_employees'))

        return sm

if __name__ == '__main__':
    AttendanceApp().run()
