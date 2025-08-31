# main.py — Oraimo Scanner (mobile UI, KivyMD 1.2.0)
# Design moderne et professionnel avec palette Oraimo améliorée

from kivy.lang import Builder
from kivy.clock import Clock
from kivy.config import Config
from kivymd.uix.boxlayout import MDBoxLayout

Config.set("graphics", "resizable", "0")  # fenêtre fixe desktop
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from kivy.metrics import dp
from kivy.properties import StringProperty, DictProperty
from kivy.uix.screenmanager import ScreenManager, NoTransition

from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.dialog import MDDialog
from kivymd.uix.label import MDLabel
from kivymd.uix.spinner import MDSpinner
from kivymd.uix.button import (
    MDFlatButton,
    MDRectangleFlatIconButton,
    MDRaisedButton,
    MDRectangleFlatButton,
)
from kivymd.uix.fitimage import FitImage

import base64, os, threading, time, requests

# dépendances "optionnelles" pour PC
try:
    from plyer import filechooser as plyer_filechooser
except Exception:
    plyer_filechooser = None

try:
    import cv2
except Exception:
    cv2 = None

KV = r"""
#:import dp kivy.metrics.dp

<HomeScreen>:
    name: "home"
    MDBoxLayout:
        orientation: "vertical"
        md_bg_color: app.bg_color

        # Header moderne avec gradient simulé amélioré
        MDCard:
            size_hint_y: None
            height: dp(110)
            radius: [0, 0, 28, 28]
            md_bg_color: app.primary_color
            elevation: 6
            shadow_color: app.primary_color
            shadow_opacity: 0.25

            MDBoxLayout:
                orientation: "vertical"
                padding: [dp(20), dp(28), dp(20), dp(12)]
                spacing: dp(6)

                MDLabel:
                    text: "Oraimo Scanner"
                    font_style: "H4"
                    theme_text_color: "Custom"
                    text_color: 1, 1, 1, 1
                    halign: "center"
                    bold: True
                    adaptive_height: True

                MDLabel:
                    text: "IA · Détection intelligente"
                    font_style: "Caption"
                    theme_text_color: "Custom"
                    text_color: 1, 1, 1, 0.85
                    halign: "center"
                    adaptive_height: True

        MDScrollView:
            do_scroll_x: False
            do_scroll_y: True
            bar_width: 0

            MDBoxLayout:
                orientation: "vertical"
                padding: [dp(18), dp(20), dp(18), dp(20)]
                spacing: dp(20)
                size_hint_y: None
                height: self.minimum_height

                # Hero card amélioré
                MDCard:
                    orientation: "vertical"
                    size_hint_x: .95
                    pos_hint: {"center_x": .5}
                    size_hint_y: None
                    height: dp(120)
                    radius: [22, 22, 22, 22]
                    md_bg_color: 1, 1, 1, 1
                    padding: dp(20)
                    elevation: 3
                    shadow_softness: 8

                    MDLabel:
                        text: "Identifiez vos produits"
                        halign: "center"
                        font_style: "H5"
                        theme_text_color: "Custom"
                        text_color: 0.12, 0.12, 0.12, 1
                        bold: True
                        adaptive_height: True

                    Widget:
                        size_hint_y: None
                        height: dp(6)

                    MDLabel:
                        text: "Technologie de reconnaissance avancée"
                        halign: "center"
                        font_style: "Body2"
                        theme_text_color: "Custom"
                        text_color: 0.45, 0.45, 0.45, 1
                        adaptive_height: True

                # Boutons d'action améliorés
                MDBoxLayout:
                    spacing: dp(14)
                    size_hint_y: None
                    height: dp(110)

                    # Bouton Caméra
                    MDCard:
                        size_hint_x: .5
                        radius: [18, 18, 18, 18]
                        md_bg_color: app.primary_color
                        elevation: 4
                        shadow_color: app.primary_color
                        shadow_opacity: 0.3
                        on_release: app.capture_from_camera()

                        MDBoxLayout:
                            orientation: "vertical"
                            padding: dp(14)
                            spacing: dp(6)

                            MDIcon:
                                icon: "camera"
                                size_hint: None, None
                                size: dp(32), dp(32)
                                pos_hint: {"center_x": .5}
                                theme_icon_color: "Custom"
                                icon_color: 1, 1, 1, 1

                            MDLabel:
                                text: "Caméra"
                                halign: "center"
                                font_style: "Subtitle2"
                                theme_text_color: "Custom"
                                text_color: 1, 1, 1, 1
                                bold: True
                                adaptive_height: True

                    # Bouton Galerie
                    MDCard:
                        size_hint_x: .5
                        radius: [18, 18, 18, 18]
                        md_bg_color: 0.18, 0.18, 0.18, 1
                        elevation: 4
                        shadow_color: 0.18, 0.18, 0.18, 1
                        shadow_opacity: 0.25
                        on_release: app.open_file_dialog()

                        MDBoxLayout:
                            orientation: "vertical"
                            padding: dp(14)
                            spacing: dp(6)

                            MDIcon:
                                icon: "image-multiple"
                                size_hint: None, None
                                size: dp(32), dp(32)
                                pos_hint: {"center_x": .5}
                                theme_icon_color: "Custom"
                                icon_color: 1, 1, 1, 1

                            MDLabel:
                                text: "Galerie"
                                halign: "center"
                                font_style: "Subtitle2"
                                theme_text_color: "Custom"
                                text_color: 1, 1, 1, 1
                                bold: True
                                adaptive_height: True

                # Section fonctionnalités améliorée
                MDCard:
                    orientation: "vertical"
                    size_hint_x: .95
                    pos_hint: {"center_x": .5}
                    size_hint_y: None
                    height: dp(140)
                    radius: [22, 22, 22, 22]
                    md_bg_color: 0.98, 0.99, 1, 1
                    padding: dp(20)
                    elevation: 2

                    MDLabel:
                        text: "✨ Reconnaissance instantanée"
                        halign: "left"
                        font_style: "Body1"
                        theme_text_color: "Custom"
                        text_color: 0.25, 0.25, 0.25, 1
                        adaptive_height: True

                    Widget:
                        size_hint_y: None
                        height: dp(2)

                    MDLabel:
                        text: "🎯 Détection précise des modèles"
                        halign: "left"
                        font_style: "Body1"
                        theme_text_color: "Custom"
                        text_color: 0.25, 0.25, 0.25, 1
                        adaptive_height: True

                    Widget:
                        size_hint_y: None
                        height: dp(2)

                    MDLabel:
                        text: "💰 Prix et caractéristiques"
                        halign: "left"
                        font_style: "Body1"
                        theme_text_color: "Custom"
                        text_color: 0.25, 0.25, 0.25, 1
                        adaptive_height: True

<ResultScreen>:
    name: "result"
    MDBoxLayout:
        orientation: "vertical"
        md_bg_color: app.bg_color

        # Header avec bouton retour amélioré
        MDCard:
            size_hint_y: None
            height: dp(90)
            radius: [0, 0, 28, 28]
            md_bg_color: app.primary_color
            elevation: 6
            shadow_color: app.primary_color
            shadow_opacity: 0.25

            MDBoxLayout:
                padding: [dp(14), dp(28), dp(14), dp(12)]
                spacing: dp(12)

                MDIconButton:
                    icon: "arrow-left"
                    theme_icon_color: "Custom"
                    icon_color: 1, 1, 1, 1
                    icon_size: dp(26)
                    size_hint: None, None
                    size: dp(44), dp(44)
                    pos_hint: {"center_y": .5}
                    on_release: app.go_home()

                MDLabel:
                    text: "Résultat de l'analyse"
                    font_style: "H6"
                    theme_text_color: "Custom"
                    text_color: 1, 1, 1, 1
                    bold: True
                    pos_hint: {"center_y": .5}

        MDScrollView:
            do_scroll_x: False
            do_scroll_y: True
            bar_width: dp(3)
            bar_color: app.primary_color

            MDBoxLayout:
                orientation: "vertical"
                padding: [dp(18), dp(20), dp(18), dp(12)]
                spacing: dp(18)
                size_hint_y: None
                height: self.minimum_height

                # Image container optimisé - AFFICHAGE COMPLET ET ADAPTATIF
                MDCard:
                    size_hint_y: None
                    height: dp(260)  # OPTIMAL : balance entre affichage complet et espace
                    size_hint_x: .94
                    pos_hint: {"center_x": .5}
                    radius: [18, 18, 18, 18]
                    md_bg_color: 1, 1, 1, 1
                    elevation: 4
                    shadow_softness: 6

                    # Container avec bordure interne pour éviter débordement
                    MDBoxLayout:
                        padding: dp(4)

                        FitImage:
                            id: result_img
                            source: root.display_image
                            keep_ratio: True
                            allow_stretch: True
                            radius: [14, 14, 14, 14]

                # Fiche produit moderne compacte
                MDCard:
                    orientation: "vertical"
                    size_hint_y: None
                    adaptive_height: True
                    size_hint_x: .96
                    pos_hint: {"center_x": .5}
                    radius: [22, 22, 22, 22]
                    md_bg_color: 1, 1, 1, 1
                    padding: dp(18)  # RÉDUIT : de 22 à 18
                    elevation: 3
                    shadow_softness: 8

                    # Nom du produit avec style compact
                    MDLabel:
                        text: root.marketing_name
                        font_style: "H6"  # RÉDUIT : de H5 à H6
                        halign: "center"
                        theme_text_color: "Custom"
                        text_color: 0.08, 0.08, 0.08, 1
                        bold: True
                        text_size: self.width, None
                        adaptive_height: True

                    Widget:
                        size_hint_y: None
                        height: dp(10)  # RÉDUIT : de 14 à 10

                    # Ligne séparatrice moderne
                    Widget:
                        size_hint_y: None
                        height: dp(2)
                        canvas.before:
                            Color:
                                rgba: app.primary_color[:3] + [0.25]
                            RoundedRectangle:
                                pos: self.x + dp(30), self.center_y - dp(1)
                                size: self.width - dp(60), dp(2)
                                radius: [1, 1, 1, 1]

                    Widget:
                        size_hint_y: None
                        height: dp(10)  # RÉDUIT : de 14 à 10

                    # Informations stylées compactes
                    MDBoxLayout:
                        orientation: "vertical"
                        spacing: dp(8)  # RÉDUIT : de 10 à 8
                        size_hint_y: None
                        height: self.minimum_height

                        # Modèle
                        MDBoxLayout:
                            size_hint_y: None
                            height: dp(24)  # RÉDUIT : de 28 à 24
                            spacing: dp(8)  # RÉDUIT : de 10 à 8

                            MDIcon:
                                icon: "tag"
                                size_hint: None, None
                                size: dp(16), dp(16)  # RÉDUIT : de 18 à 16
                                pos_hint: {"center_y": .5}
                                theme_icon_color: "Custom"
                                icon_color: app.primary_color

                            MDLabel:
                                text: f"Modèle: {root.model_text}"
                                font_style: "Body2"  # RÉDUIT : de Body1 à Body2
                                theme_text_color: "Custom"
                                text_color: 0.28, 0.28, 0.28, 1
                                pos_hint: {"center_y": .5}
                                adaptive_height: True

                        # Catégorie  
                        MDBoxLayout:
                            size_hint_y: None
                            height: dp(24)  # RÉDUIT : de 28 à 24
                            spacing: dp(8)  # RÉDUIT : de 10 à 8

                            MDIcon:
                                icon: "shape"
                                size_hint: None, None
                                size: dp(16), dp(16)  # RÉDUIT : de 18 à 16
                                pos_hint: {"center_y": .5}
                                theme_icon_color: "Custom"
                                icon_color: app.primary_color

                            MDLabel:
                                text: f"Catégorie: {root.category_text}"
                                font_style: "Body2"  # RÉDUIT : de Body1 à Body2
                                theme_text_color: "Custom"
                                text_color: 0.28, 0.28, 0.28, 1
                                pos_hint: {"center_y": .5}
                                adaptive_height: True

                        # Prix avec style spécial compact
                        MDBoxLayout:
                            size_hint_y: None
                            height: dp(24)  # RÉDUIT : de 28 à 24
                            spacing: dp(8)  # RÉDUIT : de 10 à 8

                            MDIcon:
                                icon: "currency-usd"
                                size_hint: None, None
                                size: dp(16), dp(16)  # RÉDUIT : de 18 à 16
                                pos_hint: {"center_y": .5}
                                theme_icon_color: "Custom"
                                icon_color: app.accent_color

                            MDLabel:
                                text: f"Prix: {root.price_text}"
                                font_style: "Subtitle2"  # RÉDUIT : de Subtitle1 à Subtitle2
                                theme_text_color: "Custom"
                                text_color: app.accent_color
                                bold: True
                                pos_hint: {"center_y": .5}
                                adaptive_height: True

        # Barre d'actions moderne (fixe bas) améliorée
        MDCard:
            size_hint_y: None
            height: dp(80)
            radius: [28, 28, 0, 0]
            md_bg_color: 1, 1, 1, 1
            elevation: 8
            shadow_softness: 12

            MDBoxLayout:
                padding: [dp(18), dp(12), dp(18), dp(12)]
                spacing: dp(14)

                # Bouton Annuler moderne
                MDCard:
                    size_hint_x: .32
                    size_hint_y: None
                    height: dp(46)
                    radius: [23, 23, 23, 23]
                    md_bg_color: 0.94, 0.94, 0.94, 1
                    elevation: 1
                    on_release: app.go_home()

                    MDLabel:
                        text: "Annuler"
                        halign: "center"
                        font_style: "Subtitle2"
                        theme_text_color: "Custom"
                        text_color: 0.35, 0.35, 0.35, 1
                        pos_hint: {"center_y": .5}

                # Bouton Analyser principal amélioré
                MDCard:
                    size_hint_x: .68
                    size_hint_y: None
                    height: dp(46)
                    radius: [23, 23, 23, 23]
                    md_bg_color: app.primary_color
                    elevation: 4
                    shadow_color: app.primary_color
                    shadow_opacity: 0.3
                    on_release: app.detect_current_image()

                    MDBoxLayout:
                        spacing: dp(6)
                        padding: [dp(14), 0, dp(14), 0]

                        MDIcon:
                            icon: "brain"
                            size_hint: None, None
                            size: dp(22), dp(22)
                            pos_hint: {"center_y": .5}
                            theme_icon_color: "Custom"
                            icon_color: 1, 1, 1, 1

                        MDLabel:
                            text: "Analyser"
                            halign: "center"
                            font_style: "Subtitle1"
                            theme_text_color: "Custom"
                            text_color: 1, 1, 1, 1
                            bold: True
                            pos_hint: {"center_y": .5}
"""


class HomeScreen(MDScreen):
    pass


class ResultScreen(MDScreen):
    display_image = StringProperty("")
    meta = DictProperty({})
    marketing_name = StringProperty('Aucun résultat — cliquez sur "Analyser"')
    model_text = StringProperty('—')
    category_text = StringProperty('—')
    price_text = StringProperty('—')


class LoadingDialog:
    """Dialog moderne avec spinner amélioré."""

    def __init__(self, title="Analyse en cours…"):
        content = MDBoxLayout(
            orientation="vertical",
            spacing=dp(14),
            size_hint_y=None,
            height=dp(110),
            adaptive_height=True
        )

        spinner = MDSpinner(
            size_hint=(None, None),
            size=(dp(44), dp(44)),
            pos_hint={"center_x": .5}
        )

        label = MDLabel(
            text="Intelligence artificielle en action...",
            halign="center",
            font_style="Body2",
            theme_text_color="Secondary",
            adaptive_height=True
        )

        content.add_widget(spinner)
        content.add_widget(label)

        self.dialog = MDDialog(
            title=title,
            type="custom",
            content_cls=content,
            buttons=[],
            auto_dismiss=False,
            radius=[18, 18, 18, 18],
            elevation=6,
        )

    def open(self):
        try:
            self.dialog.open()
        except Exception:
            pass

    def dismiss(self):
        try:
            self.dialog.dismiss()
        except Exception:
            pass


class OraimoApp(MDApp):
    API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/predict")
    API_KEY = None


    primary_color = get_color_from_hex("#00E676")  # Vert Oraimo
    accent_color = get_color_from_hex("#FF6D00")  # Orange accent
    bg_color = get_color_from_hex("#FAFBFC")  # Gris très clair

    def build(self):
        self.title = "Oraimo Scanner"
        Window.size = (360, 720)
        Window.minimum_width, Window.minimum_height = 360, 720

        self.theme_cls.material_style = "M3"  # Material 3 pour plus de modernité
        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Green"
        self.theme_cls.primary_hue = "A400"
        self.theme_cls.accent_palette = "Orange"

        Builder.load_string(KV)
        self._selected_path = None
        self._last_analyzed_image = None  # AJOUTÉ : pour éviter la confusion
        sm = ScreenManager(transition=NoTransition())
        sm.add_widget(HomeScreen(name="home"))
        sm.add_widget(ResultScreen(name="result"))
        return sm

    # ---------- Accueil ----------
    def open_file_dialog(self):
        if plyer_filechooser is None:
            self._notify("Installez 'plyer' (pip install plyer) pour la galerie.", title="Info")
            return
        try:
            plyer_filechooser.open_file(
                on_selection=self._on_file_selected,
                filters=[("Images", "*.jpg", "*.jpeg", "*.png", "*.webp")],
                multiple=False,
            )
        except Exception as e:
            self._notify(f"Erreur ouverture fichier: {e}", title="Erreur")

    def capture_from_camera(self):
        if cv2 is None:
            self._notify("Caméra indisponible. Installez 'opencv-python'.", title="Info")
            return
        try:
            cap = cv2.VideoCapture(0)
            if not cap or not cap.isOpened():
                self._notify("Aucune caméra détectée.", title="Info")
                return
            time.sleep(0.5)
            ok, frame = cap.read()
            cap.release()
            if not ok:
                self._notify("Capture échouée.", title="Erreur")
                return
            path = os.path.join(self._tmp_dir(), f"capture_oraimo_{int(time.time())}.jpg")  # AMÉLIORÉ : nom unique
            cv2.imwrite(path, frame)
            self._on_file_selected([path])
        except Exception as e:
            self._notify(f"Erreur caméra: {e}", title="Erreur")

    def _on_file_selected(self, selection):
        if not selection:
            return
        self._selected_path = selection[0]
        self._reset_result_screen()  # AJOUTÉ : reset complet
        scr: ResultScreen = self.root.get_screen("result")
        scr.display_image = self._selected_path
        self.root.current = "result"

    def go_home(self, *_):
        """AMÉLIORÉ : Nettoyage complet lors du retour à l'accueil"""
        self._selected_path = None
        self._last_analyzed_image = None
        self._reset_result_screen()  # AJOUTÉ : reset complet
        # Nettoyer les fichiers temporaires anciens
        self._cleanup_temp_files()
        self.root.current = "home"

    def _reset_result_screen(self):
        """NOUVEAU : Remet à zéro complètement l'écran de résultat"""
        scr: ResultScreen = self.root.get_screen("result")
        scr.display_image = ""
        scr.meta = {}
        scr.marketing_name = 'Aucun résultat — cliquez sur "Analyser"'
        scr.model_text = '—'
        scr.category_text = '—'
        scr.price_text = '—'

    def _cleanup_temp_files(self):
        """NOUVEAU : Nettoie les fichiers temporaires anciens"""
        try:
            tmp_dir = self._tmp_dir()
            current_time = time.time()
            for filename in os.listdir(tmp_dir):
                filepath = os.path.join(tmp_dir, filename)
                if os.path.isfile(filepath):
                    # Supprimer les fichiers de plus de 1 heure
                    if current_time - os.path.getmtime(filepath) > 3600:
                        try:
                            os.remove(filepath)
                        except Exception:
                            pass
        except Exception:
            pass

    # ---------- Détection ----------
    def detect_current_image(self):
        if not self._selected_path:
            self._notify("Aucune image sélectionnée.", title="Info")
            return
        self._process_image(self._selected_path)

    def _process_image(self, image_path: str):
        self._last_analyzed_image = image_path  # AJOUTÉ : mémoriser l'image analysée
        self.loading = LoadingDialog("Analyse IA en cours...")
        self.loading.open()
        threading.Thread(target=self._thread_call_api, args=(image_path,), daemon=True).start()

    def _thread_call_api(self, image_path: str):
        try:
            headers = {"Accept": "application/json"}
            if self.API_KEY:
                headers["Authorization"] = f"Bearer {self.API_KEY}"
            # Essai avec champ 'image'
            with open(image_path, "rb") as f1:
                files = {"image": (os.path.basename(image_path), f1, "application/octet-stream")}
                resp = requests.post(self.API_URL, headers=headers, files=files, timeout=60)
            # Si le backend attend 'file', retenter en 422
            if resp.status_code == 422:
                with open(image_path, "rb") as f2:
                    files = {"file": (os.path.basename(image_path), f2, "application/octet-stream")}
                    resp = requests.post(self.API_URL, headers=headers, files=files, timeout=60)
            resp.raise_for_status()
            data = resp.json()
            payload = self._normalize_response(data, original_image=image_path)
            Clock.schedule_once(lambda dt: self._apply_result(payload), 0)
        except Exception as e:
            Clock.schedule_once(lambda dt, _err=e: self._on_error(_err), 0)

    # ---------- Normalisation de la réponse ----------
    def _normalize_response(self, data: dict, original_image: str) -> dict:
        src = data.get("product") if isinstance(data, dict) and isinstance(data.get("product"), dict) else data
        meta = {
            "marketing_name": src.get("marketing_name") or src.get("name") or "Produit Oraimo",
            "model": src.get("model") or src.get("sku") or "—",
            "category": src.get("category") or src.get("class") or "—",
        }
        price = src.get("price")
        meta["price_str"] = f"{price:,.2f}" if isinstance(price, (int, float)) else (
            str(price) if price is not None else "—")

        display_path = None
        for key in ("annotated_image_base64", "detected_image_base64", "image_base64"):
            b64 = src.get(key) or (data.get(key) if isinstance(data, dict) else None)
            if b64:
                try:
                    if "," in b64 and b64.strip().startswith("data:"):
                        b64 = b64.split(",", 1)[1]
                    raw = base64.b64decode(b64)
                    # AMÉLIORÉ : nom unique avec timestamp
                    display_path = os.path.join(self._tmp_dir(), f"result_{int(time.time())}_{key}.png")
                    with open(display_path, "wb") as out:
                        out.write(raw)
                    break
                except Exception:
                    pass

        if not display_path:
            display_path = original_image

        return {"display_image": display_path, "meta": meta}

    def _apply_result(self, payload: dict):
        try:
            self.loading.dismiss()
        except Exception:
            pass

        # AMÉLIORÉ : Vérifier que c'est bien pour la bonne image
        if self._last_analyzed_image and self._selected_path != self._last_analyzed_image:
            return  # Ignorer le résultat si l'image a changé entre temps

        scr: ResultScreen = self.root.get_screen("result")
        scr.display_image = payload.get("display_image", scr.display_image)
        m = payload.get("meta", {})
        scr.meta = m
        scr.marketing_name = m.get("marketing_name", "Résultat")
        scr.model_text = m.get("model", "—")
        scr.category_text = m.get("category", "—")
        scr.price_text = m.get("price_str", "—")

    # ---------- Erreurs & utilitaires ----------
    def _on_error(self, e: Exception):
        try:
            self.loading.dismiss()
        except Exception:
            pass
        msg = str(e)
        try:
            import requests as _rq
            if isinstance(e, _rq.exceptions.HTTPError) and getattr(e, "response", None):
                status = e.response.status_code
                try:
                    detail = e.response.json()
                except Exception:
                    detail = (e.response.text or "").strip()[:180]
                if status == 404:
                    msg = f"404 – Endpoint introuvable. Vérifie API_URL ({self.API_URL}). Réponse: {detail}"
                else:
                    msg = f"Erreur HTTP {status}: {detail}"
        except Exception:
            pass
        if len(msg) > 500:
            msg = msg[:497] + "..."
        self._notify(msg, title="Erreur")

    def _notify(self, msg: str, title: str = "Info"):
        try:
            dlg = None

            def _close(*_):
                if dlg: dlg.dismiss()

            # Dialog moderne amélioré
            dlg = MDDialog(
                title=title,
                text=msg,
                buttons=[
                    MDRaisedButton(
                        text="OK",
                        md_bg_color=self.primary_color,
                        text_color=(1, 1, 1, 1),
                        on_release=_close
                    )
                ],
                radius=[18, 18, 18, 18],
                elevation=6
            )
            dlg.open()
        except Exception:
            print(f"{title}: {msg}")

    def _tmp_dir(self):
        d = os.path.join(os.path.expanduser("~"), ".oraimo_cache")
        os.makedirs(d, exist_ok=True)
        return d


if __name__ == "__main__":
    Window.size = (360, 720)
    OraimoApp().run()