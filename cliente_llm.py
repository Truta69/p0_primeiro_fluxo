import logging
import os
import requests
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env para o sistema
load_dotenv()

# Cria o registrador de logs deste arquivo
logger = logging.getLogger(__name__)


def carregar_configuracoes():
    # Lê a URL, a chave e os parâmetros do arquivo .env (com valores padrão caso faltem)
    url = os.getenv("LLM_API_URL", "").strip()
    chave = os.getenv("LLM_API_KEY", "").strip()
    temperatura = float(os.getenv("LLM_TEMPERATURE", "0.2").strip() or 0.2)
    max_tokens = int(os.getenv("LLM_MAX_OUTPUT_TOKENS", "500").strip() or 500)
    return url, chave, temperatura, max_tokens


def analisar_texto(texto_usuario):
    url, chave, temperatura, max_tokens = carregar_configuracoes()

    # Valida se a URL e a chave foram configuradas antes de tentar conectar
    if not url or not url.startswith("http"):
        return "Erro: URL da API não encontrada ou inválida."
    if not chave:
        return "Erro: Chave da API não encontrada."

    headers = {"x-goog-api-key": chave}

    # Pede para a IA responder diretamente em texto organizado em português
    prompt = f"""
    Analise a mensagem abaixo para identificar possíveis golpes, fraudes ou fake news.
    Responda em português, de forma clara e direta, seguindo exatamente este formato:

    Classificação: (Golpe ou Fake News, Suspeito ou Seguro)
    Nível de Risco: (nota de 0 a 10)
    Sinais de Alerta: (liste os motivos ou escreva "Nenhum identificado")
    Explicação: (resumo curto do motivo)

    Mensagem: {texto_usuario}
    """

    # Monta o pacote de dados no padrão exigido pela API do Gemini
    dados = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": temperatura,
            "maxOutputTokens": max_tokens,
        },
    }

    logger.info("Enviando solicitação para a API LLM.")

    try:
        # Envia a requisição via POST com limite de 10 segundos de espera
        resposta = requests.post(url, headers=headers, json=dados, timeout=10)

        if resposta.status_code in [400, 401, 403]:
            logger.error("Erro de autenticação/permissão (código %s).", resposta.status_code)
            return f"Erro: Credencial inválida ou sem permissão (código {resposta.status_code})."

        if resposta.status_code == 503:
            logger.error("Serviço indisponível (código 503).")
            return "Erro: Serviço indisponível no momento. Tente novamente mais tarde."

        # Extrai o texto gerado pela IA de dentro da resposta padrão da API do Google
        resposta_api = resposta.json()
        if "candidates" in resposta_api:
            texto_ia = resposta_api["candidates"][0]["content"]["parts"][0]["text"].strip()
            if not texto_ia:
                logger.warning("A resposta da API veio vazia.")
                return "Erro: A resposta da API está vazia."

            logger.info("Resposta da API recebida com sucesso.")
            return texto_ia

        logger.warning("Resposta da API sem o campo 'candidates'.")
        return f"Erro: Resposta inesperada do servidor: {resposta_api}"

    except requests.exceptions.Timeout:
        logger.error("Tempo limite excedido ao aguardar a API.")
        return "Erro: Tempo de resposta excedido. Tente novamente mais tarde."

    except Exception as e:
        logger.error("Falha na comunicação com a API: %s", type(e).__name__)
        return f"Erro: Falha na comunicação com a API ({e})."