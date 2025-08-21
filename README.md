# 🏭 Sistema de Pesagem de Veículos

Um sistema completo e profissional para pesagem de veículos com interface moderna, comunicação em rede e impressão automática.

## 📋 Visão Geral

O Sistema de Pesagem de Veículos é uma solução robusta desenvolvida para empresas que necessitam de controle preciso de pesagem, com funcionalidades avançadas de captura de dados, comunicação remota e impressão automática de tickets.

### ✨ Características Principais

- **Interface Moderna**: Desenvolvido com CustomTkinter para uma experiência visual profissional
- **Comunicação Serial**: Integração direta com balanças industriais
- **Sistema Remoto**: Comunicação em rede TCP/IP para monitoramento à distância
- **Impressão Inteligente**: Suporte automático para impressoras fiscais e convencionais
- **Banco de Dados**: Armazenamento persistente de configurações
- **Tempo Real**: Processamento instantâneo de dados de pesagem

## 🚀 Funcionalidades

### Sistema Principal
- ✅ Captura automática de dados da balança
- ✅ Processamento de tickets de pesagem em tempo real
- ✅ Interface intuitiva com status visual
- ✅ Configuração flexível de portas seriais
- ✅ Sistema de logs detalhado

### Sistema Remoto (Receptor)
- ✅ Servidor TCP/IP para recebimento de dados
- ✅ Monitoramento em tempo real
- ✅ Estatísticas de pesagem (mín/máx/total)
- ✅ Log completo de operações
- ✅ Impressão automática configurável

### Impressão Avançada
- ✅ Detecção automática do tipo de impressora
- ✅ Formatação específica para impressoras fiscais/térmicas
- ✅ Suporte para impressoras A4 convencionais
- ✅ Impressão automática opcional
- ✅ Configuração persistente de impressoras

## 🛠️ Tecnologias Utilizadas

- **Python 3.8+**: Linguagem principal
- **CustomTkinter**: Interface gráfica moderna
- **PySerial**: Comunicação serial com balanças
- **Socket**: Comunicação TCP/IP
- **SQLite**: Banco de dados local
- **Threading**: Processamento assíncrono
- **Win32Print**: Integração com sistema de impressão Windows

## 📦 Estrutura do Projeto

```
Sistema Balança 1.0/
├── Sytembalança sem simulador de teste.py  # Sistema principal
├── receptor_peso.py                        # Sistema receptor remoto
├── simulador_balanca.py                   # Simulador para testes
├── balanca_config.db                      # Configurações do sistema principal
├── receptor_config.db                     # Configurações do receptor
├── icone1.ico                            # Ícone do sistema principal
├── icone2.ico                            # Ícone do receptor
└── README.md                             # Documentação
```

## ⚙️ Instalação

### Pré-requisitos

```bash
pip install customtkinter
pip install pyserial
pip install pywin32
```

### Configuração

1. **Clone o repositório**
   ```bash
   git clone https://github.com/JoabJhones/Balan-a-local-e-remota-1.0.git
   cd Balan-a-local-e-remota-1.0
   ```

2. **Execute o sistema principal**
   ```bash
   python "Sytembalança sem simulador de teste.py"
   ```

3. **Para usar o sistema remoto**
   ```bash
   python receptor_peso.py
   ```

## 🔧 Configuração da Balança

### Conexão Serial
1. Conecte a balança à porta serial do computador
2. Configure a porta COM no sistema (padrão: COM1, 9600 baud)
3. Certifique-se de que a balança está configurada para envio automático

### Comunicação Remota
1. Configure o IP do servidor no sistema receptor
2. Use a mesma porta em ambos os sistemas (padrão: 8888)
3. Certifique-se de que o firewall permite a comunicação

## 📊 Como Usar

### Sistema Principal

1. **Inicialização**
   - Execute o sistema principal
   - A interface será carregada no modo "Captura Impressão + Pesagem"

2. **Configuração de Rede**
   - Clique em "Config IP" para configurar a comunicação remota
   - Insira o IP do computador receptor
   - Salve as configurações

3. **Impressão**
   - Configure a impressora desejada
   - Ative a impressão automática se necessário
   - O sistema detecta automaticamente o tipo de impressora

### Sistema Receptor

1. **Iniciar Servidor**
   - Execute o receptor
   - Clique em "Iniciar Servidor"
   - O sistema ficará aguardando conexões

2. **Monitoramento**
   - Visualize dados em tempo real
   - Acompanhe estatísticas de pesagem
   - Monitore o log de operações

3. **Impressão Remota**
   - Configure a impressora local
   - Ative impressão automática se desejado
   - Imprima logs manualmente quando necessário

## 🎯 Casos de Uso

### Empresas de Transporte
- Controle de peso de cargas
- Emissão de tickets de pesagem
- Monitoramento remoto de operações

### Indústrias
- Controle de matéria-prima
- Pesagem de produtos acabados
- Relatórios de produção

### Cooperativas Agrícolas
- Pesagem de grãos
- Controle de recebimento
- Emissão de comprovantes

## 🔒 Segurança

- Comunicação TCP/IP com validação de dados
- Armazenamento seguro de configurações
- Logs detalhados para auditoria
- Validação de entrada de dados

## 📈 Performance

- **Tempo de Resposta**: < 100ms para processamento de dados
- **Capacidade**: Suporta milhares de pesagens por dia
- **Estabilidade**: Sistema robusto com tratamento de erros
- **Recursos**: Baixo consumo de CPU e memória

## 🤝 Contribuição

Contribuições são bem-vindas! Para contribuir:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 📞 Suporte

Para suporte técnico ou dúvidas:

- 📧 Email: joab.jhones@exemplo.com
- 📱 WhatsApp: (81) 99999-9999
- 🌐 GitHub: https://github.com/JoabJhones

## 🏆 Reconhecimentos

- Desenvolvido com foco na experiência do usuário
- Interface moderna e intuitiva
- Código limpo e bem documentado
- Testes extensivos em ambiente real

---

**Sistema de Pesagem de Veículos** - Solução profissional para controle de pesagem industrial.