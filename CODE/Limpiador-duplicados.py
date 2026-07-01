# -*- coding: utf-8 -*-
"""
      ██╗███╗   ███╗ ██████╗
      ██║████╗ ████║██╔════╝
      ██║██╔████╔██║██║
 ██   ██║██║╚██╔╝██║██║    
 ╚█████╔╝██║ ╚═╝ ██║╚██████╗
  ╚════╝ ╚═╝     ╚═╝ ╚═════╝
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import hashlib
import threading
import datetime

class DuplicateCleanerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Limpiador de Duplicados V1.0 by JMCG")
        self.root.geometry("950x600") # Aumentamos el ancho por las nuevas columnas
        self.root.minsize(800, 400)

        # --- Estilos y Colores ---
        light_bg_color = '#F0F0F0'
        self.root.configure(bg=light_bg_color)
        self.style = ttk.Style(self.root)
        self.style.theme_use("clam")

        self.style.configure("TFrame", background=light_bg_color)
        self.style.configure("TLabel", background=light_bg_color, font=('Helvetica', 10))
        self.style.configure("Header.TLabel", background=light_bg_color, font=('Helvetica', 14, 'bold'))
        self.style.configure("TNotebook", background=light_bg_color)
        self.style.configure("TNotebook.Tab", background=light_bg_color, padding=[10, 5], font=('Helvetica', 10))
        self.style.map("TNotebook.Tab", background=[("selected", light_bg_color)])
        self.style.configure("TButton", padding=6, font=('Helvetica', 10, 'bold'))
        self.style.configure("Treeview", rowheight=25)
        self.style.configure("Treeview.Heading", font=('Helvetica', 10, 'bold'))
        # Estilo para la línea separadora
        self.style.configure('separator.Treeview', rowheight=1)

        # --- Variables ---
        self.folder_path = tk.StringVar()
        self.duplicate_files = {}

        # --- Pestañas ---
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)
        self.create_cleaner_tab()
        self.create_about_tab()

    def create_cleaner_tab(self):
        cleaner_frame = ttk.Frame(self.notebook, padding="10", style="TFrame")
        self.notebook.add(cleaner_frame, text='Limpiar Duplicados')

        # --- Frame Superior (Selección y botones) ---
        top_frame = ttk.Frame(cleaner_frame, style="TFrame")
        top_frame.pack(fill='x', pady=5)
        
        ttk.Label(top_frame, text="Carpeta a escanear:", style="TLabel").pack(side='left', padx=(0, 10))
        self.folder_entry = ttk.Entry(top_frame, textvariable=self.folder_path, state="readonly", width=40)
        self.folder_entry.pack(side='left', expand=True, fill='x')
        ttk.Button(top_frame, text="Seleccionar...", command=self.select_folder).pack(side='left', padx=5)
        self.scan_button = ttk.Button(top_frame, text="Buscar Duplicados", command=self.start_scan)
        self.scan_button.pack(side='left', padx=5)

        # --- Frame de Resultados (TreeView con nuevas columnas y orden) ---
        results_frame = ttk.Frame(cleaner_frame, style="TFrame")
        results_frame.pack(expand=True, fill='both', pady=10)
        
        self.tree = ttk.Treeview(results_frame, columns=("Name", "Format", "Size", "Date", "Path"), show="headings")
        self.tree.heading("Name", text="Nombre")
        self.tree.heading("Format", text="Formato")
        self.tree.heading("Size", text="Tamaño")
        self.tree.heading("Date", text="Fecha Creación")
        self.tree.heading("Path", text="Ruta del Archivo")
        
        self.tree.column("Name", width=200)
        self.tree.column("Format", width=80, anchor='center')
        self.tree.column("Size", width=100, anchor='center')
        self.tree.column("Date", width=150, anchor='center')
        self.tree.column("Path", width=350)

        self.tree.pack(side='left', expand=True, fill='both')

        scrollbar = ttk.Scrollbar(results_frame, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side='right', fill='y')
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.tag_configure('checked', background='lightblue')
        self.tree.tag_configure('separator', background='gray70') # Color de la línea separadora
        self.tree.bind('<Button-1>', self.toggle_check)

        # --- Frame Inferior (Progreso y eliminación) ---
        bottom_frame = ttk.Frame(cleaner_frame, style="TFrame")
        bottom_frame.pack(fill='x', pady=5)
        
        self.progress = ttk.Progressbar(bottom_frame, orient='horizontal', length=100, mode='determinate')
        self.progress.pack(side='left', expand=True, fill='x', padx=(0, 10))
        self.delete_button = ttk.Button(bottom_frame, text="Eliminar Seleccionados", command=self.delete_selected, state="disabled")
        self.delete_button.pack(side='right')

    def create_about_tab(self):
        # El contenido de esta pestaña no cambia
        about_frame = ttk.Frame(self.notebook, padding="30", style="TFrame")
        self.notebook.add(about_frame, text='Acerca de')
        content_frame = ttk.Frame(about_frame, style="TFrame")
        content_frame.pack(expand=True)

        ttk.Label(content_frame, text="Limpiador de Duplicados v1.0 by JMCG", style="Header.TLabel").pack(pady=(0, 10))
        description_text = ("Este programa escanea una carpeta para encontrar archivos duplicados.\n"
                            "Compara los archivos por su contenido para asegurar precisión y te permite eliminar las copias que no necesites.")
        ttk.Label(content_frame, text=description_text, wraplength=450, justify='center', style="TLabel").pack(pady=10)
        ttk.Separator(content_frame, orient='horizontal').pack(fill='x', pady=20)
        
        info_texts = ["Versión: 1.0 by JMCG", "Más información: josecaamano.io", 
                      "Desarrollado por: Jose Manuel Caamaño González", "Copyright 2025 By Jose Manuel Caamaño",
                      "\n¡Gracias por usar este programa!"]
        for text in info_texts:
            ttk.Label(content_frame, text=text, style="TLabel").pack(pady=2)

    def select_folder(self):
        path = filedialog.askdirectory()
        if path:
            self.folder_path.set(path)
            self.tree.delete(*self.tree.get_children())
            self.delete_button.config(state="disabled")

    def start_scan(self):
        path = self.folder_path.get()
        if not path:
            messagebox.showwarning("Advertencia", "Por favor, selecciona una carpeta primero.")
            return
        
        self.scan_button.config(state="disabled")
        self.delete_button.config(state="disabled")
        self.tree.delete(*self.tree.get_children())
        self.progress['value'] = 0

        scan_thread = threading.Thread(target=self.scan_files, args=(path,), daemon=True)
        scan_thread.start()

    def scan_files(self, path):
        """Lógica de escaneo de archivos."""
        files_by_size = {}
        for dirpath, _, filenames in os.walk(path):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                try:
                    if not os.path.islink(filepath): # Ignorar symlinks para evitar errores
                        size = os.path.getsize(filepath)
                        if size > 0:
                            if size in files_by_size:
                                files_by_size[size].append(filepath)
                            else:
                                files_by_size[size] = [filepath]
                except OSError:
                    continue
        
        potential_duplicates = {size: files for size, files in files_by_size.items() if len(files) > 1}
        self.duplicate_files = {}
        files_processed = 0
        total_files_to_hash = sum(len(files) for files in potential_duplicates.values())
        if total_files_to_hash == 0:
             self.root.after(100, self.update_ui_after_scan)
             return

        hashes_by_size = {}
        for size, files in potential_duplicates.items():
            for filepath in files:
                try:
                    hasher = hashlib.md5()
                    with open(filepath, 'rb') as f:
                        for chunk in iter(lambda: f.read(65536), b""):
                            hasher.update(chunk)
                    file_hash = hasher.hexdigest()
                    if size not in hashes_by_size:
                        hashes_by_size[size] = {}
                    if file_hash in hashes_by_size[size]:
                        hashes_by_size[size][file_hash].append(filepath)
                    else:
                        hashes_by_size[size][file_hash] = [filepath]
                    files_processed += 1
                    self.progress['value'] = (files_processed / total_files_to_hash) * 100
                    self.root.update_idletasks()
                except (OSError, IOError):
                    continue

        for size, hashes in hashes_by_size.items():
            for file_hash, filepaths in hashes.items():
                if len(filepaths) > 1:
                    filepaths.sort(key=lambda x: os.path.getctime(x))
                    self.duplicate_files[file_hash] = filepaths
        
        self.root.after(100, self.update_ui_after_scan)

    def update_ui_after_scan(self):
        """Actualiza la interfaz con la nueva información y separadores."""
        is_first_group = True
        for file_hash, filepaths in self.duplicate_files.items():
            if not is_first_group:
                # Insertar una línea separadora entre grupos
                self.tree.insert("", "end", iid=f"sep_{file_hash}", values=("", "", "", "", ""), tags=('separator',))
            is_first_group = False
            
            # El primer archivo del grupo se muestra como el "original" (el más antiguo)
            original_path = filepaths[0]
            self.insert_file_data(original_path, is_original=True, parent_item=None)

            # Los siguientes son los duplicados
            for duplicate_path in filepaths[1:]:
                self.insert_file_data(duplicate_path, is_original=False, parent_item=None)
        
        if self.duplicate_files:
            messagebox.showinfo("Éxito", f"Escaneo completado. Se encontraron {len(self.duplicate_files)} grupos de archivos duplicados.")
            self.delete_button.config(state="normal")
        else:
            messagebox.showinfo("Información", "No se encontraron archivos duplicados en la carpeta seleccionada.")
        self.scan_button.config(state="normal")
        self.progress['value'] = 0

    def insert_file_data(self, filepath, is_original, parent_item):
        """Inserta una fila de archivo en el Treeview con todos los datos."""
        try:
            filename = os.path.basename(filepath)
            file_format = os.path.splitext(filename)[1].upper() or "N/A"
            size_mb = os.path.getsize(filepath) / (1024 * 1024)
            creation_time = os.path.getctime(filepath)
            creation_date = datetime.datetime.fromtimestamp(creation_time).strftime('%Y-%m-%d %H:%M:%S')

            values = (filename, file_format, f"{size_mb:.2f} MB", creation_date, filepath)
            tags = ('original',) if is_original else ('duplicate',)
            
            self.tree.insert(parent_item or "", "end", values=values, tags=tags)
        except FileNotFoundError:
            # El archivo pudo haber sido movido o eliminado entre el escaneo y la actualización de la UI
            print(f"Advertencia: No se encontró el archivo {filepath}")

    def toggle_check(self, event):
        row_id = self.tree.identify_row(event.y)
        if not row_id or "sep" in row_id: return
        tags = self.tree.item(row_id, "tags")
        if 'original' in tags: return
        
        new_tags = list(tags)
        if 'checked' in tags:
            new_tags.remove('checked')
        else:
            new_tags.append('checked')
        self.tree.item(row_id, tags=tuple(new_tags))

    def delete_selected(self):
        selected_to_delete = []
        for item_id in self.tree.get_children():
            # Solo iterar sobre filas de archivos, no sobre separadores
            if 'separator' not in self.tree.item(item_id, 'tags'):
                if 'checked' in self.tree.item(item_id, 'tags'):
                    # La ruta del archivo ahora está en el índice 4
                    filepath = self.tree.item(item_id, 'values')[4]
                    selected_to_delete.append((item_id, filepath))

        if not selected_to_delete:
            messagebox.showwarning("Advertencia", "No has seleccionado ningún archivo para eliminar.")
            return

        confirm = messagebox.askyesno("Confirmar Eliminación", 
                                       f"¿Estás seguro de que quieres eliminar permanentemente {len(selected_to_delete)} archivos?")
        
        if confirm:
            deleted_count = 0
            for item_id, filepath in selected_to_delete:
                try:
                    os.remove(filepath)
                    self.tree.delete(item_id)
                    deleted_count += 1
                except OSError as e:
                    messagebox.showerror("Error", f"No se pudo eliminar el archivo:\n{filepath}\n\nError: {e}")
            
            if deleted_count > 0:
                messagebox.showinfo("Éxito", f"Se eliminaron {deleted_count} archivos duplicados.")
            
            # Limpiar separadores y grupos que hayan quedado vacíos
            all_items = list(self.tree.get_children())
            for i, item_id in enumerate(all_items):
                # Eliminar separador si es el último o si el siguiente es otro separador
                is_last = (i == len(all_items) - 1)
                next_is_sep = not is_last and 'separator' in self.tree.item(all_items[i+1], 'tags')
                if 'separator' in self.tree.item(item_id, 'tags') and (is_last or next_is_sep):
                    self.tree.delete(item_id)

            if not any('duplicate' in self.tree.item(i, 'tags') for i in self.tree.get_children()):
                 self.delete_button.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = DuplicateCleanerApp(root)
    root.mainloop()
