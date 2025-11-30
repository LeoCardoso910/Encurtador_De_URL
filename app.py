import string
import random
from flask import Flask, request, redirect, render_template

app = Flask(__name__)

# =====> Estrutura de Armazenamento em Memória
url_map = {}

#Gera código curto
def gerar_codigo_curto(tamanho=6):
    
    """
    Gera uma string aleatoria de 6 caracteres para ser o codigo da url
    """
    
    caracteres = string.ascii_letters + string.digits
    
    while True:
        codigo = ''.join(random.choice(caracteres) for _ in range(tamanho))
        if codigo not in url_map:
            return codigo
        
#Verifica o protocolo de validação
def validar_url(url):
    """
    Uma validação para garantir que a url parece um url
    """
    return url.startswith('http://') or url.startswith('https://')


#=======> Rotas do Flask


#Renderiza o Index
@app.route('/', methods=['GET'])
def index():
    """
    Exibe o formulario para a submissão da URL
    """
    return render_template('index.html')


#Encurta a URL
@app.route('/encurtar', methods=['POST'])
def encurtar():
    """
    Gera o codigo, armazena e exibe a URL curta.
    """
    url_longa = request.form.get('url_longa')
    
    if not url_longa:
        return 'Erro: URL invalida.', 400
    if not validar_url(url_longa):
        return 'Erro: URL invalida', 400
    
    codigo_curto = gerar_codigo_curto()
    url_map[codigo_curto] = url_longa
    
    url_curta = request.host_url + codigo_curto
    
    return f'''
        <h1> URL Encurtada! </h1>
        <p> URL Longa: {url_longa}<p>
        <p> URL Curta:<a href="{url_curta}">{url_curta}</a></p>
        <p><a href="/">Encurtar outra</a></p>
    '''
    


#Redireciona para o local da URL encurtadar
@app.route('/<codigo_curto>')
def redirecionar(codigo_curto):
    """
    Rota de Redirecionamento HTTP
    """
    url_longa = url_map.get(codigo_curto)
    # **A Implementação Chave do Redirecionamento HTTP**
    # Usa o status 302 (Found) para indicar que o recurso foi temporariamente movido.
    # O 301 (Moved Permanently) também é comum, mas o 302 é mais seguro para encurtadores.
    if url_longa:
        return redirect(url_longa, code=302)
    else:
        return 'URL não encontrada.', 404

#executar a aplicação

if __name__ == '__main__':
    app.run(debug=True)
