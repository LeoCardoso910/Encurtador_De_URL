# 🔗 Encurtador de URL Simples com Flask

Este é um projeto minimalista de um Encurtador de URL construído usando o _framework_ leve **Flask**. O foco está na simplicidade, na implementação de rotas e no uso correto do **redirecionamento HTTP (Status 302)**.

O mapeamento da URL curta para a URL longa é feito através de um **dicionário Python em memória**, o que o torna ideal para fins de aprendizado e teste.

## ⚠️ Aviso Importante (Armazenamento Temporário)

Como o mapeamento é armazenado em um dicionário em memória (`url_map`), **todos os códigos encurtados serão perdidos** se o servidor Flask for parado e reiniciado. Para produção, é recomendado o uso de um banco de dados persistente (como Redis, PostgreSQL ou SQLite).

## ✨ Funcionalidades

- **Encurtamento:** Recebe uma URL longa e gera um código curto único.
- **Redirecionamento:** Redireciona o utilizador da URL curta para a URL longa original usando o código de _status_ HTTP `302 Found`.
- **Geração de Código:** Usa caracteres alfanuméricos (`A-Z, a-z, 0-9`) para gerar códigos curtos e verifica a unicidade.

## 🚀 Configuração e Execução

Siga os passos abaixo para configurar e executar a aplicação na sua máquina local.

Certifique-se de ter o **Python 3.x** e o `pip` (gerenciador de pacotes) instalados.
