import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
from PIL import Image
from PyPDF2 import PdfMerger, PdfReader, PdfWriter

class AplicativoPDF:
    def __init__(self, root):
        self.root = root
        self.root.title("Conversor e Editor de PDF")
        self.root.geometry("650x550") 
        
        
        self.arquivos_imagens = []
        self.arquivos_pdfs = []
        self.arquivo_pdf_remover = None
        self.total_paginas_remover = 0

        
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)

       
        self.aba_converter = ttk.Frame(self.notebook)
        self.notebook.add(self.aba_converter, text="🖼️ Imagens para PDF")
        self.setup_aba_converter()

       
        self.aba_juntar = ttk.Frame(self.notebook)
        self.notebook.add(self.aba_juntar, text="📑 Juntar PDFs")
        self.setup_aba_juntar()

        
        self.aba_remover = ttk.Frame(self.notebook)
        self.notebook.add(self.aba_remover, text="✂️ Remover Páginas")
        self.setup_aba_remover()

   
    def setup_aba_converter(self):
        lbl = ttk.Label(self.aba_converter, text="Selecione as imagens e ordene antes de converter:", font=("Arial", 10))
        lbl.pack(pady=10)

        btn_selecionar = ttk.Button(self.aba_converter, text="📁 1. Selecionar Imagens", command=self.selecionar_imagens)
        btn_selecionar.pack(pady=5)

        frame_lista = ttk.Frame(self.aba_converter)
        frame_lista.pack(pady=10)

        self.lista_imagens = tk.Listbox(frame_lista, selectmode=tk.SINGLE, width=55, height=12)
        self.lista_imagens.pack(side=tk.LEFT, padx=(0, 10))

        frame_botoes = ttk.Frame(frame_lista)
        frame_botoes.pack(side=tk.RIGHT, fill=tk.Y)

        ttk.Button(frame_botoes, text="⬆️ Subir", command=self.subir_imagem).pack(pady=2)
        ttk.Button(frame_botoes, text="⬇️ Descer", command=self.descer_imagem).pack(pady=2)
        ttk.Button(frame_botoes, text="❌ Remover", command=self.remover_imagem).pack(pady=15)

        btn_converter = ttk.Button(self.aba_converter, text="💾 2. Converter e Salvar PDF", command=self.converter_imagens_para_pdf)
        btn_converter.pack(pady=10)

    def selecionar_imagens(self):
        arquivos = filedialog.askopenfilenames(title="Selecione as imagens", filetypes=[("Imagens", "*.jpeg *.jpg *.png")])
        for arq in arquivos:
            if arq not in self.arquivos_imagens:
                self.arquivos_imagens.append(arq)
                self.lista_imagens.insert(tk.END, os.path.basename(arq))

    def subir_imagem(self):
        selecao = self.lista_imagens.curselection()
        if not selecao: return
        index = selecao[0]
        if index > 0:
            self.arquivos_imagens[index - 1], self.arquivos_imagens[index] = self.arquivos_imagens[index], self.arquivos_imagens[index - 1]
            texto = self.lista_imagens.get(index)
            self.lista_imagens.delete(index)
            self.lista_imagens.insert(index - 1, texto)
            self.lista_imagens.selection_set(index - 1)

    def descer_imagem(self):
        selecao = self.lista_imagens.curselection()
        if not selecao: return
        index = selecao[0]
        if index < len(self.arquivos_imagens) - 1:
            self.arquivos_imagens[index + 1], self.arquivos_imagens[index] = self.arquivos_imagens[index], self.arquivos_imagens[index + 1]
            texto = self.lista_imagens.get(index)
            self.lista_imagens.delete(index)
            self.lista_imagens.insert(index + 1, texto)
            self.lista_imagens.selection_set(index + 1)

    def remover_imagem(self):
        selecao = self.lista_imagens.curselection()
        if not selecao: return
        index = selecao[0]
        self.lista_imagens.delete(index)
        self.arquivos_imagens.pop(index)

    def converter_imagens_para_pdf(self):
        if not self.arquivos_imagens:
            messagebox.showwarning("Aviso", "Por favor, selecione pelo menos uma imagem primeiro.")
            return

        arquivo_saida = filedialog.asksaveasfilename(title="Salvar PDF como...", defaultextension=".pdf", filetypes=[("Arquivo PDF", "*.pdf")])
        if not arquivo_saida: return

        try:
            imagens_abertas = []
            for arq in self.arquivos_imagens:
                img = Image.open(arq).convert('RGB')
                imagens_abertas.append(img)
            
            primeira = imagens_abertas[0]
            primeira.save(arquivo_saida, save_all=True, append_images=imagens_abertas[1:])
            
            messagebox.showinfo("Sucesso!", "PDF criado com sucesso!")
            self.lista_imagens.delete(0, tk.END)
            self.arquivos_imagens.clear()
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro: {e}")

    
    def setup_aba_juntar(self):
        lbl = ttk.Label(self.aba_juntar, text="Selecione os PDFs e ordene antes de juntar:", font=("Arial", 10))
        lbl.pack(pady=10)

        btn_selecionar = ttk.Button(self.aba_juntar, text="📁 1. Selecionar PDFs", command=self.selecionar_pdfs)
        btn_selecionar.pack(pady=5)

        frame_lista = ttk.Frame(self.aba_juntar)
        frame_lista.pack(pady=10)

        self.lista_pdfs = tk.Listbox(frame_lista, selectmode=tk.SINGLE, width=55, height=12)
        self.lista_pdfs.pack(side=tk.LEFT, padx=(0, 10))

        frame_botoes = ttk.Frame(frame_lista)
        frame_botoes.pack(side=tk.RIGHT, fill=tk.Y)

        ttk.Button(frame_botoes, text="⬆️ Subir", command=self.subir_pdf).pack(pady=2)
        ttk.Button(frame_botoes, text="⬇️ Descer", command=self.descer_pdf).pack(pady=2)
        ttk.Button(frame_botoes, text="❌ Remover", command=self.remover_pdf).pack(pady=15)

        btn_juntar = ttk.Button(self.aba_juntar, text="💾 2. Juntar e Salvar PDF Final", command=self.juntar_arquivos_pdf)
        btn_juntar.pack(pady=10)

    def selecionar_pdfs(self):
        arquivos = filedialog.askopenfilenames(title="Selecione os PDFs", filetypes=[("Arquivos PDF", "*.pdf")])
        for arq in arquivos:
            if arq not in self.arquivos_pdfs:
                self.arquivos_pdfs.append(arq)
                self.lista_pdfs.insert(tk.END, os.path.basename(arq))

    def subir_pdf(self):
        selecao = self.lista_pdfs.curselection()
        if not selecao: return
        index = selecao[0]
        if index > 0:
            self.arquivos_pdfs[index - 1], self.arquivos_pdfs[index] = self.arquivos_pdfs[index], self.arquivos_pdfs[index - 1]
            texto = self.lista_pdfs.get(index)
            self.lista_pdfs.delete(index)
            self.lista_pdfs.insert(index - 1, texto)
            self.lista_pdfs.selection_set(index - 1)

    def descer_pdf(self):
        selecao = self.lista_pdfs.curselection()
        if not selecao: return
        index = selecao[0]
        if index < len(self.arquivos_pdfs) - 1:
            self.arquivos_pdfs[index + 1], self.arquivos_pdfs[index] = self.arquivos_pdfs[index], self.arquivos_pdfs[index + 1]
            texto = self.lista_pdfs.get(index)
            self.lista_pdfs.delete(index)
            self.lista_pdfs.insert(index + 1, texto)
            self.lista_pdfs.selection_set(index + 1)

    def remover_pdf(self):
        selecao = self.lista_pdfs.curselection()
        if not selecao: return
        index = selecao[0]
        self.lista_pdfs.delete(index)
        self.arquivos_pdfs.pop(index)

    def juntar_arquivos_pdf(self):
        if len(self.arquivos_pdfs) < 2:
            messagebox.showwarning("Aviso", "Selecione pelo menos 2 arquivos PDF para juntar.")
            return

        arquivo_saida = filedialog.asksaveasfilename(title="Salvar PDF mesclado como...", defaultextension=".pdf", filetypes=[("Arquivo PDF", "*.pdf")])
        if not arquivo_saida: return

        try:
            mesclador = PdfMerger()
            for pdf in self.arquivos_pdfs:
                mesclador.append(pdf)
            
            mesclador.write(arquivo_saida)
            mesclador.close()

            messagebox.showinfo("Sucesso!", "PDFs unidos com sucesso!")
            self.lista_pdfs.delete(0, tk.END)
            self.arquivos_pdfs.clear()
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro ao juntar: {e}")

   
    def setup_aba_remover(self):
        lbl = ttk.Label(self.aba_remover, text="Selecione um PDF para remover páginas específicas:", font=("Arial", 10))
        lbl.pack(pady=15)

        btn_selecionar = ttk.Button(self.aba_remover, text="📁 1. Selecionar PDF", command=self.selecionar_pdf_remover)
        btn_selecionar.pack(pady=5)

        
        self.lbl_pdf_info = ttk.Label(self.aba_remover, text="Nenhum arquivo selecionado.", foreground="gray")
        self.lbl_pdf_info.pack(pady=5)

        lbl_instrucao = ttk.Label(self.aba_remover, text="Páginas a remover (ex: 1, 3, 5-8):")
        lbl_instrucao.pack(pady=(15, 5))

        
        self.entry_paginas = ttk.Entry(self.aba_remover, width=40)
        self.entry_paginas.pack(pady=5)

        btn_remover = ttk.Button(self.aba_remover, text="✂️ 2. Remover e Salvar Novo PDF", command=self.processar_remocao_paginas)
        btn_remover.pack(pady=20)

    def selecionar_pdf_remover(self):
        arquivo = filedialog.askopenfilename(title="Selecione o PDF", filetypes=[("Arquivo PDF", "*.pdf")])
        if arquivo:
            try:
                leitor = PdfReader(arquivo)
                self.arquivo_pdf_remover = arquivo
                self.total_paginas_remover = len(leitor.pages)
                self.lbl_pdf_info.config(text=f"Arquivo: {os.path.basename(arquivo)} | Total de Páginas: {self.total_paginas_remover}", foreground="blue")
            except Exception as e:
                messagebox.showerror("Erro", f"Não foi possível ler o PDF: {e}")

    def processar_remocao_paginas(self):
        if not self.arquivo_pdf_remover:
            messagebox.showwarning("Aviso", "Selecione um PDF primeiro.")
            return

        texto_paginas = self.entry_paginas.get().strip()
        if not texto_paginas:
            messagebox.showwarning("Aviso", "Digite as páginas que deseja remover.")
            return

      
        paginas_para_remover = set()
        try:
            partes = texto_paginas.split(",")
            for parte in partes:
                parte = parte.strip()
                if "-" in parte:
                    inicio, fim = map(int, parte.split("-"))
                    for p in range(inicio, fim + 1):
                        paginas_para_remover.add(p)
                else:
                    paginas_para_remover.add(int(parte))
        except ValueError:
            messagebox.showerror("Erro", "Formato inválido! Use números, vírgulas e traços. Exemplo: 1, 3, 5-8")
            return

        
        arquivo_saida = filedialog.asksaveasfilename(title="Salvar Novo PDF como...", defaultextension=".pdf", filetypes=[("Arquivo PDF", "*.pdf")])
        if not arquivo_saida: return

       
        try:
            leitor = PdfReader(self.arquivo_pdf_remover)
            escritor = PdfWriter()

            paginas_adicionadas = 0
            for numero_pagina in range(self.total_paginas_remover):
                
                if (numero_pagina + 1) not in paginas_para_remover:
                    escritor.add_page(leitor.pages[numero_pagina])
                    paginas_adicionadas += 1

            if paginas_adicionadas == 0:
                messagebox.showwarning("Aviso", "Você tentou remover todas as páginas! O arquivo não foi salvo.")
                return

            with open(arquivo_saida, "wb") as f_out:
                escritor.write(f_out)

            messagebox.showinfo("Sucesso!", f"PDF salvo com sucesso! O novo arquivo possui {paginas_adicionadas} página(s).")
            self.entry_paginas.delete(0, tk.END)
            self.lbl_pdf_info.config(text="Nenhum arquivo selecionado.", foreground="gray")
            self.arquivo_pdf_remover = None

        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro ao processar o PDF: {e}")


if __name__ == "__main__":
    janela_principal = tk.Tk()
    app = AplicativoPDF(janela_principal)
    janela_principal.mainloop()