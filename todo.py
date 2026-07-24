import customtkinter as ctk
import os
import json
import sys
from datetime import datetime

DATEINAME = "todos.json"
CONFIGNAME = "config.json"

# --- HILFSFUNKTION FÜR PYINSTALLER RESSOURCEN (ICON FIX) ---
def resource_path(relative_path):
    """Gibt den absoluten Pfad zur Ressource zurück, egal ob im Quellcode oder als .exe"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# --- COLOR PALETTE AND CONSTANTS ---
BG_FENSTER = ("#F4F7F6", "#101214")
BG_CARD = ("#FFFFFF", "#1A1D21")
BG_INNER = ("#F9FAFB", "#22262B")
BORDER_COLOR = ("#E0E6ED", "#2A2E35")
ACCENT_COLOR = ("#3B82F6", "#60A5FA")
ACCENT_HOVER = ("#2563EB", "#3B82F6")
TEXT_MAIN = ("#1F2937", "#F3F4F6")
TEXT_MUTED = ("#6B7280", "#9CA3AF")

COLOR_DELETE = ("#EF4444", "#F87171")
COLOR_DELETE_HOVER = ("#FEE2E2", "#451A1A")

# INTERNAL Priority Map (Keys remain German in JSON for consistent sorting)
PRIO_MAP = {
    "Sehr Wichtig": {"level": 3, "color": "#EF4444"},
    "Wichtig":      {"level": 2, "color": "#F59E0B"},
    "Nicht Wichtig": {"level": 1, "color": "#10B981"}
}
PRIO_OPTIONS_INTERNAL = list(PRIO_MAP.keys())

# UI Translations Dictionary
TEXTE = {
    "Deutsch": {
        "title": "JM Workspace", "status": "● Online", "dark_mode": "Dunkel",
        "prio_high": "Sehr Wichtig", "prio_med": "Wichtig", "prio_low": "Nicht Wichtig",
        "placeholder": "Neue Aufgabe erfassen...", "add_btn": "Hinzufügen", "progress": "Fortschritt",
        "list_label": "Aufgaben Übersicht", "clean_btn": "Erledigte aufräumen",
        "edit_title": "Aufgabe bearbeiten", "edit_prompt": "Inhalt:", "edit_prio": "Priorität:", "save": "Speichern", "cancel": "Abbrechen",
        "sort_label": "Sortierung:", "filter_label": "Filter:",
        "sort_prio": "Priorität", "sort_date": "Datum", "sort_status": "Status",
        "sort_alpha": "Alphabetisch", "sort_alpha_rev": "Alphabetisch Z-A",
        "filter_all": "Alle", "filter_open": "Offen", "filter_done": "Erledigt"
    },
    "English": {
        "title": "JM Workspace", "status": "● Online", "dark_mode": "Dark",
        "prio_high": "High Priority", "prio_med": "Medium Priority", "prio_low": "Low Priority",
        "placeholder": "Add new task...", "add_btn": "Add", "progress": "Progress",
        "list_label": "Task Overview", "clean_btn": "Clear completed",
        "edit_title": "Edit Task", "edit_prompt": "Content:", "edit_prio": "Priority:", "save": "Save", "cancel": "Cancel",
        "sort_label": "Sort:", "filter_label": "Filter:",
        "sort_prio": "Priority", "sort_date": "Date", "sort_status": "Status",
        "sort_alpha": "Alphabetical", "sort_alpha_rev": "Alphabetical Z-A",
        "filter_all": "All", "filter_open": "Open", "filter_done": "Done"
    },
    "Spanisch": {
        "title": "JM Workspace", "status": "● En línea", "dark_mode": "Oscuro",
        "prio_high": "Muy Importante", "prio_med": "Importante", "prio_low": "No Importante",
        "placeholder": "Añadir nueva tarea...", "add_btn": "Añadir", "progress": "Progreso",
        "list_label": "Resumen de tareas", "clean_btn": "Limpiar completadas",
        "edit_title": "Editar tarea", "edit_prompt": "Contenido:", "edit_prio": "Prioridad:", "save": "Guardar", "cancel": "Cancelar",
        "sort_label": "Orden:", "filter_label": "Filtro:",
        "sort_prio": "Prioridad", "sort_date": "Fecha", "sort_status": "Estado",
        "sort_alpha": "Alfabético", "sort_alpha_rev": "Alfabético Z-A",
        "filter_all": "Todas", "filter_open": "Pendientes", "filter_done": "Completadas"
    },
    "Chinesisch": {
        "title": "JM Workspace", "status": "● 在线", "dark_mode": "深色",
        "prio_high": "非常重要", "prio_med": "重要", "prio_low": "不重要",
        "placeholder": "添加新任务...", "add_btn": "添加", "progress": "进度",
        "list_label": "任务概览", "clean_btn": "清理已完成",
        "edit_title": "编辑任务", "edit_prompt": "内容：", "edit_prio": "优先级：", "save": "保存", "cancel": "取消",
        "sort_label": "排序：", "filter_label": "筛选：",
        "sort_prio": "优先级", "sort_date": "日期", "sort_status": "状态",
        "sort_alpha": "字母顺序", "sort_alpha_rev": "字母倒序",
        "filter_all": "全部", "filter_open": "未完成", "filter_done": "已完成"
    },
    "Hindi": {
        "title": "JM Workspace", "status": "● ऑनलाइन", "dark_mode": "डार्क",
        "prio_high": "बहुत महत्वपूर्ण", "prio_med": "महत्वपूर्ण", "prio_low": "महत्वपूर्ण नहीं",
        "placeholder": "नया कार्य जोड़ें...", "add_btn": "जोड़ें", "progress": "प्रगति",
        "list_label": "कार्य अवलोकन", "clean_btn": "पूर्ण किए गए साफ करें",
        "edit_title": "कार्य संपादित करें", "edit_prompt": "सामग्री:", "edit_prio": "प्राथमिकता:", "save": "सहेजें", "cancel": "रद्द करें",
        "sort_label": "क्रमबद्ध:", "filter_label": "फ़िल्टर:",
        "sort_prio": "प्राथमिकता", "sort_date": "दिनांक", "sort_status": "स्थिति",
        "sort_alpha": "वर्णमाला", "sort_alpha_rev": "वर्णमाला Z-A",
        "filter_all": "सभी", "filter_open": "अधूरा", "filter_done": "पूरा हुआ"
    }
}

# --- PERSISTENCE FUNCTIONS ---
def lade_todos():
    """Load task data safely from JSON file with schema migration fallback."""
    if os.path.exists(DATEINAME):
        try:
            with open(DATEINAME, "r", encoding="utf-8") as datei:
                daten = json.load(datei)
                migriert = False
                jetzt_str = datetime.now().strftime("%Y-%m-%d %H:%M")
                for todo in daten:
                    if "priority" not in todo:
                        todo["priority"] = "Wichtig"
                        migriert = True
                    if "created_at" not in todo:
                        todo["created_at"] = jetzt_str
                        migriert = True
                if migriert:
                    speichere_todos(daten)
                return daten
        except (json.JSONDecodeError, IOError):
            return []
    return []

def speichere_todos(todos_liste):
    """Save task list data to JSON file."""
    try:
        with open(DATEINAME, "w", encoding="utf-8") as datei:
            json.dump(todos_liste, datei, indent=4, ensure_ascii=False)
    except IOError as e:
        print(f"Error saving todo file: {e}")

def lade_config():
    """Load configuration settings or return defaults."""
    if os.path.exists(CONFIGNAME):
        try:
            with open(CONFIGNAME, "r", encoding="utf-8") as datei:
                return json.load(datei)
        except (json.JSONDecodeError, IOError):
            pass
    return {"sprache": "Deutsch", "theme": "Dark", "sort": "Priorität", "filter": "Alle"}

def speichere_config(config_dict):
    """Save configuration settings to JSON file."""
    try:
        with open(CONFIGNAME, "w", encoding="utf-8") as datei:
            json.dump(config_dict, datei, indent=4, ensure_ascii=False)
    except IOError as e:
        print(f"Error saving config file: {e}")

# --- HELPER FUNCTIONS FOR PRIORITY TRANSLATION ---
def get_translated_prio_options(sprache):
    txt = TEXTE[sprache]
    return [txt["prio_high"], txt["prio_med"], txt["prio_low"]]

def translate_prio_to_internal(translated_prio, sprache):
    txt = TEXTE[sprache]
    if translated_prio == txt["prio_high"]: return "Sehr Wichtig"
    if translated_prio == txt["prio_med"]: return "Wichtig"
    if translated_prio == txt["prio_low"]: return "Nicht Wichtig"
    return "Wichtig"

def translate_prio_to_ui(internal_prio, sprache):
    txt = TEXTE[sprache]
    if internal_prio == "Sehr Wichtig": return txt["prio_high"]
    if internal_prio == "Wichtig": return txt["prio_med"]
    if internal_prio == "Nicht Wichtig": return txt["prio_low"]
    return internal_prio

# --- UI DIALOGS ---
class EditDialog(ctk.CTkToplevel):
    def __init__(self, master, sprache, aktueller_text, aktuelle_prio_intern):
        super().__init__(master)
        self.txt = TEXTE[sprache]
        self.title(self.txt["edit_title"])
        self.geometry("380x280")
        self.configure(fg_color=BG_FENSTER)
        self.resizable(False, False)

        self.result_text = None
        self.result_prio_intern = None
        self.sprache = sprache

        self.font_label = ctk.CTkFont(family="Segoe UI", size=12, weight="bold")
        self.font_input = ctk.CTkFont(family="Segoe UI", size=13)

        self.grid_columnconfigure(0, weight=1)
        self.padx = 20

        ctk.CTkLabel(self, text=self.txt["edit_prompt"], font=self.font_label, text_color=TEXT_MAIN).grid(row=0, column=0, pady=(20, 5), padx=self.padx, sticky="w")
        self.entry = ctk.CTkEntry(self, fg_color=BG_INNER, border_color=BORDER_COLOR, text_color=TEXT_MAIN, font=self.font_input, corner_radius=6)
        self.entry.insert(0, aktueller_text)
        self.entry.grid(row=1, column=0, pady=5, padx=self.padx, sticky="ew")

        ctk.CTkLabel(self, text=self.txt["edit_prio"], font=self.font_label, text_color=TEXT_MAIN).grid(row=2, column=0, pady=(15, 5), padx=self.padx, sticky="w")

        translated_options = get_translated_prio_options(sprache)
        self.prio_combo = ctk.CTkComboBox(self, values=translated_options, fg_color=BG_INNER, border_color=BORDER_COLOR, text_color=TEXT_MAIN, dropdown_fg_color=BG_CARD, dropdown_text_color=TEXT_MAIN, dropdown_hover_color=BG_INNER, button_color=ACCENT_COLOR, button_hover_color=ACCENT_HOVER, corner_radius=6, font=self.font_input, state="readonly")

        current_translated_prio = translate_prio_to_ui(aktuelle_prio_intern, sprache)
        self.prio_combo.set(current_translated_prio)
        self.prio_combo.grid(row=3, column=0, pady=5, padx=self.padx, sticky="ew")

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.grid(row=4, column=0, pady=(25, 20), padx=self.padx, sticky="ew")
        btn_frame.grid_columnconfigure((0, 1), weight=1)

        self.save_btn = ctk.CTkButton(btn_frame, text=self.txt["save"], font=self.font_label, fg_color=ACCENT_COLOR, hover_color=ACCENT_HOVER, text_color="#FFFFFF", corner_radius=6, command=self.press_save)
        self.save_btn.grid(row=0, column=0, padx=(0, 10))

        self.cancel_btn = ctk.CTkButton(btn_frame, text=self.txt["cancel"], font=self.font_label, fg_color="transparent", border_width=1, border_color=BORDER_COLOR, text_color=TEXT_MUTED, hover_color=BG_INNER, corner_radius=6, command=self.destroy)
        self.cancel_btn.grid(row=0, column=1, padx=(10, 0))

        self.grab_set()
        self.entry.focus()
        self.bind("<Return>", lambda e: self.press_save())
        self.bind("<Escape>", lambda e: self.destroy())

    def press_save(self):
        self.result_text = self.entry.get().strip()
        self.result_prio_intern = translate_prio_to_internal(self.prio_combo.get(), self.sprache)
        if self.result_text:
            self.destroy()

    def get_input(self):
        self.master.wait_window(self)
        return self.result_text, self.result_prio_intern

# --- MAIN APPLICATION CLASS ---
class TodoApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.config = lade_config()
        self.sprache = self.config.get("sprache", "Deutsch")
        if self.sprache not in TEXTE: self.sprache = "English"
        self.txt = TEXTE[self.sprache]

        self.theme_modus = self.config.get("theme", "Dark")
        self.aktuelle_sortierung = self.config.get("sort", "Priorität")
        self.aktueller_filter = self.config.get("filter", "Alle")

        self.title(self.txt["title"])
        self.geometry("680x750")
        self.minsize(580, 600)
        self.configure(fg_color=BG_FENSTER)
        ctk.set_appearance_mode(self.theme_modus)

        self.set_app_icon()

        self.todos = lade_todos()

        self.font_title = ctk.CTkFont(family="Segoe UI", size=20, weight="bold")
        self.font_sub = ctk.CTkFont(family="Segoe UI", size=12)
        self.font_ui_bold = ctk.CTkFont(family="Segoe UI", size=12, weight="bold")
        self.font_task_normal = ctk.CTkFont(family="Segoe UI", size=13)
        self.font_task_done = ctk.CTkFont(family="Segoe UI", size=13, overstrike=True)
        self.font_date = ctk.CTkFont(family="Segoe UI", size=10)

        # Build initial layout
        self.init_ui()

    def init_ui(self):
        """Initializes or completely rebuilds the UI structure safely."""
        for child in self.winfo_children():
            child.destroy()

        self.build_header()
        self.build_eingabe()
        self.build_toolbar()
        self.build_progress()
        self.build_liste()
        self.build_footer()

        self.liste_aktualisieren()

    def set_app_icon(self):
        """Sets the application icon safely with PyInstaller resource path support."""
        try:
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("jmworkspace.todoapp.v1")
        except Exception:
            pass

        icon_ico = resource_path("icon.ico")
        icon_png = resource_path("icon.png")

        if os.path.exists(icon_ico):
            try:
                self.iconbitmap(icon_ico)
            except Exception:
                pass
        elif os.path.exists(icon_png):
            try:
                import tkinter as tk
                self.app_icon_photo = tk.PhotoImage(file=icon_png)
                self.iconphoto(False, self.app_icon_photo)
            except Exception:
                pass

    def build_header(self):
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.pack(pady=(15, 5), padx=20, fill="x")

        self.title_box = ctk.CTkFrame(self.header_frame, fg_color="transparent")
        self.title_box.pack(side="left")

        self.title_label = ctk.CTkLabel(self.title_box, text=self.txt["title"], font=self.font_title, text_color=TEXT_MAIN)
        self.title_label.pack(anchor="w")

        self.status_label = ctk.CTkLabel(self.title_box, text=self.txt["status"], font=self.font_sub, text_color=ACCENT_COLOR)
        self.status_label.pack(anchor="w")

        self.theme_switch = ctk.CTkSwitch(self.header_frame, text=self.txt["dark_mode"], command=self.theme_wechseln, font=self.font_sub, text_color=TEXT_MUTED, progress_color=ACCENT_COLOR, button_color=ACCENT_COLOR, button_hover_color=ACCENT_HOVER)
        self.theme_switch.pack(side="right", padx=(10, 0))
        if self.theme_modus == "Dark": self.theme_switch.select()

        available_langs = ["Deutsch", "English", "Spanisch", "Chinesisch", "Hindi"]
        self.lang_menu = ctk.CTkOptionMenu(self.header_frame, values=available_langs, command=self.sprache_wechseln, fg_color=BG_CARD, button_color=BG_CARD, button_hover_color=BG_INNER, text_color=TEXT_MAIN, dropdown_fg_color=BG_CARD, dropdown_text_color=TEXT_MAIN, dropdown_hover_color=BG_INNER, corner_radius=6, font=self.font_sub, width=100, height=28)
        self.lang_menu.set(self.sprache)
        self.lang_menu.pack(side="right", padx=10)

    def build_eingabe(self):
        self.eingabe_card = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=8, border_width=1, border_color=BORDER_COLOR)
        self.eingabe_card.pack(pady=10, padx=20, fill="x")

        translated_options = get_translated_prio_options(self.sprache)
        self.prio_Eingabe = ctk.CTkComboBox(self.eingabe_card, values=translated_options, width=150, height=36, fg_color=BG_INNER, border_color=BORDER_COLOR, text_color=TEXT_MAIN, dropdown_fg_color=BG_CARD, dropdown_text_color=TEXT_MAIN, dropdown_hover_color=BG_INNER, button_color=BG_INNER, button_hover_color=ACCENT_HOVER, corner_radius=6, font=self.font_sub, state="readonly")
        self.prio_Eingabe.set(self.txt["prio_med"])
        self.prio_Eingabe.pack(side="left", padx=(10, 5), pady=8)

        self.add_btn = ctk.CTkButton(self.eingabe_card, text=self.txt["add_btn"], command=self.todo_hinzufuegen, height=36, font=self.font_ui_bold, fg_color=ACCENT_COLOR, hover_color=ACCENT_HOVER, text_color="#FFFFFF", corner_radius=6)
        self.add_btn.pack(side="right", padx=(5, 10), pady=8)

        self.eingabe_feld = ctk.CTkEntry(self.eingabe_card, placeholder_text=self.txt["placeholder"], height=36, fg_color=BG_INNER, border_width=1, border_color=BORDER_COLOR, text_color=TEXT_MAIN, placeholder_text_color=TEXT_MUTED, font=self.font_task_normal, corner_radius=6)
        self.eingabe_feld.pack(side="left", padx=5, pady=8, expand=True, fill="x")
        self.eingabe_feld.bind("<Return>", lambda e: self.todo_hinzufuegen())

    def build_toolbar(self):
        self.toolbar_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.toolbar_frame.pack(padx=20, pady=(5, 5), fill="x")

        sort_frame = ctk.CTkFrame(self.toolbar_frame, fg_color="transparent")
        sort_frame.pack(side="left")

        ctk.CTkLabel(sort_frame, text=self.txt["sort_label"], font=self.font_sub, text_color=TEXT_MUTED).pack(side="left", padx=(2, 5))

        sort_mapping = {self.txt["sort_prio"]: "Priorität", self.txt["sort_date"]: "Datum", self.txt["sort_status"]: "Status", self.txt["sort_alpha"]: "Alpha", self.txt["sort_alpha_rev"]: "Alpha_Rev"}
        self.reverse_sort_mapping = {v: k for k, v in sort_mapping.items()}

        self.sort_menu = ctk.CTkOptionMenu(sort_frame, values=list(sort_mapping.keys()), command=lambda v: self.ui_event_sort_filter(v, "sort"), fg_color=BG_INNER, button_color=BG_INNER, button_hover_color=ACCENT_HOVER, text_color=TEXT_MAIN, dropdown_fg_color=BG_CARD, dropdown_text_color=TEXT_MAIN, dropdown_hover_color=BG_INNER, corner_radius=6, font=self.font_sub, width=130, height=26)
        current_sort_ui = self.reverse_sort_mapping.get(self.aktuelle_sortierung, list(sort_mapping.keys())[0])
        self.sort_menu.set(current_sort_ui)
        self.sort_menu.pack(side="left")

        filter_frame = ctk.CTkFrame(self.toolbar_frame, fg_color="transparent")
        filter_frame.pack(side="right")

        ctk.CTkLabel(filter_frame, text=self.txt["filter_label"], font=self.font_sub, text_color=TEXT_MUTED).pack(side="left", padx=(5, 5))

        filter_mapping = {self.txt["filter_all"]: "Alle", self.txt["filter_open"]: "Offen", self.txt["filter_done"]: "Erledigt"}
        self.reverse_filter_mapping = {v: k for k, v in filter_mapping.items()}

        self.filter_menu = ctk.CTkOptionMenu(filter_frame, values=list(filter_mapping.keys()), command=lambda v: self.ui_event_sort_filter(v, "filter"), fg_color=BG_INNER, button_color=BG_INNER, button_hover_color=ACCENT_HOVER, text_color=TEXT_MAIN, dropdown_fg_color=BG_CARD, dropdown_text_color=TEXT_MAIN, dropdown_hover_color=BG_INNER, corner_radius=6, font=self.font_sub, width=120, height=26)
        current_filter_ui = self.reverse_filter_mapping.get(self.aktueller_filter, list(filter_mapping.keys())[0])
        self.filter_menu.set(current_filter_ui)
        self.filter_menu.pack(side="right", padx=2)

    def build_progress(self):
        self.progress_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.progress_frame.pack(padx=20, pady=(8, 5), fill="x")

        self.progress_label = ctk.CTkLabel(self.progress_frame, text=f"{self.txt['progress']} [ 0% ]", font=self.font_ui_bold, text_color=TEXT_MUTED)
        self.progress_label.pack(side="left", padx=(2, 10))

        self.progress_bar = ctk.CTkProgressBar(self.progress_frame, progress_color=ACCENT_COLOR, fg_color=BG_CARD, height=6, corner_radius=3)
        self.progress_bar.pack(side="left", fill="x", expand=True)

    def build_liste(self):
        self.liste_frame = ctk.CTkScrollableFrame(self, label_text=self.txt["list_label"], label_font=self.font_ui_bold, label_text_color=TEXT_MAIN, fg_color=BG_CARD, corner_radius=8, border_width=1, border_color=BORDER_COLOR)
        self.liste_frame.pack(pady=10, padx=20, fill="both", expand=True)

    def build_footer(self):
        self.clean_btn = ctk.CTkButton(self, text=self.txt["clean_btn"], fg_color="transparent", border_width=1, border_color=ACCENT_COLOR, text_color=ACCENT_COLOR, hover_color=BG_INNER, font=self.font_ui_bold, command=self.erledigte_loeschen, height=36, corner_radius=8)
        self.clean_btn.pack(pady=(5, 15), padx=20, fill="x")

    # --- EVENT HANDLERS AND LOGIC ---
    def theme_wechseln(self):
        modus = "Dark" if self.theme_switch.get() == 1 else "Light"
        ctk.set_appearance_mode(modus)
        self.config["theme"] = modus
        speichere_config(self.config)

    def sprache_wechseln(self, neue_sprache):
        if neue_sprache == self.sprache: return
        self.sprache = neue_sprache
        self.txt = TEXTE[self.sprache]
        self.config["sprache"] = neue_sprache
        speichere_config(self.config)

        self.init_ui()

    def ui_event_sort_filter(self, ui_value, event_type):
        if event_type == "sort":
            sort_mapping = {self.txt["sort_prio"]: "Priorität", self.txt["sort_date"]: "Datum", self.txt["sort_status"]: "Status", self.txt["sort_alpha"]: "Alpha", self.txt["sort_alpha_rev"]: "Alpha_Rev"}
            self.aktuelle_sortierung = sort_mapping[ui_value]
            self.config["sort"] = self.aktuelle_sortierung
        else:
            filter_mapping = {self.txt["filter_all"]: "Alle", self.txt["filter_open"]: "Offen", self.txt["filter_done"]: "Erledigt"}
            self.aktueller_filter = filter_mapping[ui_value]
            self.config["filter"] = self.aktueller_filter

        speichere_config(self.config)
        self.liste_aktualisieren()

    def _get_sortierte_und_gefilterte_liste(self):
        temp_liste = []
        for t in self.todos:
            if self.aktueller_filter == "Alle": temp_liste.append(t)
            elif self.aktueller_filter == "Offen" and not t["done"]: temp_liste.append(t)
            elif self.aktueller_filter == "Erledigt" and t["done"]: temp_liste.append(t)

        if self.aktuelle_sortierung == "Priorität":
            temp_liste.sort(key=lambda x: (PRIO_MAP.get(x["priority"], PRIO_MAP["Wichtig"])["level"], x["created_at"]), reverse=True)
        elif self.aktuelle_sortierung == "Datum":
            temp_liste.sort(key=lambda x: x["created_at"], reverse=True)
        elif self.aktuelle_sortierung == "Status":
            temp_liste.sort(key=lambda x: (x["done"], -PRIO_MAP.get(x["priority"], PRIO_MAP["Wichtig"])["level"]))
        elif self.aktuelle_sortierung == "Alpha":
            temp_liste.sort(key=lambda x: x["text"].lower())
        elif self.aktuelle_sortierung == "Alpha_Rev":
            temp_liste.sort(key=lambda x: x["text"].lower(), reverse=True)

        return temp_liste

    def task_kopieren(self, text):
        self.clipboard_clear()
        self.clipboard_append(text)
        self.update()

    def todo_hinzufuegen(self):
        text = self.eingabe_feld.get().strip()
        prio_ui = self.prio_Eingabe.get()
        if text:
            prio_intern = translate_prio_to_internal(prio_ui, self.sprache)
            zeitstempel = datetime.now().strftime("%Y-%m-%d %H:%M")
            self.todos.append({
                "text": text,
                "done": False,
                "priority": prio_intern,
                "created_at": zeitstempel
            })
            speichere_todos(self.todos)
            self.eingabe_feld.delete(0, 'end')
            self.prio_Eingabe.set(self.txt["prio_med"])
            self.liste_aktualisieren()

    def todo_loeschen(self, item_dict):
        self.todos.remove(item_dict)
        speichere_todos(self.todos)
        self.liste_aktualisieren()

    def todo_bearbeiten(self, item_dict):
        dialog = EditDialog(self, self.sprache, item_dict["text"], item_dict["priority"])
        neuer_text, neue_prio_intern = dialog.get_input()
        if neuer_text:
            item_dict["text"] = neuer_text
            item_dict["priority"] = neue_prio_intern
            speichere_todos(self.todos)
            self.liste_aktualisieren()

    def todo_abhaken(self, item_dict, status, checkbox_widget):
        item_dict["done"] = status
        speichere_todos(self.todos)

        if status:
            checkbox_widget.configure(font=self.font_task_done, text_color=TEXT_MUTED)
        else:
            checkbox_widget.configure(font=self.font_task_normal, text_color=TEXT_MAIN)

        self.fortschritt_updaten()

        if self.aktueller_filter in ["Offen", "Erledigt"] or self.aktuelle_sortierung == "Status":
            self.after(100, self.liste_aktualisieren)

    def erledigte_loeschen(self):
        self.todos = [t for t in self.todos if not t["done"]]
        speichere_todos(self.todos)
        self.liste_aktualisieren()

    def fortschritt_updaten(self):
        total = len(self.todos)
        if total == 0:
            self.progress_bar.set(0)
            self.progress_label.configure(text=f"{self.txt['progress']} [ 0% ]")
            return
        erledigt = sum(1 for t in self.todos if t["done"])
        p = erledigt / total
        self.progress_bar.set(p)
        self.progress_label.configure(text=f"{self.txt['progress']} [ {int(p*100)}% ]")

    def liste_aktualisieren(self):
        """Redraws task list items efficiently."""
        for w in self.liste_frame.winfo_children():
            w.destroy()

        anzeige_liste = self._get_sortierte_und_gefilterte_liste()

        for t in anzeige_liste:
            is_done = t["done"]
            prio_info = PRIO_MAP.get(t["priority"], PRIO_MAP["Wichtig"])
            prio_color = prio_info["color"]

            card = ctk.CTkFrame(self.liste_frame, fg_color=BG_INNER, corner_radius=6, border_width=1, border_color=BORDER_COLOR)
            card.pack(fill="x", pady=2, padx=2)

            prio_bar = ctk.CTkFrame(card, width=4, height=1, fg_color=prio_color, corner_radius=0)
            prio_bar.pack(side="left", fill="y", padx=(0, 8))

            button_frame = ctk.CTkFrame(card, fg_color="transparent", height=1)
            button_frame.pack(side="right", padx=5, pady=2)

            btn_copy = ctk.CTkButton(button_frame, text="📋", width=26, height=26, fg_color="transparent", hover_color=BG_CARD, text_color=TEXT_MUTED, font=("Segoe UI", 12), command=lambda task_text=t["text"]: self.task_kopieren(task_text))
            btn_copy.pack(side="left", padx=1)

            btn_edit = ctk.CTkButton(button_frame, text="✎", width=26, height=26, fg_color="transparent", hover_color=BG_CARD, text_color=TEXT_MUTED, font=("Segoe UI", 12), command=lambda item=t: self.todo_bearbeiten(item))
            btn_edit.pack(side="left", padx=1)

            btn_del = ctk.CTkButton(button_frame, text="✕", width=26, height=26, fg_color="transparent", hover_color=COLOR_DELETE_HOVER, text_color=COLOR_DELETE, font=("Segoe UI", 12, "bold"), command=lambda item=t: self.todo_loeschen(item))
            btn_del.pack(side="left", padx=1)

            info_frame = ctk.CTkFrame(card, fg_color="transparent", height=1)
            info_frame.pack(side="left", fill="x", expand=True, pady=3)

            var = ctk.BooleanVar(value=is_done)
            font_style = self.font_task_done if is_done else self.font_task_normal
            txt_color = TEXT_MUTED if is_done else TEXT_MAIN

            chk = ctk.CTkCheckBox(info_frame, text=t["text"], variable=var, font=font_style, text_color=txt_color, fg_color=ACCENT_COLOR, hover_color=ACCENT_HOVER, border_color=ACCENT_COLOR, checkmark_color="#FFFFFF", corner_radius=4, checkbox_width=18, checkbox_height=18)
            chk.configure(command=lambda item=t, v=var, widget=chk: self.todo_abhaken(item, v.get(), widget))
            chk.pack(side="left", fill="x", expand=True, padx=(0, 8))

            date_label = ctk.CTkLabel(info_frame, text=t["created_at"], font=self.font_date, text_color=TEXT_MUTED)
            date_label.pack(side="right", padx=5)

        self.fortschritt_updaten()

# --- ENTRY POINT ---
if __name__ == "__main__":
    app = TodoApp()
    app.mainloop()