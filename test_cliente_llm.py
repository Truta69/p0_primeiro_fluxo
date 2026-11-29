import os
from cliente_llm import analisar_texto
import unittest

class TestClienteLLM(unittest.TestCase):
    #testa se a função analisar_texto retorna um erro quando a chave da API não está definida
    def test_erro_sem_chave_api(self):
        os.environ["LLM_API_KEY"] = ""
        resultado = analisar_texto("Teste de mensagem")
        self.assertIn("erro", resultado)
    
        #testa se a função analisar_texto retorna um erro quando a URL da API não está definida
    def test_erro_sem_url(self):
        os.environ["LLM_API_URL"] = ""
        resultado = analisar_texto("Teste de mensagem")
        self.assertIn("erro", resultado)

    def test_erro_url_invalida(self):
        os.environ["LLM_API_URL"] = "Invalida_url"
        resultado = analisar_texto("Teste de mensagem")
        self.assertIn("erro", resultado)
     
     #ele cria um arquivo __name__ = "__main__"
     #entao ele ve se o arquivo e o main, ai ele executa o teste
     #isso porque nao vou execitar o app todo, mas so o teste
     # bloco fora da classe que verifica se o arquivo está sendo executado diretamente   
if __name__ == "__main__":
                unittest.main()
        