import customtkinter as ctk
import serial
import serial.tools.list_ports
import threading
import re
import time
import socket
import json
import sqlite3
import os
import sys

# Configura o tema do CustomTkinter
ctk.set_appearance_mode("dark")  # Pode ser "Light", "Dark", "System"
ctk.set_default_color_theme("blue")  # Pode ser "blue", "green", "dark-blue"

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Configurações da Janela ---
        self.title("Sistema de Pesagem de Veículos")
        self.geometry("1000x700")
        
        # Define ícone da janela e barra de tarefas
        try:
            # Para arquivo executável
            if getattr(sys, 'frozen', False):
                icon_path = os.path.join(sys._MEIPASS, "icone1.ico")
            else:
                icon_path = "icone1.ico"
            
            self.iconbitmap(icon_path)
            self.wm_iconbitmap(icon_path)
        except:
            try:
                # Fallback
                self.iconbitmap("icone1.ico")
            except:
                pass
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- Variáveis de Controle ---
        self.ser = None
        self.running = False
        self.thread = None
        self.current_mode = 1  # 1 = Pesagem contínua, 2 = Captura impressão
        
        # --- Variáveis de Rede ---
        self.client_socket = None
        self.network_enabled = False
        self.host = '127.0.0.1'
        self.port = 8888
        self.auto_print = ctk.BooleanVar(value=False)  # Controle de impressão automática
        self.selected_printer = "Padrão"  # Impressora selecionada
        
        # Inicializa banco de dados
        self.init_database()
        self.load_settings()
        
        # --- Interface ---
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=0, minsize=280)  # Painel esquerdo fixo e menor
        self.main_frame.grid_columnconfigure(1, weight=1)  # Painel direito expansível
        self.main_frame.grid_rowconfigure(1, weight=1)

        # Título
        self.label_titulo = ctk.CTkLabel(self.main_frame, text="SISTEMA DE PESAGEM DE VEÍCULOS", font=("Arial", 28, "bold"))
        self.label_titulo.grid(row=0, column=0, columnspan=2, pady=(10, 20))

        # Painel esquerdo - Controles (menor)
        self.left_panel = ctk.CTkFrame(self.main_frame, width=280)
        self.left_panel.grid(row=1, column=0, padx=(0, 10), sticky="ns")
        self.left_panel.grid_columnconfigure(0, weight=1)
        self.left_panel.grid_propagate(False)  # Mantém tamanho fixo

        # Seletor de modo
        self.mode_frame = ctk.CTkFrame(self.left_panel)
        self.mode_frame.grid(row=0, column=0, padx=10, pady=5, sticky="ew")
        self.mode_frame.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(self.mode_frame, text="SISTEMA ATIVO", font=("Arial", 12, "bold")).grid(row=0, column=0, pady=(8, 3))
        
        self.button_modo2 = ctk.CTkButton(self.mode_frame, text="Captura Impressão + Pesagem", command=self.set_mode2, font=("Arial", 11), height=30, fg_color=("#1f538d", "#14375e"))
        self.button_modo2.grid(row=1, column=0, padx=8, pady=(2, 8), sticky="ew")
        
        # Botões de rede
        self.network_frame = ctk.CTkFrame(self.left_panel)
        self.network_frame.grid(row=1, column=0, padx=10, pady=5, sticky="ew")
        self.network_frame.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(self.network_frame, text="TERMINAL REMOTO", font=("Arial", 12, "bold")).grid(row=0, column=0, pady=(8, 3))
        
        self.button_config_rede = ctk.CTkButton(self.network_frame, text="Config IP", command=self.config_network, font=("Arial", 11), height=30)
        self.button_config_rede.grid(row=1, column=0, padx=8, pady=(2, 8), sticky="ew")
        
        # Status
        self.status_frame = ctk.CTkFrame(self.left_panel)
        self.status_frame.grid(row=2, column=0, padx=10, pady=10, sticky="ew")
        self.status_frame.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(self.status_frame, text="STATUS", font=("Arial", 14, "bold")).grid(row=0, column=0, pady=(10, 5))
        
        self.label_status = ctk.CTkLabel(self.status_frame, text="⚪ Aguardando conexão\nBalança não conectada", font=("Arial", 10), text_color="gray", wraplength=250, justify="left")
        self.label_status.grid(row=1, column=0, pady=2, sticky="ew", padx=10)
        
        self.label_network_status = ctk.CTkLabel(self.status_frame, text="Terminal: Desconectado", font=("Arial", 10), text_color="gray", wraplength=250, justify="left")
        self.label_network_status.grid(row=2, column=0, pady=(2, 10), sticky="ew", padx=10)
        
        # Opção de impressão automática
        self.print_frame = ctk.CTkFrame(self.left_panel)
        self.print_frame.grid(row=3, column=0, padx=10, pady=10, sticky="ew")
        self.print_frame.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(self.print_frame, text="CONFIGURAÇÃO DE IMPRESSÃO", font=("Arial", 14, "bold")).grid(row=0, column=0, pady=(10, 5))
        
        self.checkbox_auto_print = ctk.CTkCheckBox(self.print_frame, text="Impressão Automática", variable=self.auto_print, font=("Arial", 12), command=self.on_auto_print_change)
        self.checkbox_auto_print.grid(row=1, column=0, pady=(5, 5), sticky="w", padx=10)
        
        # Seletor de impressora
        ctk.CTkLabel(self.print_frame, text="Impressora:", font=("Arial", 11)).grid(row=2, column=0, pady=(5, 2), sticky="w", padx=10)
        
        self.printer_combo = ctk.CTkComboBox(self.print_frame, values=["Padrão"], font=("Arial", 10), height=25, width=200)
        self.printer_combo.grid(row=3, column=0, pady=(2, 5), sticky="ew", padx=10)
        self.printer_combo.set("Padrão")
        
        # Botões para impressora
        printer_buttons_frame = ctk.CTkFrame(self.print_frame)
        printer_buttons_frame.grid(row=4, column=0, pady=(2, 10), sticky="ew", padx=10)
        printer_buttons_frame.grid_columnconfigure((0, 1), weight=1)
        
        self.button_save_printer = ctk.CTkButton(printer_buttons_frame, text="Salvar", command=self.save_printer, font=("Arial", 10), height=25, fg_color="green")
        self.button_save_printer.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        self.button_refresh_printers = ctk.CTkButton(printer_buttons_frame, text="Atualizar", command=self.refresh_printers, font=("Arial", 10), height=25)
        self.button_refresh_printers.grid(row=0, column=1, padx=(5, 0), sticky="ew")

        # Painel direito - Área de exibição
        self.right_panel = ctk.CTkFrame(self.main_frame)
        self.right_panel.grid(row=1, column=1, sticky="nsew")
        self.right_panel.grid_columnconfigure(0, weight=1)
        self.right_panel.grid_columnconfigure(1, weight=2)  # Coluna da área de texto maior
        self.right_panel.grid_rowconfigure(1, weight=1)

        # Área de exibição (muda conforme o modo)
        self.display_frame = self.right_panel

        # Widgets do Modo 1 (Pesagem)
        self.label_peso = ctk.CTkLabel(self.display_frame, text="0.00 kg", font=("Arial", 90, "bold"))
        
        # Widgets do Modo 2 (Impressão) - Layout similar ao receptor_peso.py
        # Cabeçalho do log de impressão
        self.impressao_header = ctk.CTkFrame(self.display_frame)
        self.impressao_header.grid_columnconfigure(1, weight=1)
        
        # Área de texto grande para impressões (somente leitura)
        self.text_impressao = ctk.CTkTextbox(self.display_frame, font=("Courier", 12), state="disabled")
        self.label_aguardando = ctk.CTkLabel(self.display_frame, text="⚪ Aguardando conexão\nConecte a balança para iniciar", font=("Arial", 20), text_color="gray")

        # Botão limpar (só no modo 2) - será criado no set_mode2
        

        


        # Inicializa no modo 2 (único modo disponível)
        self.set_mode2()
        
        # Carrega lista de impressoras e aplica a selecionada
        self.refresh_printers()
        self.apply_saved_printer()
        
        # Lidar com o fechamento da janela
        self.protocol("WM_DELETE_WINDOW", self.on_closing)

    # --- Funções de Modo ---
    def set_mode2(self):
        """Configura o modo 2 - Captura de impressão com pesagem contínua."""
        if self.running:
            self.stop_reading()
        
        self.current_mode = 2
        self.button_modo2.configure(fg_color=("#1f538d", "#14375e"))  # Azul escuro (ativo)
        
        # Esconde widgets do modo 1
        self.label_peso.grid_remove()
        
        # Mostra widgets do modo 2 com layout similar ao receptor_peso.py
        # Cabeçalho com título e botão limpar
        self.impressao_header.grid(row=0, column=0, columnspan=2, padx=10, pady=(10, 5), sticky="ew")
        
        ctk.CTkLabel(self.impressao_header, text="CAPTURA DE IMPRESSÃO + PESAGEM CONTÍNUA", font=("Arial", 16, "bold")).grid(row=0, column=0, pady=10, padx=10)
        
        # Frame para os botões
        buttons_frame = ctk.CTkFrame(self.impressao_header)
        buttons_frame.grid(row=0, column=1, pady=10, padx=10, sticky="e")
        
        self.button_print_impressao = ctk.CTkButton(buttons_frame, text="Imprimir", command=self.print_impressao, font=("Arial", 12), height=30, width=80, fg_color="green")
        self.button_print_impressao.pack(side="left", padx=(0, 5))
        
        self.button_limpar = ctk.CTkButton(buttons_frame, text="Limpar Dados", command=self.clear_print_data, font=("Arial", 12), height=30, width=100)
        self.button_limpar.pack(side="left")
        
        # Peso em tempo real (lado esquerdo) - centralizado
        self.label_peso.grid(row=1, column=0, padx=(10, 5), pady=5, sticky="")
        
        # Área de texto grande (lado direito)
        self.text_impressao.grid(row=1, column=1, padx=(5, 10), pady=5, sticky="nsew")
        
        # Label de status na parte inferior
        self.label_aguardando.grid(row=2, column=0, columnspan=2, pady=10)
        
        # Inicia automaticamente a captura
        self.start_reading()
        
    def on_auto_print_change(self):
        """Salva automaticamente quando impressão automática é alterada."""
        self.save_settings()
        status = "ativada" if self.auto_print.get() else "desativada"
        print(f"⚙️ Impressão automática {status} - salvo automaticamente")
    
    def save_printer(self):
        """Salva a impressora selecionada automaticamente."""
        selected = self.printer_combo.get()
        
        # Extrai o nome real da impressora (remove indicação de tipo)
        if " (" in selected:
            printer_name = selected.split(" (")[0]
        else:
            printer_name = selected
        
        self.selected_printer = printer_name
        
        # Salva IMEDIATAMENTE no banco de dados
        self.save_settings()
        
        # Determina tipo para exibição
        printer_type = "Fiscal/Térmica" if self.is_thermal_printer(printer_name) else "Normal/A4"
        
        # Mostra confirmação
        success_window = ctk.CTkToplevel(self)
        success_window.title("Configuração Salva")
        success_window.geometry("450x180")
        success_window.transient(self)
        success_window.grab_set()
        
        # Centraliza
        self.update_idletasks()
        x = self.winfo_x() + (self.winfo_width() // 2) - (450 // 2)
        y = self.winfo_y() + (self.winfo_height() // 2) - (180 // 2)
        success_window.geometry(f"450x180+{x}+{y}")
        
        message = f"✅ Impressora salva: {printer_name}\n🖨️ Tipo: {printer_type}\n\n🔄 Formatação automática ativada!\n⚙️ Todas configurações salvas automaticamente"
        ctk.CTkLabel(success_window, text=message, font=("Arial", 11), text_color="green").pack(pady=20)
        ctk.CTkButton(success_window, text="OK", command=success_window.destroy).pack(pady=10)
        
        print(f"✅ Impressora salva automaticamente: {printer_name} ({printer_type})")
    
    def init_database(self):
        """Inicializa o banco de dados SQLite com verificações robustas."""
        try:
            # Caminho absoluto do banco - suporte cx_freeze
            if getattr(sys, 'frozen', False):
                # Executável cx_freeze ou pyinstaller
                if hasattr(sys, '_MEIPASS'):
                    # PyInstaller
                    db_dir = os.path.dirname(sys.executable)
                else:
                    # cx_freeze
                    db_dir = os.path.dirname(sys.executable)
            else:
                # Script Python - salva na pasta do script
                db_dir = os.path.dirname(os.path.abspath(__file__))
            
            self.db_path = os.path.join(db_dir, 'balanca_config.db')
            print(f"🗄️  Banco de dados: {self.db_path}")
            
            # Conecta e cria tabela
            self.conn = sqlite3.connect(self.db_path)
            cursor = self.conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS settings (
                    id INTEGER PRIMARY KEY,
                    host TEXT DEFAULT '127.0.0.1',
                    port INTEGER DEFAULT 8888,
                    selected_printer TEXT DEFAULT 'Padrão',
                    auto_print INTEGER DEFAULT 0
                )
            ''')
            
            self.conn.commit()
            print("✅ Banco de dados inicializado")
            
        except Exception as e:
            print(f"❌ Erro ao inicializar banco: {e}")
            self.conn = None
    
    def load_settings(self):
        """Carrega configurações salvas do banco de dados."""
        if not self.conn:
            print("⚠️  Banco não inicializado")
            return
            
        try:
            cursor = self.conn.cursor()
            cursor.execute('SELECT host, port, selected_printer, auto_print FROM settings WHERE id = 1')
            result = cursor.fetchone()
            
            if result:
                self.host = result[0] or '127.0.0.1'
                self.port = result[1] or 8888
                self.selected_printer = result[2] or 'Padrão'
                self.auto_print.set(bool(result[3]))
                print(f"✅ CARREGADO: IP={self.host}, Porta={self.port}, Impressora='{self.selected_printer}', AutoPrint={self.auto_print.get()}")
                
                # Atualiza status com último IP salvo
                self.label_network_status.configure(
                    text=f"⚙️ Último IP salvo: {self.host}:{self.port}\nClique em 'Config IP' para alterar", 
                    text_color="blue"
                )
            else:
                print("⚠️  Primeira execução - usando padrões")
                # Salva configurações padrão na primeira execução
                self.save_settings()
                
        except Exception as e:
            print(f"❌ Erro ao carregar: {e}")
    
    def save_settings(self):
        """Salva TODAS as configurações no banco de dados automaticamente."""
        if not self.conn:
            print("⚠️  Banco não inicializado - tentando reconectar...")
            self.init_database()
            if not self.conn:
                print("❌ Não foi possível conectar ao banco")
                return
        
        try:
            cursor = self.conn.cursor()
            cursor.execute('''
                INSERT OR REPLACE INTO settings (id, host, port, selected_printer, auto_print)
                VALUES (1, ?, ?, ?, ?)
            ''', (self.host, self.port, self.selected_printer, int(self.auto_print.get())))
            
            self.conn.commit()
            print(f"✅ SALVO: IP={self.host}, Porta={self.port}, Impressora={self.selected_printer}, AutoPrint={self.auto_print.get()}")
            
            # Verifica se foi realmente salvo
            cursor.execute("SELECT * FROM settings WHERE id = 1")
            result = cursor.fetchone()
            if result:
                print(f"✅ Confirmado no banco: {result}")
            else:
                print("⚠️  Dados não encontrados após salvar")
                
        except Exception as e:
            print(f"❌ Erro ao salvar: {e}")
            # Tenta reconectar
            try:
                self.conn.close()
                self.init_database()
            except:
                pass
    
    def refresh_printers(self):
        """Atualiza a lista de impressoras disponíveis com indicação de tipo."""
        try:
            # Tenta usar win32print com suporte a cx_freeze
            try:
                import win32print
            except ImportError:
                import sys
                import os
                if hasattr(sys, 'frozen'):
                    sys.path.append(os.path.join(os.path.dirname(sys.executable), 'lib'))
                import win32print
            
            printers = ["Padrão"]
            
            # Obtém lista de impressoras do Windows
            try:
                for printer in win32print.EnumPrinters(win32print.PRINTER_ENUM_LOCAL | win32print.PRINTER_ENUM_CONNECTIONS):
                    printer_name = printer[2]  # Nome da impressora
                    
                    # Adiciona indicação do tipo de impressora
                    if self.is_thermal_printer(printer_name):
                        display_name = f"{printer_name} (Fiscal/Térmica)"
                    else:
                        display_name = f"{printer_name} (Normal/A4)"
                    
                    printers.append(display_name)
            except:
                # Se falhar, pelo menos adiciona a impressora padrão atual
                try:
                    default_printer = win32print.GetDefaultPrinter()
                    if default_printer not in printers:
                        if self.is_thermal_printer(default_printer):
                            display_name = f"{default_printer} (Fiscal/Térmica)"
                        else:
                            display_name = f"{default_printer} (Normal/A4)"
                        printers.append(display_name)
                except:
                    pass
            
            self.printer_combo.configure(values=printers)
            print(f"🖨️  Impressoras encontradas: {printers}")
            
        except Exception as e:
            print(f"❌ Erro ao carregar impressoras: {e}")
            # Fallback final
            printers = ["Padrão"]
            self.printer_combo.configure(values=printers)
    
    def apply_saved_printer(self):
        """Aplica a impressora salva na interface."""
        try:
            current_values = self.printer_combo.cget("values")
            
            # Procura pela impressora salva (pode estar com indicação de tipo)
            for printer in current_values:
                if self.selected_printer in printer:
                    self.printer_combo.set(printer)
                    print(f"✅ Impressora aplicada: {printer}")
                    return
            
            # Se não encontrou, usa padrão
            self.printer_combo.set("Padrão")
            print(f"⚠️  Impressora '{self.selected_printer}' não encontrada - usando Padrão")
            
        except Exception as e:
            print(f"❌ Erro ao aplicar impressora: {e}")
    
    def is_thermal_printer(self, printer_name):
        """Detecta se é impressora fiscal/térmica pelos nomes específicos."""
        if printer_name == "Padrão":
            return False
        
        # Palavras-chave mais específicas para impressoras fiscais/térmicas
        thermal_keywords = [
            'TM-T', 'TM-U', 'TM-H', 'TM-P',  # Modelos EPSON específicos
            'BEMATECH', 'DARUMA', 'ELGIN', 'SWEDA',  # Marcas fiscais
            'FISCAL', 'ECF', 'SAT',  # Termos fiscais
            'RECEIPT', 'POS PRINTER', 'THERMAL PRINTER'  # Termos específicos
        ]
        
        # Palavras que indicam impressora normal (excluir)
        normal_keywords = [
            'LASER', 'INKJET', 'DESKJET', 'OFFICEJET', 'LASERJET',
            'PHOTOSMART', 'ENVY', 'PIXMA', 'IMAGECLASS', 'WORKFORCE',
            'EXPRESSION', 'STYLUS', 'BROTHER', 'CANON', 'HP '
        ]
        
        printer_upper = printer_name.upper()
        
        # Se contém palavras de impressora normal, não é fiscal
        if any(keyword in printer_upper for keyword in normal_keywords):
            return False
        
        # Verifica se contém palavras-chave de impressora fiscal
        return any(keyword in printer_upper for keyword in thermal_keywords)
    
    def format_for_a4_printer(self, content):
        """Formata conteúdo para impressora A4 normal."""
        try:
            import tempfile
            from datetime import datetime
            
            # Limpa o conteúdo antes de formatar
            clean_content = self.clean_print_content(content)
            
            # Cabeçalho para A4
            header = "=" * 80 + "\n"
            header += "SISTEMA DE PESAGEM DE VEÍCULOS - RELATÓRIO".center(80) + "\n"
            header += f"Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}".center(80) + "\n"
            header += "=" * 80 + "\n\n"
            
            # Formata conteúdo com margens para A4
            formatted_lines = []
            for line in clean_content.split('\n'):
                # Adiciona margem esquerda de 4 espaços
                if line.strip():
                    formatted_lines.append("    " + line)
                else:
                    formatted_lines.append(line)
            
            # Rodapé
            footer = "\n\n" + "=" * 80 + "\n"
            footer += "Fim do Relatório - Sistema de Balança".center(80) + "\n"
            footer += "=" * 80 + "\n"
            
            final_content = header + "\n".join(formatted_lines) + footer
            
            # Cria arquivo temporário
            with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as temp_file:
                temp_file.write(final_content)
                return temp_file.name
                
        except Exception as e:
            print(f"Erro ao formatar para A4: {e}")
            return None
    
    def print_a4_document(self, file_path, printer_name):
        """Imprime documento A4 usando win32print diretamente."""
        try:
            import win32print
            import win32api
            
            # Lê o conteúdo do arquivo
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Define impressora
            current_printer = None
            if printer_name != "Padrão":
                try:
                    current_printer = win32print.GetDefaultPrinter()
                    win32print.SetDefaultPrinter(printer_name)
                except:
                    pass
            
            # Obtém impressora atual
            target_printer = win32print.GetDefaultPrinter()
            
            # Abre impressora
            hPrinter = win32print.OpenPrinter(target_printer)
            
            try:
                # Inicia job de impressão como TEXT (não RAW)
                hJob = win32print.StartDocPrinter(hPrinter, 1, ("Documento A4", None, "TEXT"))
                win32print.StartPagePrinter(hPrinter)
                
                # Envia conteúdo como texto (sem comando de corte)
                win32print.WritePrinter(hPrinter, content.encode('utf-8', errors='ignore'))
                
                # Finaliza
                win32print.EndPagePrinter(hPrinter)
                win32print.EndDocPrinter(hPrinter)
                
            finally:
                win32print.ClosePrinter(hPrinter)
            
            # Restaura impressora original se necessário
            if current_printer:
                self.after(1000, lambda: self.restore_default_printer(current_printer))
            
            # Remove arquivo após 5 segundos
            self.after(5000, lambda: self.remove_temp_file(file_path))
            
        except ImportError:
            # Fallback sem win32print - usa startfile
            try:
                import os
                os.startfile(file_path, "print")
                self.after(8000, lambda: self.remove_temp_file(file_path))
            except Exception as e:
                print(f"Erro no fallback: {e}")
                
        except Exception as e:
            print(f"Erro ao imprimir A4: {e}")
            # Fallback final
            try:
                import os
                os.startfile(file_path, "print")
                self.after(8000, lambda: self.remove_temp_file(file_path))
            except:
                pass
    
    def remove_temp_file(self, file_path):
        """Remove arquivo temporário."""
        try:
            import os
            if os.path.exists(file_path):
                os.remove(file_path)
        except:
            pass
    
    def restore_default_printer(self, printer_name):
        """Restaura a impressora padrão original."""
        try:
            import win32print
            win32print.SetDefaultPrinter(printer_name)
        except:
            pass
    
    def print_direct(self, content):
        """Imprime diretamente na impressora selecionada com formatação adequada."""
        try:
            printer_name = self.selected_printer
            
            # Detecta tipo de impressora e formata adequadamente
            if self.is_thermal_printer(printer_name):
                # Impressora fiscal/térmica - formato original com corte
                self.send_to_thermal_printer(content, printer_name)
            else:
                # Impressora normal A4 - formato expandido
                formatted_file = self.format_for_a4_printer(content)
                if formatted_file:
                    self.print_a4_document(formatted_file, printer_name)
                else:
                    # Fallback
                    self.send_to_normal_printer(content, printer_name)
            
            print(f"✓ Impresso na: {printer_name}")
            
        except Exception as e:
            print(f"Erro na impressão: {e}")
            # Log detalhado para debug
            import traceback
            print(f"Detalhes do erro: {traceback.format_exc()}")
    
    def clean_print_content(self, content):
        """Limpa o conteúdo removendo códigos de controle e caracteres especiais."""
        try:
            # Remove caracteres de controle (códigos ASCII 0-31 exceto \n, \r, \t)
            cleaned = ''.join(char for char in content if ord(char) >= 32 or char in '\n\r\t')
            
            # Remove sequências de escape comuns
            import re
            cleaned = re.sub(r'\x1b\[[0-9;]*[mK]', '', cleaned)  # Códigos ANSI
            cleaned = re.sub(r'\x1b\([AB]', '', cleaned)  # Códigos de charset
            cleaned = re.sub(r'\x1d[VvWw].', '', cleaned)  # Códigos de corte
            
            # Normaliza quebras de linha
            cleaned = cleaned.replace('\r\n', '\n').replace('\r', '\n')
            
            return cleaned
        except Exception as e:
            print(f"Erro ao limpar conteúdo: {e}")
            return content
    
    def send_to_thermal_printer(self, content, printer_name):
        """Envia conteúdo para impressora térmica com comando de corte."""
        try:
            # Limpa o conteúdo antes de imprimir
            clean_content = self.clean_print_content(content)
            
            # Força importação para cx_freeze
            try:
                import win32print
            except ImportError:
                import sys
                import os
                if hasattr(sys, 'frozen'):
                    sys.path.append(os.path.join(os.path.dirname(sys.executable), 'lib'))
                import win32print
            
            # Define impressora
            if printer_name != "Padrão":
                try:
                    win32print.SetDefaultPrinter(printer_name)
                except:
                    pass
            
            # Obtém impressora atual
            current_printer = win32print.GetDefaultPrinter()
            
            # Abre impressora
            hPrinter = win32print.OpenPrinter(current_printer)
            
            # Inicia job de impressão
            hJob = win32print.StartDocPrinter(hPrinter, 1, ("Balanca", None, "RAW"))
            win32print.StartPagePrinter(hPrinter)
            
            # Adiciona conteúdo limpo + 3 linhas + comando de corte
            final_content = clean_content + "\n\n\n" + chr(29) + chr(86) + chr(0)
            
            # Envia dados
            win32print.WritePrinter(hPrinter, final_content.encode('cp1252', errors='ignore'))
            
            # Finaliza
            win32print.EndPagePrinter(hPrinter)
            win32print.EndDocPrinter(hPrinter)
            win32print.ClosePrinter(hPrinter)
            
        except Exception as e:
            print(f"Erro na impressão térmica: {e}")
    
    def send_to_normal_printer(self, content, printer_name):
        """Envia conteúdo para impressora normal sem comando de corte."""
        try:
            import tempfile
            
            # Limpa o conteúdo antes de imprimir
            clean_content = self.clean_print_content(content)
            
            # Cria arquivo temporário
            with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as temp_file:
                temp_file.write(clean_content)
                temp_file_path = temp_file.name
            
            # Imprime usando método do Windows
            self.print_a4_document(temp_file_path, printer_name)
            
        except Exception as e:
            print(f"Erro na impressão normal: {e}")
    

    

    
    def format_for_thermal_printer(self, original_file):
        """Formata para papel 8cm: alinhado com a margem esquerda."""
        try:
            import tempfile
            
            # Lê arquivo original
            with open(original_file, 'r', encoding='cp1252') as f:
                content = f.read()
            
            # Remove espaços extras à esquerda, alinha com margem
            formatted_lines = []
            for line in content.split('\n'):
                if line.strip():  # Se linha não está vazia
                    # Mantém formato original da balança
                    formatted_line = line.lstrip()  # Remove apenas espaços à esquerda
                else:
                    formatted_line = line  # Mantém linhas vazias
                formatted_lines.append(formatted_line)
            
            # Cria novo arquivo formatado
            with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='cp1252') as temp_file:
                temp_file.write('\n'.join(formatted_lines))
                return temp_file.name
                
        except Exception as e:
            print(f"Erro ao formatar: {e}")
            return original_file
    

    
    def clear_print_data(self):
        """Limpa os dados de impressão."""
        self.text_impressao.configure(state="normal")
        self.text_impressao.delete("1.0", "end")
        self.text_impressao.configure(state="disabled")
        self.label_aguardando.configure(text="Aguardando impressão...\nAperte a tecla 'I' na balança", text_color="orange")
    
    def print_impressao(self):
        """Imprime manualmente os dados na impressora."""
        try:
            if self.auto_print.get():
                self.show_message("Aviso", "Impressão automática está ativada!\nOs dados já foram impressos automaticamente.", "orange")
                return
            
            self.text_impressao.configure(state="normal")
            log_content = self.text_impressao.get("1.0", "end-1c")
            self.text_impressao.configure(state="disabled")
            if not log_content.strip():
                self.show_message("Aviso", "Não há dados para imprimir!", "red")
                return
            
            # Determina tipo de impressora para mensagem
            printer_type = "Fiscal/Térmica" if self.is_thermal_printer(self.selected_printer) else "Normal/A4"
            
            # Imprime diretamente
            self.print_direct(log_content)
            self.show_message("Sucesso", f"Documento enviado para impressão!\nTipo: {printer_type}\nFormatação automática aplicada.", "green")
            
        except Exception as e:
            self.show_message("Erro", f"Erro ao imprimir:\n{str(e)}", "red")
    
    def show_message(self, title, message, color):
        """Mostra mensagem centralizada."""
        window = ctk.CTkToplevel(self)
        window.title(title)
        
        # Ajusta tamanho baseado no conteúdo
        lines = message.count('\n') + 1
        height = max(120, 80 + (lines * 20))
        window.geometry(f"400x{height}")
        window.transient(self)
        window.grab_set()
        
        # Centraliza
        self.update_idletasks()
        x = self.winfo_x() + (self.winfo_width() // 2) - 200
        y = self.winfo_y() + (self.winfo_height() // 2) - (height // 2)
        window.geometry(f"400x{height}+{x}+{y}")
        
        ctk.CTkLabel(window, text=message, font=("Arial", 11), text_color=color).pack(pady=20)
        ctk.CTkButton(window, text="OK", command=window.destroy).pack(pady=10)
    

    

    

    
    # --- Funções de Rede ---
    def connect_network(self):
        """Conecta ao terminal remoto."""
        try:
            self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client_socket.connect((self.host, self.port))
            self.network_enabled = True
            
            self.label_network_status.configure(text=f"Terminal Remoto: Conectado ({self.host}:{self.port})", text_color="green")
            
            print(f"Conectado ao terminal remoto {self.host}:{self.port}")
            
        except Exception as e:
            self.label_network_status.configure(text=f"Erro de conexão: {e}", text_color="red")
            print(f"Erro ao conectar terminal remoto: {e}")
            self.client_socket = None
    
    def disconnect_network(self):
        """Desconecta do terminal remoto."""
        self.network_enabled = False
        
        if self.client_socket:
            try:
                self.client_socket.close()
            except:
                pass
            self.client_socket = None
        
        self.label_network_status.configure(text=f"Terminal Remoto: Desconectado ({self.host}:{self.port})", text_color="gray")
        
        print("Desconectado do terminal remoto")
    
    def send_weight_data(self, peso, mode_info=""):
        """Envia dados de peso para o terminal remoto."""
        if not self.network_enabled or not self.client_socket:
            return
        
        try:
            data = {
                'peso': peso,
                'timestamp': time.time(),
                'unidade': 'kg',
                'modo': self.current_mode,
                'info': mode_info
            }
            
            message = json.dumps(data) + '\n'
            self.client_socket.send(message.encode('utf-8'))
            
        except Exception as e:
            print(f"Erro ao enviar dados: {e}")
            self.disconnect_network()
    
    def send_print_data(self, print_data):
        """Envia dados de impressão para o terminal remoto."""
        if not self.network_enabled or not self.client_socket:
            return
        
        try:
            data = {
                'tipo': 'impressao',
                'dados': print_data,
                'timestamp': time.time(),
                'modo': 2
            }
            
            message = json.dumps(data) + '\n'
            self.client_socket.send(message.encode('utf-8'))
            
        except Exception as e:
            print(f"Erro ao enviar dados de impressão: {e}")
            self.disconnect_network()
    
    def config_network(self):
        """Abre janela para configurar IP e porta do terminal remoto."""
        config_window = ctk.CTkToplevel(self)
        config_window.title("Configuração de Rede")
        config_window.geometry("550x550")
        config_window.resizable(False, False)
        config_window.transient(self)
        config_window.grab_set()
        
        config_window.after(100, lambda: config_window.lift())
        
        main_frame = ctk.CTkFrame(config_window)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(main_frame, text="CONFIGURAÇÃO DO TERMINAL REMOTO", font=("Arial", 18, "bold")).pack(pady=(10, 20))
        
        ctk.CTkLabel(main_frame, text="IP do computador com receptor_peso.py:", font=("Arial", 12)).pack(anchor="w", padx=10, pady=(0, 5))
        entry_host = ctk.CTkEntry(main_frame, font=("Arial", 12), height=35)
        entry_host.insert(0, self.host)
        entry_host.pack(fill="x", padx=10, pady=(0, 15))
        
        ctk.CTkLabel(main_frame, text="Porta (padrão 8888):", font=("Arial", 12)).pack(anchor="w", padx=10, pady=(0, 5))
        entry_port = ctk.CTkEntry(main_frame, font=("Arial", 12), height=35)
        entry_port.insert(0, str(self.port))
        entry_port.pack(fill="x", padx=10, pady=(0, 20))
        
        info_frame = ctk.CTkFrame(main_frame)
        info_frame.pack(fill="both", expand=True, padx=10, pady=(0, 20))
        
        info_text = "COMO DESCOBRIR O IP:\n\n"
        info_text += "1. No computador com receptor_peso.py:\n"
        info_text += "   - Abra o Prompt de Comando (cmd)\n"
        info_text += "   - Digite: ipconfig\n"
        info_text += "   - Procure por 'Endereço IPv4'\n\n"
        info_text += "2. Exemplo: 192.168.1.100\n"
        info_text += "3. Use a mesma porta (8888) nos dois sistemas\n\n"
        info_text += "DICA: Use o botão 'IP Local' para preencher\n"
        info_text += "automaticamente com o IP deste computador."
        
        ctk.CTkLabel(info_frame, text=info_text, font=("Arial", 11), justify="left").pack(padx=15, pady=15)
        
        def save_config():
            try:
                new_host = entry_host.get().strip()
                new_port = int(entry_port.get().strip())
                
                if not new_host:
                    new_host = '127.0.0.1'
                
                # Atualiza variáveis
                self.host = new_host
                self.port = new_port
                
                # Salva IMEDIATAMENTE no banco de dados
                self.save_settings()
                
                self.label_network_status.configure(
                    text=f"✅ Configurado: {self.host}:{self.port}\nÚltimo IP salvo automaticamente", 
                    text_color="green"
                )
                
                config_window.destroy()
                print(f"✅ Configuração salva automaticamente: {self.host}:{self.port}")
                
            except ValueError:
                error_window = ctk.CTkToplevel(config_window)
                error_window.title("Erro")
                error_window.geometry("300x100")
                error_window.transient(config_window)
                ctk.CTkLabel(error_window, text="Porta deve ser um número!", text_color="red").pack(pady=20)
                ctk.CTkButton(error_window, text="OK", command=error_window.destroy).pack(pady=10)
        
        def get_local_ip():
            try:
                import socket as sock
                s = sock.socket(sock.AF_INET, sock.SOCK_DGRAM)
                s.connect(("8.8.8.8", 80))
                local_ip = s.getsockname()[0]
                s.close()
                entry_host.delete(0, "end")
                entry_host.insert(0, local_ip)
                # Salva automaticamente o IP local detectado
                self.host = local_ip
                self.save_settings()
            except:
                entry_host.delete(0, "end")
                entry_host.insert(0, "192.168.1.100")
                # Salva IP padrão
                self.host = "192.168.1.100"
                self.save_settings()
        
        def connect_and_close():
            save_config()
            self.after(100, self.connect_network)  # Conecta após salvar
        
        def disconnect_and_close():
            self.disconnect_network()
            config_window.destroy()
        
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.pack(fill="x", padx=10, pady=(0, 10))
        button_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)
        
        btn_ip_local = ctk.CTkButton(button_frame, text="IP Local", command=get_local_ip, font=("Arial", 11), height=40, width=120)
        btn_ip_local.grid(row=0, column=0, padx=2, pady=5, sticky="ew")
        
        btn_salvar = ctk.CTkButton(button_frame, text="Salvar", command=save_config, font=("Arial", 11), height=40, width=120)
        btn_salvar.grid(row=0, column=1, padx=2, pady=5, sticky="ew")
        
        btn_conectar = ctk.CTkButton(button_frame, text="Conectar", command=connect_and_close, font=("Arial", 11), height=40, width=120, fg_color="green")
        btn_conectar.grid(row=0, column=2, padx=2, pady=5, sticky="ew")
        
        btn_desconectar = ctk.CTkButton(button_frame, text="Desconectar", command=disconnect_and_close, font=("Arial", 11), height=40, width=120, fg_color="red")
        btn_desconectar.grid(row=0, column=3, padx=2, pady=5, sticky="ew")

    # --- Funções de Lógica ---
    def find_serial_port(self):
        """Detecta automaticamente a porta serial da balança."""
        ports = serial.tools.list_ports.comports()
        
        if not ports:
            print("Nenhuma porta COM encontrada")
            return None
            
        print("Detectando porta da balança...")
        
        # Prioridade 1: Portas USB-Serial (mais comum para balanças)
        for port, desc, hwid in sorted(ports):
            if any(keyword in desc.upper() for keyword in ["USB-SERIAL", "USB TO SERIAL", "CH340", "CP210", "FTDI"]):
                print(f"Balança detectada em: {port} - {desc}")
                return port
        
        # Prioridade 2: Portas USB genéricas
        for port, desc, hwid in sorted(ports):
            if "USB" in desc.upper():
                print(f"Porta USB encontrada: {port} - {desc}")
                return port
        
        # Prioridade 3: Primeira porta COM disponível
        port = ports[0][0]
        print(f"Usando porta: {port} - {ports[0][1]}")
        return port

    def start_reading(self):
        """Inicia a leitura dos dados da balança em uma thread separada."""
        if self.running:
            return

        port = self.find_serial_port()
        if not port:
            self.label_status.configure(text="✗ Nenhuma porta COM detectada\nVerifique a conexão da balança", text_color="orange")
            if self.current_mode == 2:
                self.label_aguardando.configure(
                    text="✗ Balança não encontrada\nConecte o cabo USB/Serial", 
                    text_color="red"
                )
            return

        try:
            # Configurações automáticas para a porta serial
            self.ser = serial.Serial(
                port=port,
                baudrate=9600,
                bytesize=serial.EIGHTBITS,
                parity=serial.PARITY_NONE,
                stopbits=serial.STOPBITS_ONE,
                timeout=0.5,
                xonxoff=False,
                rtscts=False,
                dsrdtr=False
            )
            
            # Limpa buffers
            self.ser.flushInput()
            self.ser.flushOutput()
            
            self.running = True
            self.thread = threading.Thread(target=self.read_scale_data, daemon=True)
            self.thread.start()
            
            # Obtém descrição da porta
            port_desc = "Porta desconhecida"
            for p, desc, hwid in serial.tools.list_ports.comports():
                if p == port:
                    port_desc = desc
                    break
            
            self.label_status.configure(text=f"✓ Conectado: {port}\n{port_desc}", text_color="green")
            
            # Atualiza indicador do modo 2
            if self.current_mode == 2:
                self.label_aguardando.configure(
                    text="✓ Balança conectada!\nAguardando impressão... Aperte 'I'", 
                    text_color="green"
                )
            
            print(f"✓ Conectado: {port} - {port_desc}")
            
        except serial.SerialException as e:
            self.label_status.configure(text=f"✗ Erro de conexão:\n{str(e)[:50]}...", text_color="red")
            print(f"Erro de conexão: {e}")
            self.ser = None

    def stop_reading(self):
        """Para a leitura e fecha a conexão."""
        self.running = False
        if self.thread and self.thread.is_alive():
            self.thread.join()
        
        if self.ser and self.ser.is_open:
            self.ser.close()
            self.ser = None
        
        self.label_status.configure(text="✗ Desconectado\nBalança offline", text_color="red")
        
        # Reseta indicador do modo 2
        if self.current_mode == 2:
            self.label_aguardando.configure(
                text="✗ Balança desconectada\nReconecte para continuar", 
                text_color="red"
            )

    def read_scale_data(self):
        """Loop que lê os dados da balança conforme o modo selecionado."""
        buffer = ""
        print_buffer = ""
        last_data_time = time.time()
        
        while self.running:
            if self.ser and self.ser.is_open:
                try:
                    # Lê dados disponíveis
                    if self.ser.in_waiting > 0:
                        data = self.ser.read(self.ser.in_waiting).decode('utf-8', errors='ignore')
                        buffer += data
                        last_data_time = time.time()
                        
                        if self.current_mode == 1:
                            # Modo 1: Pesagem contínua
                            while '\n' in buffer or '\r' in buffer:
                                if '\n' in buffer:
                                    line, buffer = buffer.split('\n', 1)
                                else:
                                    line, buffer = buffer.split('\r', 1)
                                
                                line = line.strip()
                                if line:
                                    print(f"Modo 1 - Dados: '{line}'")  # Debug
                                    self.process_weight_data(line)
                        
                        elif self.current_mode == 2:
                            # Modo 2: Captura de impressão + Pesagem contínua
                            print_buffer += data
                            
                            # Processa também dados de peso em tempo real
                            while '\n' in buffer or '\r' in buffer:
                                if '\n' in buffer:
                                    line, buffer = buffer.split('\n', 1)
                                else:
                                    line, buffer = buffer.split('\r', 1)
                                
                                line = line.strip()
                                if line:
                                    print(f"Modo 2 - Dados: '{line}'")  # Debug
                                    self.process_weight_data(line)
                            
                            # Atualiza indicador de recebimento
                            if data.strip():
                                self.after(0, lambda: self.label_aguardando.configure(
                                    text="Recebendo dados...\nNão aperte 'I' novamente", 
                                    text_color="green"
                                ))
                    
                    # No modo 2, verifica se parou de receber dados (fim da impressão)
                    elif self.current_mode == 2 and print_buffer and (time.time() - last_data_time > 2):
                        # Processa dados completos da impressão
                        self.process_print_data(print_buffer)
                        print_buffer = ""
                        
                    # Fallback readline para ambos os modos
                    elif self.current_mode in [1, 2]:
                        line = self.ser.readline().decode('utf-8', errors='ignore').strip()
                        if line:
                            print(f"Modo {self.current_mode} - Readline: '{line}'")  # Debug
                            self.process_weight_data(line)
                            
                except serial.SerialException as e:
                    print(f"Erro de leitura serial: {e}")
                    self.after(0, lambda: self.label_status.configure(text=f"Erro de leitura: {e}", text_color="red"))
                    self.stop_reading()
                    break
                except Exception as e:
                    print(f"Erro inesperado: {e}")
                    
            time.sleep(0.05)
    
    def process_weight_data(self, line):
        """Processa os dados de peso recebidos (Modo 1)."""
        try:
            patterns = [
                r'[-+]?\d+\.\d+',
                r'[-+]?\d+',
                r'\d+\.\d+',
                r'\d+',
            ]
            
            peso = None
            for pattern in patterns:
                match = re.search(pattern, line)
                if match:
                    try:
                        peso = float(match.group())
                        break
                    except ValueError:
                        continue
            
            if peso is not None:
                self.after(0, lambda p=peso: self.update_label(f"{p:.2f} kg"))
                # Envia dados para terminal remoto
                self.send_weight_data(peso, "pesagem_continua")
                print(f"Peso processado: {peso:.2f} kg")
            else:
                print(f"Não foi possível extrair peso de: '{line}'")
                
        except Exception as e:
            print(f"Erro ao processar dados: {e}")
    
    def process_print_data(self, data):
        """Processa os dados completos da impressão (Modo 2)."""
        try:
            # Limpa e formata os dados
            formatted_data = data.replace('\r\n', '\n').replace('\r', '\n')
            
            # Adiciona timestamp
            timestamp = time.strftime("%d/%m/%Y %H:%M:%S")
            header = f"\n{'='*50}\nIMPRESSÃO RECEBIDA - {timestamp}\n{'='*50}\n"
            
            full_data = header + formatted_data + "\n" + "="*50 + "\n"
            
            # Atualiza a interface
            self.after(0, lambda: self.update_print_display(full_data, formatted_data))
            
            # Envia dados de impressão para terminal remoto (dados formatados)
            self.send_print_data(full_data)
            
            print(f"Dados de impressão processados ({len(data)} bytes)")
            print(f"Conteúdo: {repr(data[:200])}...")  # Debug
            
        except Exception as e:
            print(f"Erro ao processar dados de impressão: {e}")
    
    def update_print_display(self, display_data, original_data=None):
        """Atualiza a exibição dos dados de impressão."""
        try:
            self.text_impressao.configure(state="normal")
            self.text_impressao.insert("end", display_data)
            self.text_impressao.see("end")
            self.text_impressao.configure(state="disabled")
            
            # Impressão automática se habilitada
            if self.auto_print.get() and original_data:
                # Usa os dados formatados do display em vez dos dados brutos
                self.print_direct(display_data)
                self.label_aguardando.configure(
                    text="✓ Impresso automaticamente!\nAperte 'I' para nova captura", 
                    text_color="green"
                )
            else:
                self.label_aguardando.configure(
                    text="Dados recebidos!\nAperte 'I' novamente para nova captura", 
                    text_color="blue"
                )
                
        except Exception as e:
            print(f"Erro ao atualizar display: {e}")

    def update_label(self, text):
        """Atualiza o rótulo do peso na interface principal."""
        try:
            self.label_peso.configure(text=text)
        except Exception as e:
            print(f"Erro ao atualizar label: {e}")


    
    def on_closing(self):
        """Função chamada ao fechar a janela - salva configurações antes de fechar."""
        print("🔄 Fechando aplicação...")
        
        # Salva configurações antes de fechar
        try:
            self.save_settings()
            print("✅ Configurações salvas antes de fechar")
        except:
            print("⚠️  Erro ao salvar configurações finais")
        
        self.stop_reading()
        self.disconnect_network()
        
        # Fecha conexão do banco
        if hasattr(self, 'conn') and self.conn:
            try:
                self.conn.close()
                print("✅ Banco de dados fechado")
            except:
                pass
        
        self.destroy()

if __name__ == "__main__":
    app = App()
    app.mainloop()