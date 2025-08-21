# 🔌 Documentação da API - Sistema de Pesagem

Documentação técnica das interfaces e protocolos do sistema.

## 📡 Protocolo de Comunicação Serial

### Configuração da Porta Serial

```python
CONFIGURAÇÕES_PADRÃO = {
    'baudrate': 9600,
    'bytesize': 8,
    'parity': 'N',
    'stopbits': 1,
    'timeout': 1
}
```

### Formato de Dados da Balança

#### Dados de Peso
```
Formato: Texto livre com peso em kg
Exemplo: "PESO: 1234.56 kg"
```

#### Tickets de Pesagem
```
Formato: Layout completo do ticket
Codificação: UTF-8
Terminador: \n (nova linha)
```

## 🌐 Protocolo TCP/IP

### Configuração de Rede

```python
CONFIGURAÇÕES_REDE = {
    'host': '127.0.0.1',  # IP do servidor
    'port': 8888,         # Porta padrão
    'timeout': 30,        # Timeout em segundos
    'buffer_size': 1024   # Tamanho do buffer
}
```

### Formato de Mensagens JSON

#### Dados de Peso
```json
{
    "tipo": "peso",
    "peso": 1234.56,
    "unidade": "kg",
    "timestamp": 1640995200.0,
    "modo": 2,
    "info": "Pesagem normal"
}
```

#### Dados de Impressão
```json
{
    "tipo": "impressao",
    "dados": "FRANGO DOURADO\nRUA SIZENANDO...",
    "timestamp": 1640995200.0,
    "modo": 2
}
```

### Códigos de Status

| Código | Descrição |
|--------|-----------|
| 200 | Dados recebidos com sucesso |
| 400 | Formato de dados inválido |
| 500 | Erro interno do servidor |
| 503 | Servidor indisponível |

## 🗄️ Banco de Dados

### Estrutura das Tabelas

#### Tabela: settings (Sistema Principal)
```sql
CREATE TABLE settings (
    id INTEGER PRIMARY KEY,
    porta_serial TEXT DEFAULT 'COM1',
    baudrate INTEGER DEFAULT 9600,
    host_remoto TEXT DEFAULT '127.0.0.1',
    porta_remota INTEGER DEFAULT 8888,
    impressora_selecionada TEXT DEFAULT 'Padrão',
    impressao_automatica INTEGER DEFAULT 0,
    tema TEXT DEFAULT 'dark'
);
```

#### Tabela: settings (Sistema Receptor)
```sql
CREATE TABLE settings (
    id INTEGER PRIMARY KEY,
    host TEXT DEFAULT '0.0.0.0',
    port INTEGER DEFAULT 8888,
    selected_printer TEXT DEFAULT 'Padrão',
    auto_print INTEGER DEFAULT 0
);
```

### Operações CRUD

#### Carregar Configurações
```python
def load_settings(self):
    cursor = self.conn.cursor()
    cursor.execute('SELECT * FROM settings WHERE id = 1')
    return cursor.fetchone()
```

#### Salvar Configurações
```python
def save_settings(self, config):
    cursor = self.conn.cursor()
    cursor.execute('''
        INSERT OR REPLACE INTO settings 
        (id, host, port, selected_printer, auto_print)
        VALUES (1, ?, ?, ?, ?)
    ''', config)
    self.conn.commit()
```

## 🖨️ Sistema de Impressão

### Detecção de Tipo de Impressora

```python
def is_thermal_printer(self, printer_name):
    thermal_keywords = [
        'TM-T', 'TM-U', 'TM-H', 'TM-P',  # EPSON
        'BEMATECH', 'DARUMA', 'ELGIN',   # Fiscais
        'FISCAL', 'ECF', 'SAT',          # Termos
        'RECEIPT', 'POS PRINTER'         # Tipos
    ]
    return any(keyword in printer_name.upper() 
               for keyword in thermal_keywords)
```

### Formatação para Impressoras Térmicas

```python
def format_thermal(self, content):
    # Papel 8cm, sem margens laterais
    formatted = content.lstrip()
    # Adiciona comando de corte
    formatted += "\n\n\n" + chr(29) + chr(86) + chr(0)
    return formatted.encode('cp1252')
```

### Formatação para Impressoras A4

```python
def format_a4(self, content):
    header = "=" * 80 + "\n"
    header += "RELATÓRIO DE PESAGEM".center(80) + "\n"
    header += "=" * 80 + "\n\n"
    
    # Adiciona margens
    lines = [f"    {line}" for line in content.split('\n')]
    
    footer = "\n\n" + "=" * 80 + "\n"
    footer += "Fim do Relatório".center(80)
    
    return header + "\n".join(lines) + footer
```

## 🔧 Classes Principais

### Classe App (Sistema Principal)

```python
class App(ctk.CTk):
    def __init__(self):
        # Inicialização da interface
        # Configuração de variáveis
        # Setup da comunicação serial
        # Setup da comunicação de rede
        
    def read_serial_data(self):
        # Lê dados da porta serial
        # Processa tickets de pesagem
        # Envia para sistema remoto
        
    def send_to_network(self, data):
        # Envia dados via TCP/IP
        # Trata erros de conexão
        # Reconecta automaticamente
```

### Classe ReceptorPeso (Sistema Receptor)

```python
class ReceptorPeso(ctk.CTk):
    def __init__(self):
        # Inicialização da interface
        # Setup do servidor TCP/IP
        # Configuração de impressão
        
    def start_server(self):
        # Inicia servidor TCP/IP
        # Aceita conexões de clientes
        # Processa dados recebidos
        
    def process_weight_data(self, data):
        # Processa dados JSON
        # Atualiza interface
        # Executa impressão automática
```

## 🔄 Fluxo de Dados

### Sequência de Operação

1. **Inicialização**
   ```
   Sistema Principal → Conecta Serial → Carrega Configurações
   Sistema Receptor → Inicia Servidor → Aguarda Conexões
   ```

2. **Pesagem**
   ```
   Balança → Serial → Sistema Principal → Processa → TCP/IP → Receptor
   ```

3. **Impressão**
   ```
   Dados → Formatação → Detecção Impressora → Envio → Impressão
   ```

### Tratamento de Erros

```python
try:
    # Operação principal
    result = operation()
except SerialException as e:
    # Erro de comunicação serial
    self.handle_serial_error(e)
except socket.error as e:
    # Erro de rede
    self.handle_network_error(e)
except Exception as e:
    # Erro genérico
    self.handle_generic_error(e)
```

## 🧪 Testes

### Teste de Comunicação Serial

```python
def test_serial_connection():
    try:
        ser = serial.Serial('COM1', 9600, timeout=1)
        ser.write(b'TEST\n')
        response = ser.read(100)
        ser.close()
        return len(response) > 0
    except:
        return False
```

### Teste de Comunicação TCP/IP

```python
def test_network_connection(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except:
        return False
```

### Teste de Impressão

```python
def test_printer(printer_name):
    try:
        import win32print
        hPrinter = win32print.OpenPrinter(printer_name)
        win32print.ClosePrinter(hPrinter)
        return True
    except:
        return False
```

## 📊 Monitoramento e Logs

### Sistema de Logs

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('sistema.log'),
        logging.StreamHandler()
    ]
)
```

### Métricas de Performance

```python
class PerformanceMonitor:
    def __init__(self):
        self.start_time = time.time()
        self.operations_count = 0
        self.errors_count = 0
    
    def log_operation(self, operation_type, duration):
        self.operations_count += 1
        logging.info(f"{operation_type}: {duration:.3f}s")
    
    def get_stats(self):
        uptime = time.time() - self.start_time
        return {
            'uptime': uptime,
            'operations': self.operations_count,
            'errors': self.errors_count,
            'ops_per_second': self.operations_count / uptime
        }
```

## 🔐 Segurança

### Validação de Dados

```python
def validate_weight_data(data):
    try:
        parsed = json.loads(data)
        required_fields = ['tipo', 'timestamp']
        
        if not all(field in parsed for field in required_fields):
            return False
            
        if parsed['tipo'] == 'peso':
            return 'peso' in parsed and isinstance(parsed['peso'], (int, float))
        elif parsed['tipo'] == 'impressao':
            return 'dados' in parsed and isinstance(parsed['dados'], str)
            
        return False
    except:
        return False
```

### Sanitização de Entrada

```python
def sanitize_input(text):
    # Remove caracteres perigosos
    dangerous_chars = ['<', '>', '&', '"', "'"]
    for char in dangerous_chars:
        text = text.replace(char, '')
    
    # Limita tamanho
    return text[:1000]
```

## 📞 Suporte para Desenvolvedores

### Extensibilidade

O sistema foi projetado para ser facilmente extensível:

- **Novos Protocolos**: Adicione novos formatos de dados
- **Impressoras**: Implemente suporte para novos tipos
- **Interfaces**: Customize a aparência e layout
- **Banco de Dados**: Adicione novas tabelas e campos

### Contribuição

Para contribuir com melhorias na API:

1. Fork o repositório
2. Crie branch para sua feature
3. Implemente testes
4. Documente mudanças
5. Submeta pull request

---

**Documentação da API v1.0** 🔌

Para dúvidas técnicas específicas, consulte o código fonte ou abra uma issue no GitHub.