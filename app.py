import customtkinter as ctk
from tkinter import filedialog, messagebox
import os
import zipfile
import sys

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class BackupApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Backupzin do pai (Vulgo: Vitão)")
        icone_path = os.path.join(getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__))), "icon.ico")
        try:
            self.root.iconbitmap(icone_path)
        except:
            pass
        self.root.geometry("500x400")

        self.pastas_origem = []
        self.destino = ctk.StringVar()

        self.btn_add = ctk.CTkButton(root, text="Adicionar Pastas", command=self.adicionar_pastas)
        self.btn_add.pack(pady=5)

        self.label_pastas = ctk.CTkLabel(root, text="Pastas selecionadas: Nenhuma")
        self.label_pastas.pack(pady=5)

        self.btn_destino = ctk.CTkButton(root, text="Escolher Destino", command=self.escolher_destino)
        self.btn_destino.pack(pady=5)

        self.label_destino = ctk.CTkLabel(root, textvariable=self.destino)
        self.label_destino.pack(pady=5)

        self.progress = ctk.CTkProgressBar(root, width=400)
        self.progress.set(0)
        self.progress.pack(pady=20)

        self.btn_backup = ctk.CTkButton(root, text="Iniciar Backup", command=self.iniciar_backup)
        self.btn_backup.pack(pady=10)

    def atualizar_label_pastas(self):
        if self.pastas_origem:
            texto = "\n".join(self.pastas_origem)
        else:
            texto = "Nenhuma"
        self.label_pastas.configure(text=f"Pastas selecionadas:\n{texto}")

    def adicionar_pastas(self):
        pasta = filedialog.askdirectory(mustexist=True, title="Escolha a pasta")
        if pasta and pasta not in self.pastas_origem:
            self.pastas_origem.append(pasta)
            self.atualizar_label_pastas()

    def escolher_destino(self):
        pasta_destino = filedialog.askdirectory(mustexist=True, title="Escolha a pasta de destino")
        if pasta_destino:
            self.destino.set(pasta_destino)

    def iniciar_backup(self):
        if not self.pastas_origem:
            messagebox.showwarning("Aviso", "Nenhuma pasta de origem selecionada!")
            return
        if not self.destino.get():
            messagebox.showwarning("Aviso", "Destino não selecionado!")
            return

        arquivos_para_zip = []
        for pasta in self.pastas_origem:
            for root_dir, _, files in os.walk(pasta):
                for file in files:
                    arquivos_para_zip.append(os.path.join(root_dir, file))

        total_arquivos = len(arquivos_para_zip)
        if total_arquivos == 0:
            messagebox.showinfo("Info", "Não há arquivos para compactar.")
            return

        zip_path = os.path.join(self.destino.get(), "backup.zip")
        self.progress.set(0)

        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for i, arquivo in enumerate(arquivos_para_zip, start=1):
                rel_path = os.path.relpath(arquivo, start=os.path.commonpath(self.pastas_origem))
                zipf.write(arquivo, arcname=rel_path)
                self.progress.set(i / total_arquivos)
                self.root.update_idletasks()

        messagebox.showinfo("Backup concluído", f"Backup compactado em:\n{zip_path}")

if __name__ == "__main__":
    root = ctk.CTk()
    app = BackupApp(root)
    root.mainloop()
