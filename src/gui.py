import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import threading
import sys

# Adiciona o diretório src ao path para imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from nexus_autoclicker import NexusAutoClicker


class AutoClickerGUI:
    """Interface gráfica para o Nexus Auto Clicker."""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Nexus Auto Clicker - Wabbajack Helper")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Instância do auto-clicker
        self.clicker = None
        
        self.create_widgets()
        self.center_window()
    
    def center_window(self):
        """Centraliza a janela na tela."""
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() - self.root.winfo_width()) // 2
        y = (self.root.winfo_screenheight() - self.root.winfo_height()) // 2
        self.root.geometry(f"+{x}+{y}")
    
    def create_widgets(self):
        """Cria todos os widgets da interface."""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configuração do grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Título
        title_label = ttk.Label(main_frame, text="Nexus Auto Clicker", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Seção de configuração da imagem
        template_frame = ttk.LabelFrame(main_frame, text="Imagem do Botão 'Slow Download'", padding="10")
        template_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        template_frame.columnconfigure(1, weight=1)
        
        ttk.Label(template_frame, text="Imagem do botão:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.template_var = tk.StringVar(value="Clique em 'Procurar' para selecionar uma imagem do botão")
        self.template_entry = ttk.Entry(template_frame, textvariable=self.template_var)
        self.template_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        
        ttk.Button(template_frame, text="Procurar", command=self.browse_template).grid(row=0, column=2)
        
        # Seção de configurações
        config_frame = ttk.LabelFrame(main_frame, text="Configurações", padding="10")
        config_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        config_frame.columnconfigure(1, weight=1)
        
        # Confiança
        ttk.Label(config_frame, text="Confiança (0.0-1.0):").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.confidence_var = tk.DoubleVar(value=0.8)
        confidence_spinbox = ttk.Spinbox(config_frame, from_=0.0, to=1.0, increment=0.1, 
                                       textvariable=self.confidence_var, width=10)
        confidence_spinbox.grid(row=0, column=1, sticky=tk.W)
        
        # Intervalo de verificação
        ttk.Label(config_frame, text="Intervalo de verificação (s):").grid(row=1, column=0, sticky=tk.W, padx=(0, 10))
        self.interval_var = tk.DoubleVar(value=1.0)
        interval_spinbox = ttk.Spinbox(config_frame, from_=0.1, to=10.0, increment=0.1, 
                                     textvariable=self.interval_var, width=10)
        interval_spinbox.grid(row=1, column=1, sticky=tk.W)
        
        # Cooldown entre cliques
        ttk.Label(config_frame, text="Cooldown entre cliques (s):").grid(row=2, column=0, sticky=tk.W, padx=(0, 10))
        self.cooldown_var = tk.DoubleVar(value=5.0)
        cooldown_spinbox = ttk.Spinbox(config_frame, from_=0.0, to=30.0, increment=0.5, 
                                     textvariable=self.cooldown_var, width=10)
        cooldown_spinbox.grid(row=2, column=1, sticky=tk.W)
        
        # Região de busca
        region_frame = ttk.LabelFrame(main_frame, text="Região de Busca (opcional)", padding="10")
        region_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.use_region_var = tk.BooleanVar()
        ttk.Checkbutton(region_frame, text="Usar região específica", 
                       variable=self.use_region_var, command=self.toggle_region).grid(row=0, column=0, columnspan=4, sticky=tk.W)
        
        ttk.Label(region_frame, text="X:").grid(row=1, column=0, padx=(20, 5))
        self.region_x_var = tk.IntVar(value=0)
        ttk.Entry(region_frame, textvariable=self.region_x_var, width=10).grid(row=1, column=1, padx=(0, 10))
        
        ttk.Label(region_frame, text="Y:").grid(row=1, column=2, padx=(0, 5))
        self.region_y_var = tk.IntVar(value=0)
        ttk.Entry(region_frame, textvariable=self.region_y_var, width=10).grid(row=1, column=3)
        
        ttk.Label(region_frame, text="Largura:").grid(row=2, column=0, padx=(20, 5))
        self.region_w_var = tk.IntVar(value=1920)
        ttk.Entry(region_frame, textvariable=self.region_w_var, width=10).grid(row=2, column=1, padx=(0, 10))
        
        ttk.Label(region_frame, text="Altura:").grid(row=2, column=2, padx=(0, 5))
        self.region_h_var = tk.IntVar(value=1080)
        ttk.Entry(region_frame, textvariable=self.region_h_var, width=10).grid(row=2, column=3)
        
        # Controles
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=4, column=0, columnspan=3, pady=(20, 0))
        
        self.start_button = ttk.Button(control_frame, text="Iniciar Macro", command=self.start_macro)
        self.start_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.stop_button = ttk.Button(control_frame, text="Parar Macro", command=self.stop_macro, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT)
        
        # Status
        self.status_var = tk.StringVar(value="Pronto para iniciar")
        status_label = ttk.Label(main_frame, textvariable=self.status_var, font=("Arial", 10))
        status_label.grid(row=5, column=0, columnspan=3, pady=(20, 0))
        
        # Log
        log_frame = ttk.LabelFrame(main_frame, text="Log", padding="10")
        log_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(6, weight=1)
        
        self.log_text = tk.Text(log_frame, height=8, wrap=tk.WORD)
        log_scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=log_scrollbar.set)
        
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        log_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Instruções
        instructions = """
INSTRUÇÕES:
1. Faça um print/screenshot do botão "Slow Download" do Nexus
2. Salve a imagem (PNG, JPG, etc.)
3. Clique em "Procurar" acima e selecione sua imagem
4. Ajuste as configurações conforme necessário
5. Clique em "Iniciar Macro"
6. O macro irá procurar e clicar automaticamente quando encontrar o botão

DICAS:
- Use uma região específica para melhor performance
- Ajuste a confiança se o botão não for detectado corretamente
- Pressione 'Q' no teclado ou mova o mouse para o canto superior esquerdo para parar emergencialmente
- Quanto menor e mais precisa a imagem do botão, melhor a detecção
"""
        
        instructions_frame = ttk.LabelFrame(main_frame, text="Instruções", padding="10")
        instructions_frame.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        instructions_text = tk.Text(instructions_frame, height=8, wrap=tk.WORD, state=tk.DISABLED)
        instructions_text.insert(tk.END, instructions)
        instructions_text.grid(row=0, column=0, sticky=(tk.W, tk.E))
    
    def toggle_region(self):
        """Habilita/desabilita controles de região."""
        # Esta funcionalidade pode ser expandida se necessário
        pass
    
    def browse_template(self):
        """Abre diálogo para selecionar arquivo de imagem do botão."""
        filename = filedialog.askopenfilename(
            title="Selecionar Imagem do Botão 'Slow Download'",
            filetypes=[
                ("Imagens", "*.png *.jpg *.jpeg *.bmp *.gif"),
                ("PNG", "*.png"),
                ("JPG", "*.jpg *.jpeg"), 
                ("Todos os arquivos", "*.*")
            ]
        )
        if filename:
            self.template_var.set(filename)
            self.log_message(f"Imagem selecionada: {filename}")
    
    def log_message(self, message):
        """Adiciona mensagem ao log."""
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def start_macro(self):
        """Inicia o macro com as configurações da interface."""
        try:
            # Verifica se o template existe
            template_path = self.template_var.get()
            if not template_path or template_path == "Clique em 'Procurar' para selecionar uma imagem do botão":
                messagebox.showerror("Erro", "Por favor, selecione uma imagem do botão 'Slow Download' primeiro!")
                return
                
            if not os.path.exists(template_path):
                messagebox.showerror("Erro", f"Arquivo de imagem não encontrado: {template_path}")
                return
            
            # Cria nova instância do clicker
            self.clicker = NexusAutoClicker(template_path)
            
            # Aplica configurações
            self.clicker.set_confidence_threshold(self.confidence_var.get())
            self.clicker.set_scan_interval(self.interval_var.get())
            self.clicker.set_click_cooldown(self.cooldown_var.get())
            
            if self.use_region_var.get():
                self.clicker.set_search_region(
                    self.region_x_var.get(),
                    self.region_y_var.get(),
                    self.region_w_var.get(),
                    self.region_h_var.get()
                )
            
            # Inicia o macro
            if self.clicker.start():
                self.start_button.config(state=tk.DISABLED)
                self.stop_button.config(state=tk.NORMAL)
                self.status_var.set("Macro executando...")
                self.log_message("Macro iniciado com sucesso!")
                
                # Inicia thread para monitorar o macro
                self.monitor_thread = threading.Thread(target=self.monitor_macro, daemon=True)
                self.monitor_thread.start()
            else:
                messagebox.showerror("Erro", "Falha ao iniciar o macro!")
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao iniciar macro: {e}")
    
    def stop_macro(self):
        """Para o macro."""
        if self.clicker:
            self.clicker.stop()
            self.clicker = None
        
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.status_var.set("Macro parado")
        self.log_message("Macro parado pelo usuário")
    
    def monitor_macro(self):
        """Monitora o status do macro."""
        while self.clicker and self.clicker.running:
            threading.Event().wait(1)  # Aguarda 1 segundo
        
        # Se chegou aqui, o macro parou
        if self.clicker and not self.clicker.running:
            self.root.after(0, self.stop_macro)  # Chama stop_macro na thread principal
    
    def run(self):
        """Inicia a interface gráfica."""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
    
    def on_closing(self):
        """Chamado quando a janela é fechada."""
        if self.clicker:
            self.clicker.stop()
        self.root.destroy()


def main():
    """Função principal para a interface gráfica."""
    app = AutoClickerGUI()
    app.run()


if __name__ == "__main__":
    main()
