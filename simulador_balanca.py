import customtkinter as ctk
import serial
import serial.tools.list_ports
import time

# Configura o tema do CustomTkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# A porta serial que o simulador vai usar.
# IMPORTANTE: Use a mesma porta que você configurou no com0com (e que não está no seu app principal)
PORTA_SIMULADOR = 'COM3' 
BAUD_RATE = 9600

class SimuladorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Configurações da Janela ---
        self.title("Simulador de Balança - FRANGO DOURADO")
        self.geometry("450x250")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- Variáveis de Controle ---
        self.ser = None

        # --- Widgets da Interface ---
        # ⚠️ IMPORTANTE: Os widgets precisam ser criados ANTES de serem usados.
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)

        self.label_titulo = ctk.CTkLabel(self.main_frame, text="SIMULADOR - FRANGO DOURADO", font=("Arial", 18, "bold"))
        self.label_titulo.grid(row=0, column=0, pady=(10, 5))
        
        self.label_info = ctk.CTkLabel(self.main_frame, text="Digite o peso para gerar ticket completo:", font=("Arial", 12))
        self.label_info.grid(row=1, column=0, pady=(0, 5))

        self.input_peso = ctk.CTkEntry(self.main_frame, placeholder_text="Ex: 13810", font=("Arial", 14))
        self.input_peso.grid(row=2, column=0, pady=(0, 10))

        self.button_enviar = ctk.CTkButton(self.main_frame, text="Enviar Ticket Completo", command=self.enviar_peso, font=("Arial", 16))
        self.button_enviar.grid(row=3, column=0, pady=(0, 10))

        self.label_status = ctk.CTkLabel(self.main_frame, text="Status: Desconectado", font=("Arial", 12), text_color="red")
        self.label_status.grid(row=4, column=0)
        
        self.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # --- Agora, chame a função para abrir a porta serial ---
        # Ela agora pode usar o rótulo 'label_status' que já foi criado.
        self.abrir_porta_serial()

    def abrir_porta_serial(self):
        """Tenta abrir a porta serial uma única vez."""
        try:
            self.ser = serial.Serial(PORTA_SIMULADOR, BAUD_RATE, timeout=1)
            self.label_status.configure(text=f"Status: Conectado em {PORTA_SIMULADOR}", text_color="green")
        except serial.SerialException as e:
            self.label_status.configure(text=f"Erro: {e}", text_color="red")
            self.ser = None

    def gerar_ticket_layout(self, peso):
        """Gera o layout do ticket com os dados da pesagem."""
        from datetime import datetime
        import random
        
        # Dados dinâmicos
        data_hora = datetime.now().strftime("%d/%m/%y %H.%M")
        placa = f"MCV{random.randint(1000, 9999)}"
        num_pesagem = f"{random.randint(1, 999999):07d}"
        ticket_num = f"{random.randint(1, 999999):07d}"
        
        # Layout do ticket
        ticket = f"""FRANGO DOURADO
RUA- SIZENANDO CARNEIRO LEAO, 10
BAIRRO NOVO - CARPINA/PE
81 3621-1544
------------------------------------------------
ENTRADA: {data_hora}
PLACA DO VEICULO: {placa}
NUMERO DA PESAGEM DE ENTRADA.: {num_pesagem}
TICKET NUM.: {ticket_num}
TICKET NUM.: {ticket_num}
LIQ. DE ENTRADA:      {peso:>6.0f}kg

TARA DO VEICULO:          0kg


FRANGO DOURADO

"""
        
        return ticket
    
    def enviar_peso(self):
        """Envia o peso digitado e o layout do ticket para a porta serial."""
        if not self.ser or not self.ser.is_open:
            self.label_status.configure(text="Erro: Porta serial fechada!", text_color="red")
            return

        peso_str = self.input_peso.get()
        
        # Validação simples do input
        try:
            peso_float = float(peso_str)
            
            # Gera o ticket completo
            ticket_layout = self.gerar_ticket_layout(peso_float)
            
            # Envia o ticket completo
            self.ser.write(ticket_layout.encode('utf-8'))
            self.label_status.configure(text=f"Status: Ticket enviado - Peso: {peso_float}kg", text_color="green")
            
        except ValueError:
            self.label_status.configure(text="Erro: Digite um número válido!", text_color="orange")

    def on_closing(self):
        """Fecha a porta serial ao fechar a janela."""
        if self.ser and self.ser.is_open:
            self.ser.close()
        self.destroy()

if __name__ == "__main__":
    app = SimuladorApp()
    app.mainloop()