# 🔑 Python Password Generator

![Tests](https://github.com/seu-usuario/python-password-generator/actions/workflows/tests.yml/badge.svg)

Um simples e personalizável **gerador de senhas** escrito em Python.  
Este projeto foi criado como parte do meu portfólio, demonstrando boas práticas de organização, testes automatizados e uso de CI/CD com GitHub Actions.  

O usuário pode escolher:
- Comprimento da senha
- Se quer incluir letras maiúsculas, minúsculas, números e caracteres especiais
- Caracteres específicos que **não devem aparecer** na senha  

---

## 🚀 Como usar

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/python-password-generator.git
cd python-password-generator

### 2. Execute o programa
python src/app.py
```
### Exemplo de execução no terminal

=== Gerador de Senhas ===
Comprimento da senha (default 10): 16
Incluir letras maiúsculas? (y/n, default=y): y
Incluir letras minúsculas? (y/n, default=y): y
Incluir números? (y/n, default=y): y
Incluir caracteres especiais? (y/n, default=y): y
Caracteres a excluir (opcional): 0oO1Il

🔐 Sua senha gerada é:
aP$7gK!qZ@tXmR2v

### 3. Testes
Este projeto utiliza pytest para validar a lógica do gerador de senhas.
Foram implementados testes para:
- Validação de parâmetros inválidos
- Geração de senhas com comprimento correto
- Inclusão de dígitos e caracteres especiais
- Exclusão de caracteres proibidos
- Erro quando todas as opções são excluídas

### 4. Como rodar os testes

Instale as dependências: ```bash pip install -r requirements.txt ```

Execute os testes: ```bash python -m pytest -v ```

Exemplo de saída:
======================================== test session starts ======================
platform win32 -- Python 3.13.2, pytest-6.2.5, py-1.11.0, pluggy-1.5.0 -- 
...
collected 7 items

tests/test_generator.py::test_invalid_parameters PASSED            [ 14%] 
tests/test_generator.py::test_password_length PASSED               [ 28%] 
tests/test_generator.py::test_password_contains_digits PASSE       [ 42%] 
tests/test_generator.py::test_exclude_chars_digits PASSED          [ 57%] 
tests/test_generator.py::test_password_contains_specials PASSED    [ 71%] 
tests/test_generator.py::test_exclude_specific_chars PASSED        [ 85%]
tests/test_generator.py::test_exclude_all_chars PASSED             [100%] 

========================================= 7 passed in 0.09s =======================

### 5. Estrutura do projeto

python-password-generator/
│── src/
│   ├── app.py          # Ponto de entrada principal (interface de terminal)
│   ├── generator.py    # Função responsável por gerar senhas
│
│── tests/
│   ├── test_generator.py   # Testes automatizados com pytest
│
│── .github/
│   ├── workflows/
│       └── tests.yml   # Workflow do GitHub Actions para rodar os testes automaticamente
│
│── README.md           # Documentação do projeto
│── requirements.txt    # Dependências do projeto
│── LICENSE             # Licença MIT
│── .gitignore          # Arquivos a serem ignorados pelo Git


### 6. ⚙️ Requisitos

Python 3.8+
pytest

### 7. Para rodar os testes

Instalar dependências: ```bash pip install -r requirements.txt ```

### 8. 🤖 Integração Contínua (CI)

Este projeto já está configurado com GitHub Actions.
Sempre que houver um push ou pull request para a branch main, os testes são executados automaticamente.

Arquivo: .github/workflows/tests.yml

Licença
