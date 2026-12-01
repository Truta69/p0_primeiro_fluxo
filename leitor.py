import logging
from cliente_llm import analisar_texto

# Configura a gravação de logs no arquivo execucao.log
logging.basicConfig(
    filename="execucao.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    encoding="utf-8",
)

logger = logging.getLogger(__name__)
logger.info("Aplicação iniciada.")

conteudo = input("Digite o texto para verificação:\n").strip()

if not conteudo:
    logger.warning("Sem texto para análise: fim da execução.")
    print("Nenhum texto informado para análise.")
else:
    logger.info("Texto recebido (%d caracteres). Iniciando análise.", len(conteudo))
    analise = analisar_texto(conteudo)

    print("\n--- Análise da IA ---")

    # Se o texto começar com "Erro:", registra como falha; senão, exibe o resultado direto
    if analise.startswith("Erro:"):
        logger.error("Falha na análise: %s", analise)
        print(analise)
    else:
        logger.info("Análise concluída com sucesso.")
        print(analise)