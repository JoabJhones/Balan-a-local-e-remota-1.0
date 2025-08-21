# 📋 Guia de Instalação - Sistema de Pesagem de Veículos

Este guia fornece instruções detalhadas para instalação e configuração do sistema.

## 🔧 Pré-requisitos

### Sistema Operacional
- Windows 10 ou superior
- Arquitetura x64 recomendada

### Python
- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Hardware
- Porta serial disponível (para conexão com balança)
- Conexão de rede (para sistema remoto)
- Impressora (opcional, para impressão de tickets)

## 📦 Instalação

### Método 1: Instalação via Git

1. **Clone o repositório**
   ```bash
   git clone https://github.com/JoabJhones/Balan-a-local-e-remota-1.0.git
   cd Balan-a-local-e-remota-1.0
   ```

2. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

### Método 2: Download Direto

1. Baixe o arquivo ZIP do projeto
2. Extraia para uma pasta de sua escolha
3. Abra o terminal na pasta do projeto
4. Execute: `pip install -r requirements.txt`

## ⚙️ Configuração Inicial

### 1. Configuração da Balança

#### Conexão Serial
- Conecte a balança à porta serial do computador
- Anote a porta COM utilizada (ex: COM1, COM2)
- Configure a balança para:
  - Baud rate: 9600
  - Data bits: 8
  - Stop bits: 1
  - Parity: None

#### Configuração no Sistema
1. Execute o sistema principal
2. A porta será detectada automaticamente
3. Se necessário, configure manualmente na interface

### 2. Configuração de Rede (Opcional)

Para usar o sistema remoto:

#### No Computador Principal (Balança)
1. Execute: `python "Sytembalança sem simulador de teste.py"`
2. Clique em "Config IP"
3. Configure o IP do computador receptor
4. Porta padrão: 8888

#### No Computador Receptor
1. Execute: `python receptor_peso.py`
2. Clique em "Configurar Rede"
3. Configure:
   - IP: 0.0.0.0 (para aceitar de qualquer IP)
   - Porta: 8888
4. Clique em "Iniciar Servidor"

### 3. Configuração de Impressora

#### Impressoras Suportadas
- **Fiscais/Térmicas**: EPSON TM-T, Bematech, Daruma, Elgin
- **Convencionais**: Qualquer impressora A4 padrão

#### Configuração
1. No sistema, vá para "Configuração de Impressão"
2. Clique em "Atualizar" para listar impressoras
3. Selecione a impressora desejada
4. Clique em "Salvar"
5. Ative "Impressão Automática" se desejado

## 🚀 Primeiro Uso

### Sistema Principal

1. **Inicialização**
   ```bash
   python "Sytembalança sem simulador de teste.py"
   ```

2. **Verificação**
   - Status deve mostrar "Balança conectada"
   - Interface carregada no modo ativo

3. **Teste**
   - Coloque peso na balança
   - Verifique se os dados aparecem na tela
   - Teste impressão se configurada

### Sistema Receptor

1. **Inicialização**
   ```bash
   python receptor_peso.py
   ```

2. **Ativação**
   - Clique em "Iniciar Servidor"
   - Status deve mostrar "Servidor ativo"

3. **Conexão**
   - Execute o sistema principal
   - Configure a rede para conectar ao receptor
   - Verifique se a conexão é estabelecida

## 🔍 Solução de Problemas

### Problemas Comuns

#### "Porta serial não encontrada"
- Verifique se a balança está conectada
- Confirme a porta COM no Gerenciador de Dispositivos
- Reinicie o sistema se necessário

#### "Erro de conexão de rede"
- Verifique se o firewall está bloqueando
- Confirme se os IPs estão corretos
- Teste conectividade com `ping`

#### "Impressora não encontrada"
- Verifique se a impressora está instalada
- Clique em "Atualizar" na lista de impressoras
- Teste impressão pelo Windows

### Logs de Erro

Os logs são salvos em:
- Sistema principal: `balanca_config.db`
- Sistema receptor: `receptor_config.db`

### Suporte Técnico

Se os problemas persistirem:
1. Verifique os logs de erro
2. Consulte a documentação completa
3. Abra uma issue no GitHub
4. Entre em contato com o suporte

## 📊 Configurações Avançadas

### Personalização da Interface
- Tema: Modificável no código (dark/light)
- Cores: Configuráveis via CustomTkinter
- Tamanho: Redimensionável

### Configuração de Rede Avançada
- Timeout: Configurável no código
- Buffer: Ajustável para diferentes volumes
- Reconexão: Automática com retry

### Configuração de Impressão
- Formatos: Personalizáveis
- Margens: Ajustáveis
- Codificação: CP1252 para fiscais, UTF-8 para A4

## 🔄 Atualizações

Para atualizar o sistema:

1. **Via Git**
   ```bash
   git pull origin main
   pip install -r requirements.txt
   ```

2. **Manual**
   - Baixe a nova versão
   - Substitua os arquivos
   - Mantenha os arquivos .db (configurações)

## 🛡️ Backup

### Configurações
Faça backup dos arquivos:
- `balanca_config.db`
- `receptor_config.db`

### Restauração
- Copie os arquivos .db para a nova instalação
- As configurações serão carregadas automaticamente

## 📞 Suporte

Para dúvidas sobre instalação:
- 📧 Email: joab.jhones@exemplo.com
- 📱 WhatsApp: (81) 99999-9999
- 🌐 Documentação: [GitHub Wiki](https://github.com/JoabJhones/Balan-a-local-e-remota-1.0/wiki)

---

**Instalação concluída com sucesso!** 🎉

O sistema está pronto para uso. Consulte o [Manual do Usuário](MANUAL.md) para instruções detalhadas de operação.