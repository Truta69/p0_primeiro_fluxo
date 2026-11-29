Verificador de texto com possibilidades de ser fake news.
Este aplicativo, feito em Python, recebe um texto pelo terminal e verifica indícios de que possa se tratar de um texto fake.

Tecnologias:
Python 3.14
Bibliotecas:
requests: para comunicação http com a ferramenta de ia.
python-dotenv: que cuida das variaveis do arquivo .env.
unittest e logging: para testar e registro de log(nativas do python).

Estrutura do projeto:
leitor.py: 
Arquivo principal do projeto que interage com o usuário. Primeiro, recebe o texto para ser verificado e, depois, retorna uma análise indicando se esse texto apresenta sinais de fake ou não. Também faz a validação do texto e da resposta.
cliente_llm.py: Aqui é onde ocorre a comunicação efetiva com a API e onde ocorrem os tratamentos de erros e registros de logs.
test_cliente_llm.py: Arquivo de testes para dar segurança sem chamar a API.
O requirements.txt é o lugar onde as bibliotecas do projeto ficam. O .env.example é o arquivo como modelo do que precisa, as chaves e a url.Ou seja é so para comunicar os nomes dos parametros necessários, mas os valores reais ficam no arquivo .env, onde cada um deve colocar oa valores reais para executar o app.
execucao.log: arquivo gerado pelo propio codigo python(loggin) durante a execucao para regitrar as etapas da execução, sem salvar nenhuma informação sensível.

Para executar:
Faça o clone do repositório do GitHub, [https://github.com/Truta69/p0_primeiro_fluxo](https://github.com/Truta69/p0_primeiro_fluxo). Depois, na pasta salva (atenção para abrir na mesma pasta), abra-a pelo Git Bash (ou terminal do VS Code), ou ainda tem cmd(windows).
1)criar ambiente virtual
python -m venv venv
source venv/Scripts/activate
2)python -m venv venv
.\venv\Scripts\Activate.ps1
3)instalar bibliotecas
pip install -r requirements.txt
4)criar arquivo .env
cp .env.example .env
depois precisa colocar sua chave e a url da api no .env
5)executar
python leitor.py
6)para executar testes locais
python -m unittest -v

Limitações
1)A execução so ocorre pelo terminal, sem interface gráfica.
2)Depende de internet e do serviço de conexão com a LLM.
3)A execução so testa um texto de cada vez.
