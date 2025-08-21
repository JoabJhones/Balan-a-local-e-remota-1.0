# 📖 Manual do Usuário - Sistema de Pesagem de Veículos

Guia completo para operação do sistema de pesagem.

## 🎯 Visão Geral

O Sistema de Pesagem de Veículos é composto por dois módulos principais:
- **Sistema Principal**: Conecta diretamente à balança e processa dados
- **Sistema Receptor**: Recebe dados remotamente via rede

## 🖥️ Sistema Principal

### Inicialização

1. Execute o arquivo principal:
   ```bash
   python "Sytembalança sem simulador de teste.py"
   ```

2. A interface será carregada com:
   - Painel esquerdo: Controles e configurações
   - Painel direito: Área de exibição de dados

### Interface Principal

#### Painel de Controles (Esquerda)

**Sistema Ativo**
- Modo único: "Captura Impressão + Pesagem"
- Processa automaticamente dados da balança

**Terminal Remoto**
- "Config IP": Configura conexão com sistema receptor
- Permite envio de dados para monitoramento remoto

**Status**
- Mostra estado da conexão com balança
- Indica status da conexão de rede

**Configuração de Impressão**
- Checkbox "Impressão Automática"
- Seletor de impressora
- Botões "Salvar" e "Atualizar"

#### Área de Exibição (Direita)

- **Modo Ativo**: Exibe dados de impressão recebidos da balança
- **Log em Tempo Real**: Mostra tickets processados
- **Botão Limpar**: Remove dados da tela

### Operações Básicas

#### Pesagem Normal

1. Sistema detecta automaticamente dados da balança
2. Processa tickets de pesagem
3. Exibe informações na tela
4. Envia para sistema remoto (se configurado)
5. Imprime automaticamente (se habilitado)

#### Configuração de Rede

1. Clique em "Config IP"
2. Insira o IP do computador receptor
3. Configure a porta (padrão: 8888)
4. Clique "Salvar"
5. Teste a conexão

#### Configuração de Impressão

1. Clique "Atualizar" para listar impressoras
2. Selecione a impressora desejada
3. Clique "Salvar"
4. Ative "Impressão Automática" se necessário

## 🌐 Sistema Receptor

### Inicialização

1. Execute o receptor:
   ```bash
   python receptor_peso.py
   ```

2. Interface com três seções:
   - Esquerda: Peso atual e informações
   - Centro: Configurações
   - Direita: Log de dados

### Interface do Receptor

#### Painel Principal (Esquerda)

**Peso Atual**
- Exibe peso em tempo real
- Atualização instantânea

**Informações de Conexão**
- Última atualização
- Modo de operação
- Status do cliente
- Total de dados recebidos

**Estatísticas**
- Peso mínimo e máximo
- Contador de impressões
- Contador de pesagens

**Configuração de Impressão**
- Impressão automática
- Seleção de impressora
- Botões de configuração

#### Log de Dados (Direita)

- Histórico completo de dados recebidos
- Timestamps detalhados
- Botões "Imprimir" e "Limpar Log"

### Operações do Receptor

#### Iniciar Monitoramento

1. Clique "Iniciar Servidor"
2. Sistema fica aguardando conexões
3. Status muda para "Servidor ativo"

#### Recebimento de Dados

1. Dados chegam automaticamente do sistema principal
2. Peso é atualizado em tempo real
3. Impressões são registradas no log
4. Estatísticas são atualizadas

#### Impressão Remota

1. Configure a impressora local
2. Ative impressão automática (opcional)
3. Use "Imprimir" para imprimir log manualmente

## 🔧 Configurações Avançadas

### Configuração de Rede

#### Sistema Principal
- IP de destino: IP do computador receptor
- Porta: Deve ser igual em ambos sistemas
- Timeout: Configurável no código

#### Sistema Receptor
- IP do servidor: 0.0.0.0 (aceita qualquer IP)
- Porta: Mesma do sistema principal
- Buffer: Ajustável para volume de dados

### Tipos de Impressora

#### Impressoras Fiscais/Térmicas
- Detectadas automaticamente
- Formatação específica para papel 8cm
- Comando de corte automático
- Codificação CP1252

#### Impressoras Convencionais (A4)
- Formatação expandida
- Margens adequadas
- Cabeçalho e rodapé
- Codificação UTF-8

### Personalização

#### Temas
- Modo escuro (padrão)
- Modo claro (modificável no código)
- Cores personalizáveis

#### Layout
- Interface responsiva
- Redimensionamento automático
- Painéis ajustáveis

## 🚨 Solução de Problemas

### Problemas de Conexão

#### Balança não conecta
1. Verifique cabo serial
2. Confirme porta COM
3. Teste com outro cabo
4. Reinicie o sistema

#### Rede não conecta
1. Verifique firewall
2. Teste conectividade (ping)
3. Confirme IPs e portas
4. Reinicie ambos sistemas

### Problemas de Impressão

#### Impressora não detectada
1. Verifique instalação da impressora
2. Clique "Atualizar"
3. Teste impressão pelo Windows
4. Reinicie o spooler de impressão

#### Formatação incorreta
1. Verifique tipo de impressora
2. Teste com impressora padrão
3. Ajuste configurações no código

### Problemas de Performance

#### Sistema lento
1. Feche aplicações desnecessárias
2. Verifique uso de CPU
3. Reinicie o sistema
4. Atualize drivers

#### Perda de dados
1. Verifique conexões
2. Monitore logs de erro
3. Ajuste timeouts
4. Implemente retry automático

## 📊 Monitoramento

### Logs do Sistema

#### Localização
- Sistema principal: Console e interface
- Sistema receptor: Log detalhado na tela
- Arquivos de configuração: .db files

#### Informações Registradas
- Timestamps de operações
- Dados de pesagem
- Erros de conexão
- Configurações alteradas

### Estatísticas

#### Métricas Disponíveis
- Total de pesagens
- Peso mínimo/máximo
- Número de impressões
- Dados recebidos

#### Análise de Performance
- Tempo de resposta
- Taxa de sucesso
- Conectividade de rede
- Uso de recursos

## 🔄 Manutenção

### Backup Regular

#### Configurações
- Copie arquivos .db
- Salve configurações de rede
- Documente configurações de impressora

#### Restauração
- Substitua arquivos .db
- Reconfigure rede se necessário
- Teste todas as funcionalidades

### Atualizações

#### Verificação de Versão
- Consulte CHANGELOG.md
- Verifique compatibilidade
- Faça backup antes de atualizar

#### Processo de Atualização
1. Pare todos os sistemas
2. Faça backup das configurações
3. Substitua arquivos do programa
4. Teste funcionalidades básicas
5. Restaure configurações se necessário

## 📞 Suporte Técnico

### Informações para Suporte

Ao entrar em contato, tenha em mãos:
- Versão do sistema
- Sistema operacional
- Modelo da balança
- Tipo de impressora
- Descrição detalhada do problema
- Logs de erro (se disponíveis)

### Canais de Suporte

- 📧 Email: suporte@sistema-balanca.com
- 📱 WhatsApp: (81) 99999-9999
- 🌐 GitHub Issues: Para bugs e melhorias
- 📖 Documentação: Wiki do projeto

---

**Manual atualizado para versão 1.0** 📋

Para dúvidas específicas, consulte a documentação técnica ou entre em contato com o suporte.