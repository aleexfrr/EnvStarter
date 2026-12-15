import os
import sys
import shutil
import subprocess
from PyQt6.QtCore import Qt, QTimer, QFileInfo
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import (
    QCheckBox, QDialog, QFrame, QHBoxLayout, QMainWindow,
    QMessageBox, QPushButton, QScrollArea, QVBoxLayout, QWidget,
    QFileIconProvider, QComboBox, QLabel, QInputDialog
)
from src.config_manager import obtener_perfiles, cargar_apps, eliminar_app, crear_perfil
from src.dialog import ConfigDialog
from src.logger import registrar_error, registrar_fallo_lanzamiento
from src.styles import QSS_MAIN

class LanzadorApp(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("EnvStarter - Panel de Control")
        self.setMinimumWidth(560)
        self.setMaximumWidth(640)

        icon_path = self._obtener_ruta_icono()
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))

        self.vars_apps = {}
        self.apps_dict = {}
        self._crear_interfaz()
        self.setStyleSheet(QSS_MAIN)
        self.cargar_perfiles()

    def _obtener_ruta_icono(self):
        if getattr(sys, "frozen", False):
            base_path = sys._MEIPASS
        else:
            base_path = os.path.abspath(
                os.path.join(os.path.dirname(__file__), "..")
            )
        return os.path.join(base_path, "assets", "icon.ico")

    def _crear_tarjeta(self):
        frame = QFrame(self)
        frame.setObjectName("Card")
        return frame

    def _crear_interfaz(self):
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)

        self.layout_principal = QVBoxLayout(central_widget)
        self.layout_principal.setContentsMargins(16, 14, 16, 16)
        self.layout_principal.setSpacing(12)

        # ================= CABECERA =================
        card_header = self._crear_tarjeta()
        layout_header = QVBoxLayout(card_header)
        layout_header.setContentsMargins(16, 12, 16, 12)
        layout_header.setSpacing(2)

        lbl_titulo = QLabel("⚡ EnvStarter")
        lbl_titulo.setObjectName("AppTitle")
        layout_header.addWidget(lbl_titulo)

        lbl_sub = QLabel("Lanzador de entornos de trabajo por perfiles")
        lbl_sub.setObjectName("AppSubtitle")
        layout_header.addWidget(lbl_sub)

        self.layout_principal.addWidget(card_header)

        # ================= TARJETA DE PERFIL =================
        card_perfil = self._crear_tarjeta()
        layout_perfil_card = QVBoxLayout(card_perfil)
        layout_perfil_card.setContentsMargins(16, 12, 16, 12)
        layout_perfil_card.setSpacing(8)

        lbl_perfil = QLabel("Perfil de entorno")
        lbl_perfil.setObjectName("SectionTitle")
        layout_perfil_card.addWidget(lbl_perfil)

        fila_perfil = QHBoxLayout()
        fila_perfil.setSpacing(8)

        self.combo_perfiles = QComboBox(self)
        self.combo_perfiles.currentIndexChanged.connect(self.cambiar_perfil)
        fila_perfil.addWidget(self.combo_perfiles, 1)

        btn_nuevo_perfil = QPushButton("➕ Nuevo perfil", self)
        btn_nuevo_perfil.setObjectName("Success")
        btn_nuevo_perfil.setToolTip("Crear nuevo perfil")
        btn_nuevo_perfil.clicked.connect(self.dialogo_crear_perfil)
        fila_perfil.addWidget(btn_nuevo_perfil)

        layout_perfil_card.addLayout(fila_perfil)
        self.layout_principal.addWidget(card_perfil)

        # ================= TARJETA DE APLICACIONES =================
        card_apps = self._crear_tarjeta()
        layout_apps = QVBoxLayout(card_apps)
        layout_apps.setContentsMargins(16, 12, 16, 12)
        layout_apps.setSpacing(10)

        fila_cab_apps = QHBoxLayout()
        fila_cab_apps.setSpacing(8)

        lbl_apps = QLabel("Aplicaciones")
        lbl_apps.setObjectName("SectionTitle")
        fila_cab_apps.addWidget(lbl_apps)

        self.lbl_contador = QLabel("0 seleccionadas")
        self.lbl_contador.setObjectName("Counter")
        fila_cab_apps.addWidget(self.lbl_contador)

        fila_cab_apps.addStretch()

        btn_agregar = QPushButton("➕ Añadir", self)
        btn_agregar.setObjectName("Success")
        btn_agregar.clicked.connect(self.abrir_dialogo_agregar)
        fila_cab_apps.addWidget(btn_agregar)

        btn_editar = QPushButton("✏️ Editar", self)
        btn_editar.clicked.connect(self.abrir_dialogo_editar)
        fila_cab_apps.addWidget(btn_editar)

        btn_borrar = QPushButton("🗑️ Borrar", self)
        btn_borrar.setObjectName("Danger")
        btn_borrar.clicked.connect(self.borrar_apps_seleccionada)
        fila_cab_apps.addWidget(btn_borrar)

        layout_apps.addLayout(fila_cab_apps)

        self.scroll_area = QScrollArea(self)
        self.scroll_area.setWidgetResizable(True)

        self.scroll_content = QWidget()
        self.scroll_content.setObjectName("ScrollContent")
        self.layout_group = QVBoxLayout(self.scroll_content)
        self.layout_group.setSpacing(6)
        self.layout_group.setContentsMargins(0, 0, 4, 0)

        self.scroll_area.setWidget(self.scroll_content)
        layout_apps.addWidget(self.scroll_area)

        fila_sel = QHBoxLayout()
        fila_sel.setSpacing(8)

        self.btn_todos = QPushButton("Marcar todo", self)
        self.btn_todos.setObjectName("Ghost")
        self.btn_todos.clicked.connect(self.seleccionar_todo)
        fila_sel.addWidget(self.btn_todos)

        self.btn_ninguno = QPushButton("Desmarcar", self)
        self.btn_ninguno.setObjectName("Ghost")
        self.btn_ninguno.clicked.connect(self.deseleccionar_todo)
        fila_sel.addWidget(self.btn_ninguno)

        fila_sel.addStretch()
        layout_apps.addLayout(fila_sel)

        self.layout_principal.addWidget(card_apps, 1)

        # ================= BOTÓN PRINCIPAL =================
        self.btn_lanzar = QPushButton("🚀 Lanzar Seleccionadas", self)
        self.btn_lanzar.setObjectName("Primary")
        self.btn_lanzar.clicked.connect(self.lanzar_apps)
        self.layout_principal.addWidget(self.btn_lanzar)

    def cargar_perfiles(self):
        self.combo_perfiles.blockSignals(True)
        self.combo_perfiles.clear()
        perfiles = obtener_perfiles()
        self.combo_perfiles.addItems(perfiles)
        self.combo_perfiles.blockSignals(False)

        if perfiles:
            self.cargar_lista_apps()

    def cambiar_perfil(self):
        self.cargar_lista_apps()

    def dialogo_crear_perfil(self):
        nombre, ok = QInputDialog.getText(
            self, "Nuevo Perfil", "Introduce el nombre del nuevo perfil (ej: Oficina, Redes):"
        )
        if ok and nombre.strip():
            nombre_limpio = nombre.strip()
            perfiles_actuales = obtener_perfiles()

            if nombre_limpio in perfiles_actuales:
                QMessageBox.warning(self, "Atención", f"El perfil '{nombre_limpio}' ya existe.")
                return

            crear_perfil(nombre_limpio)
            self.cargar_perfiles()

            index = self.combo_perfiles.findText(nombre_limpio)
            if index >= 0:
                self.combo_perfiles.setCurrentIndex(index)

            QMessageBox.information(
                self, "Éxito", f"Perfil '{nombre_limpio}' creado correctamente."
            )

    def obtener_icono_app(self, comando):
        cmd_limpio = comando.strip('"\'')
        ruta_real = shutil.which(cmd_limpio) or cmd_limpio

        if os.path.exists(ruta_real):
            file_info = QFileInfo(ruta_real)
            provider = QFileIconProvider()
            return provider.icon(file_info)
        return QIcon()

    def _actualizar_contador(self):
        total = len(self.vars_apps)
        marcadas = sum(1 for chk in self.vars_apps.values() if chk.isChecked())
        self.lbl_contador.setText(f"{marcadas} / {total} seleccionadas")

    def _limpiar_layout_apps(self):
        """Elimina widgets y spacers del layout de apps para evitar acumulación."""
        while self.layout_group.count():
            item = self.layout_group.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()
            # Los QSpacerItem se descartan solos al hacer takeAt

    def cargar_lista_apps(self):
        self._limpiar_layout_apps()

        self.vars_apps.clear()
        perfil_actual = self.combo_perfiles.currentText()
        self.apps_dict = cargar_apps(perfil_actual)

        if not self.apps_dict:
            self.layout_group.addStretch()
            lbl_vacio = QLabel("Aún no tienes apps agregadas en este perfil", self.scroll_content)
            lbl_vacio.setAlignment(Qt.AlignmentFlag.AlignCenter)
            lbl_vacio.setStyleSheet("color: #7c93b3; font-style: italic;")
            self.layout_group.addWidget(lbl_vacio)
            self.layout_group.addStretch()

            self.btn_todos.setEnabled(False)
            self.btn_ninguno.setEnabled(False)
            self.btn_lanzar.setEnabled(False)
        else:
            self.btn_todos.setEnabled(True)
            self.btn_ninguno.setEnabled(True)
            self.btn_lanzar.setEnabled(True)

            for app_name, comando in self.apps_dict.items():
                fila = QFrame(self.scroll_content)
                fila.setObjectName("AppRow")
                layout_fila = QHBoxLayout(fila)
                layout_fila.setContentsMargins(10, 7, 10, 7)
                layout_fila.setSpacing(8)

                chk = QCheckBox(app_name, fila)
                chk.setChecked(True)
                chk.stateChanged.connect(self._actualizar_contador)

                icono = self.obtener_icono_app(comando)
                if not icono.isNull():
                    chk.setIcon(icono)

                layout_fila.addWidget(chk, 1)
                self.layout_group.addWidget(fila)
                self.vars_apps[app_name] = chk

            self.layout_group.addStretch()

        self._actualizar_contador()
        num_apps = len(self.apps_dict)
        filas_visibles = min(max(num_apps, 1), 5)
        self.scroll_area.setMaximumHeight(filas_visibles * 36 + 8)

        altura_ventana = 430 + (filas_visibles * 36)
        self.resize(560, min(altura_ventana, 650))

    def abrir_dialogo_agregar(self):
        perfil_actual = self.combo_perfiles.currentText()
        dialogo = ConfigDialog(self, perfil_actual=perfil_actual)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.cargar_lista_apps()
            QMessageBox.information(
                self,
                "Éxito",
                f"Aplicación añadida correctamente al perfil [{perfil_actual}].",
            )

    def abrir_dialogo_editar(self):
        apps_marcadas = [
            name for name, chk in self.vars_apps.items() if chk.isChecked()
        ]

        if not apps_marcadas:
            QMessageBox.warning(
                self, "Atención", "Marca con el tick la aplicación que deseas editar."
            )
            return

        if len(apps_marcadas) > 1:
            QMessageBox.warning(
                self, "Atención", "Por favor, marca únicamente una aplicación para editar."
            )
            return

        app_name = apps_marcadas[0]
        comando_actual = self.apps_dict[app_name]
        perfil_actual = self.combo_perfiles.currentText()

        dialogo = ConfigDialog(
            self,
            perfil_actual=perfil_actual,
            nombre_inicial=app_name,
            comando_inicial=comando_actual
        )
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.cargar_lista_apps()
            QMessageBox.information(
                self, "Éxito", "Aplicación actualizada correctamente."
            )

    def borrar_apps_seleccionada(self):
        apps_marcadas = [
            name for name, chk in self.vars_apps.items() if chk.isChecked()
        ]

        if not apps_marcadas:
            QMessageBox.warning(
                self,
                "Atención",
                "Marca con el tick al menos una aplicación que deseas borrar.",
            )
            return

        lista_texto = "\n".join([f"• {app}" for app in apps_marcadas])
        mensaje = (
            f"¿Estás seguro de que deseas eliminar las siguientes "
            f"{len(apps_marcadas)} aplicaciones?\n\n{lista_texto}"
        )

        confirm = QMessageBox.critical(
            self,
            "Confirmar eliminación",
            mensaje,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )

        if confirm == QMessageBox.StandardButton.Yes:
            perfil_actual = self.combo_perfiles.currentText()
            for app_name in apps_marcadas:
                eliminar_app(perfil_actual, app_name)
            self.cargar_lista_apps()
            QMessageBox.information(
                self,
                "Éxito",
                "Las aplicaciones seleccionadas han sido eliminadas correctamente.",
            )

    def seleccionar_todo(self):
        for chk in self.vars_apps.values():
            chk.setChecked(True)
        self._actualizar_contador()

    def deseleccionar_todo(self):
        for chk in self.vars_apps.values():
            chk.setChecked(False)
        self._actualizar_contador()

    def lanzar_apps(self):
        perfil_actual = self.combo_perfiles.currentText()
        self.apps_a_lanzar = [
            (name, self.apps_dict[name])
            for name, chk in self.vars_apps.items() if chk.isChecked()
        ]

        if not self.apps_a_lanzar:
            QMessageBox.warning(
                self, "Atención", "Selecciona al menos una aplicación para lanzar."
            )
            return

        self.perfil_lanzamiento = perfil_actual
        self.btn_lanzar.setEnabled(False)
        self.btn_lanzar.setText("⏳ Lanzando entorno...")
        self.indice_lanzamiento = 0
        self.lanzar_siguiente_app()

    def lanzar_siguiente_app(self):
        if self.indice_lanzamiento < len(self.apps_a_lanzar):
            app_name, comando = self.apps_a_lanzar[self.indice_lanzamiento]
            try:
                subprocess.Popen(comando, shell=True)
            except Exception as e:
                error_msg = f"No se pudo iniciar '{app_name}' con comando '{comando}': {e}"
                registrar_fallo_lanzamiento(self.perfil_lanzamiento, self.apps_a_lanzar, error_msg)
                QMessageBox.critical(self, "Error", f"No se pudo iniciar {app_name}:\n{e}")

            self.indice_lanzamiento += 1
            QTimer.singleShot(400, self.lanzar_siguiente_app)
        else:
            self.close()