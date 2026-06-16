import sys
import requests
from PyQt5 import QtWidgets

try:
    from ui.railFence import Ui_MainWindow
except ModuleNotFoundError:
    from ui.railfence import Ui_MainWindow


API_URL = "http://127.0.0.1:5000/api/railfence"


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.btn_encrypt.clicked.connect(self.encrypt_text)
        self.ui.btn_decrypt.clicked.connect(self.decrypt_text)

    def get_key(self):
        key_text = self.ui.txt_key.toPlainText().strip()

        if key_text == "":
            QtWidgets.QMessageBox.warning(self, "Lỗi", "Vui lòng nhập key.")
            return None

        try:
            key = int(key_text)
        except ValueError:
            QtWidgets.QMessageBox.warning(self, "Lỗi", "Key phải là số nguyên.")
            return None

        if key < 2:
            QtWidgets.QMessageBox.warning(self, "Lỗi", "Key phải lớn hơn hoặc bằng 2.")
            return None

        return key

    def encrypt_text(self):
        plain_text = self.ui.txt_plaintext.toPlainText()
        key = self.get_key()

        if key is None:
            return

        try:
            response = requests.post(
                f"{API_URL}/encrypt",
                json={
                    "plain_text": plain_text,
                    "key": key
                }
            )

            if response.status_code == 200:
                data = response.json()
                encrypted_text = data["encrypted_text"]
                self.ui.txt_ciphertext.setPlainText(encrypted_text)
            else:
                QtWidgets.QMessageBox.warning(
                    self,
                    "Lỗi API",
                    "API trả về lỗi khi mã hóa."
                )

        except requests.exceptions.ConnectionError:
            QtWidgets.QMessageBox.warning(
                self,
                "Lỗi kết nối",
                "Không kết nối được API. Hãy chạy api.py trước."
            )

        except Exception as e:
            QtWidgets.QMessageBox.warning(self, "Lỗi", str(e))

    def decrypt_text(self):
        cipher_text = self.ui.txt_ciphertext.toPlainText()
        key = self.get_key()

        if key is None:
            return

        try:
            response = requests.post(
                f"{API_URL}/decrypt",
                json={
                    "cipher_text": cipher_text,
                    "key": key
                }
            )

            if response.status_code == 200:
                data = response.json()
                decrypted_text = data["decrypted_text"]
                self.ui.txt_plaintext.setPlainText(decrypted_text)
            else:
                QtWidgets.QMessageBox.warning(
                    self,
                    "Lỗi API",
                    "API trả về lỗi khi giải mã."
                )

        except requests.exceptions.ConnectionError:
            QtWidgets.QMessageBox.warning(
                self,
                "Lỗi kết nối",
                "Không kết nối được API. Hãy chạy api.py trước."
            )

        except Exception as e:
            QtWidgets.QMessageBox.warning(self, "Lỗi", str(e))


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())