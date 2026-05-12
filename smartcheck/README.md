# SmartCheck

## Descrição
SmartCheck é uma ferramenta de pré-triagem inteligente para atendimento de eSIM, desenvolvida como protótipo para redução do TMA (Tempo Médio de Atendimento) e qualificação prévia do atendimento.

## Funcionalidades
- Coleta de dados do cliente (número da linha, e-mail)
- Dados técnicos (IMEI, EID, modelo do aparelho)
- Seleção do tipo de solicitação
- Checklist de prontidão com validações automáticas
- Análise de prontidão do cliente com estimativas de tempo

## Como executar
1. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```
2. Execute o aplicativo:
   ```
   streamlit run app.py
   ```
3. Abra o navegador em `http://localhost:8501`

## Validações
- IMEI deve ter exatamente 15 dígitos numéricos
- EID deve ter pelo menos 20 caracteres
- Todos os campos obrigatórios devem ser preenchidos
- Pontuação baseada no checklist determina o status de prontidão

## Métricas
- TO atual estimado: 60%
- TO projetado com SmartCheck: 35%