import os
import unittest
from cliente_llm import analisar_texto


class TestClienteLLM(unittest.TestCase):
    # testa se a função analisar_texto retorna erro quando a chave da API está vazia
    def test_erro_sem_chave_api(self):
        os.environ["LLM_API_URL"] = "https://exemplo.com/api"
        os.environ["LLM_API_KEY"] = ""
        resultado = analisar_texto("Teste de mensagem")
        self.assertIn("Erro:", resultado)

    # testa se a função analisar_texto retorna erro quando a URL da API está vazia
    def test_erro_sem_url(self):
        os.environ["LLM_API_URL"] = ""
        os.environ["LLM_API_KEY"] = "chave_falsa"
        resultado = analisar_texto("Teste de mensagem")
        self.assertIn("Erro:", resultado)

    # testa se a função analisar_texto retorna erro quando a URL não começa com http
    def test_erro_url_invalida(self):
        os.environ["LLM_API_URL"] = "Invalida_url"
        os.environ["LLM_API_KEY"] = "chave_falsa"
        resultado = analisar_texto("Teste de mensagem")
        self.assertIn("Erro:", resultado)


# bloco fora da classe que verifica se o arquivo está sendo executado diretamente
# executa apenas os testes unitários sem precisar rodar o leitor.py
if __name__ == "__main__":
    unittest.main()