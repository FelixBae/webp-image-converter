from pathlib import Path
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QLabel,
    QFileDialog, QProgressBar, QMessageBox
)
from PySide6.QtCore import Qt

from config import SUPPORTED_EXT
from image_converter import convert_image


class App(QWidget):
    def __init__(self):
        super().__init__()
        self.selected_files: list[Path] = []

        self.setup_ui()
        self.apply_styles()

    def setup_ui(self):
        self.setWindowTitle("WebP → JPG Converter")
        self.setMinimumSize(450, 300)

        layout = QVBoxLayout()

        self.label = QLabel("No files selected")
        self.label.setAlignment(Qt.AlignCenter)

        self.progress = QProgressBar()

        btn_files = QPushButton("Select Files")
        btn_files.clicked.connect(self.select_files)

        btn_folder = QPushButton("Select Folder")
        btn_folder.clicked.connect(self.select_folder)

        btn_convert = QPushButton("Convert")
        btn_convert.clicked.connect(self.convert_files)

        btn_licenses = QPushButton("Show Licenses")
        btn_licenses.clicked.connect(self.show_licenses)

        layout.addWidget(self.label)
        layout.addWidget(btn_files)
        layout.addWidget(btn_folder)
        layout.addWidget(btn_convert)
        layout.addWidget(btn_licenses)
        layout.addWidget(self.progress)

        self.setLayout(layout)

    def apply_styles(self):
        self.setStyleSheet("""
            QPushButton {
                background-color: #4A90E2;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 12px 0;
                font-size: 15px;
            }
            QPushButton:hover { background-color: #6BB3FF; }
            QPushButton:pressed { background-color: #3A78C2; }

            QLabel { font-size: 14px; }

            QProgressBar {
                height: 18px;
                border-radius: 5px;
                background: #E0E0E0;
            }
            QProgressBar::chunk {
                background-color: #4A90E2;
                border-radius: 5px;
            }
        """)

    def select_files(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, "Select WebP Files", "", "WebP Files (*.webp)"
        )
        self.selected_files = [Path(f) for f in files]
        self.update_label()

    def select_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Select Folder")
        if folder:
            self.selected_files = list(Path(folder).glob(SUPPORTED_EXT))
            self.update_label()

    def update_label(self):
        count = len(self.selected_files)
        self.label.setText(f"{count} file(s) selected")

    def convert_files(self):
        if not self.selected_files:
            self.label.setText("⚠ No files selected!")
            return

        self.reset_progress()
        total = len(self.selected_files)

        for i, file in enumerate(self.selected_files, start=1):
            self.process_file(file)
            self.update_progress(i, total)

        self.label.setText("✅ Done!")

    def process_file(self, file: Path):
        try:
            convert_image(file)
        except Exception as e:
            print(f"Error processing {file}: {e}")

    def reset_progress(self):
        self.progress.setValue(0)
        self.progress.repaint()

    def update_progress(self, current: int, total: int):
        percent = int(current / total * 100)
        self.progress.setValue(percent)

    def show_licenses(self):
        license_text = """
        <h2>Dependencies and Licenses</h2>

        <p>
        <b>This Project:</b><br>
        Licensed under the MIT License<br>
        <a href="https://opensource.org/licenses/MIT">Full License Text</a>
        </p>

        <p>
        <b>PySide6 (Qt for Python):</b><br>
        License: GNU Lesser General Public License v3 (LGPLv3)<br>
        <a href="https://www.gnu.org/licenses/lgpl-3.0.html">Full License Text</a>
        </p>

        <p>
        <b>Pillow (PIL Fork):</b><br>
        License: Historical Permission Notice and Disclaimer (HPND)<br>
        <a href="https://github.com/python-pillow/Pillow/blob/main/LICENSE">
        Full License Text
        </a>
        </p>
        """
        QMessageBox.information(self, "Licenses", license_text)