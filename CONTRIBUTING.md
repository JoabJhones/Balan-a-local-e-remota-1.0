# Contribuindo para o Sistema de Pesagem de Veículos

Obrigado por considerar contribuir para o nosso projeto! Este documento fornece diretrizes para contribuições.

## Como Contribuir

### Reportando Bugs

1. Verifique se o bug já foi reportado nas [Issues](https://github.com/JoabJhones/Balan-a-local-e-remota-1.0/issues)
2. Se não encontrar, crie uma nova issue com:
   - Título claro e descritivo
   - Descrição detalhada do problema
   - Passos para reproduzir o bug
   - Comportamento esperado vs atual
   - Screenshots se aplicável
   - Informações do sistema (Windows, Python, etc.)

### Sugerindo Melhorias

1. Abra uma issue com a tag "enhancement"
2. Descreva claramente a melhoria proposta
3. Explique por que seria útil para o projeto
4. Forneça exemplos de uso se possível

### Contribuindo com Código

#### Configuração do Ambiente

1. Faça fork do repositório
2. Clone seu fork localmente:
   ```bash
   git clone https://github.com/JoabJhones/Balan-a-local-e-remota-1.0.git
   cd Balan-a-local-e-remota-1.0
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

#### Padrões de Código

- Use Python 3.8+ 
- Siga PEP 8 para estilo de código
- Adicione docstrings para funções e classes
- Use nomes descritivos para variáveis e funções
- Mantenha funções pequenas e focadas
- Adicione comentários para lógica complexa

#### Estrutura de Commits

Use mensagens de commit claras:
```
tipo: descrição breve

Descrição mais detalhada se necessário.

- Mudança específica 1
- Mudança específica 2
```

Tipos de commit:
- `feat`: nova funcionalidade
- `fix`: correção de bug
- `docs`: mudanças na documentação
- `style`: formatação, sem mudança de código
- `refactor`: refatoração de código
- `test`: adição ou correção de testes
- `chore`: tarefas de manutenção

#### Processo de Pull Request

1. Crie uma branch para sua feature:
   ```bash
   git checkout -b feature/nome-da-feature
   ```

2. Faça suas mudanças e commits

3. Teste suas mudanças:
   - Execute o sistema principal
   - Teste o sistema receptor
   - Verifique se não há erros

4. Push para sua branch:
   ```bash
   git push origin feature/nome-da-feature
   ```

5. Abra um Pull Request com:
   - Título claro
   - Descrição das mudanças
   - Referência a issues relacionadas
   - Screenshots se aplicável

### Diretrizes Específicas

#### Interface (CustomTkinter)
- Mantenha consistência visual
- Use cores do tema padrão
- Teste em diferentes resoluções
- Garanta acessibilidade

#### Comunicação Serial
- Teste com diferentes balanças
- Implemente tratamento de erros robusto
- Documente protocolos suportados

#### Rede TCP/IP
- Valide dados recebidos
- Implemente timeouts apropriados
- Teste conectividade em diferentes cenários

#### Impressão
- Teste com diferentes tipos de impressora
- Mantenha compatibilidade com formatos existentes
- Documente novos formatos suportados

### Testes

Antes de submeter um PR, teste:

1. **Funcionalidade Básica**
   - Sistema inicia sem erros
   - Interface carrega corretamente
   - Configurações são salvas

2. **Comunicação Serial**
   - Conexão com porta serial
   - Recebimento de dados
   - Processamento de tickets

3. **Rede**
   - Conexão TCP/IP
   - Envio/recebimento de dados
   - Reconexão automática

4. **Impressão**
   - Detecção de impressoras
   - Formatação correta
   - Impressão automática

### Documentação

- Atualize README.md se necessário
- Adicione comentários no código
- Documente novas funcionalidades
- Atualize CHANGELOG.md

### Código de Conduta

- Seja respeitoso e profissional
- Aceite feedback construtivo
- Foque no que é melhor para o projeto
- Ajude outros contribuidores

### Dúvidas?

Se tiver dúvidas sobre como contribuir:

- Abra uma issue com a tag "question"
- Entre em contato via email
- Participe das discussões do projeto

Obrigado por contribuir! 🚀