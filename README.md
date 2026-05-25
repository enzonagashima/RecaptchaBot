# Automação de Interação com reCAPTCHA Demo utilizando Selenium

Projeto simples desenvolvido em Python utilizando Selenium WebDriver para automatizar a abertura de uma página de demonstração do reCAPTCHA v2 e realizar a interação com o elemento na interface.

Este projeto possui finalidade educacional para demonstrar conceitos de automação web, localização de elementos e sincronização de carregamento de páginas.

---

## Objetivo

Demonstrar o uso do Selenium para:

- Inicializar um navegador automatizado
- Navegar para uma página web
- Aguardar carregamento de elementos dinamicamente
- Localizar componentes HTML
- Realizar interações automatizadas

---

## Tecnologias utilizadas

- Python 3
- Selenium
- ChromeDriver
- Google Chrome

---

## Estrutura do projeto

```bash
automacao-recaptcha/
│
├── app.py
└── requirements.txt
```

---

## Funcionamento

A aplicação executa o seguinte fluxo:

1. Inicializa o navegador Google Chrome.
2. Acessa a página de demonstração do reCAPTCHA v2.
3. Aguarda o carregamento do elemento utilizando espera explícita.
4. Localiza o componente reCAPTCHA pelo atributo `ID`.
5. Realiza a interação automática no elemento.

Fluxo representado:

```text
Inicialização navegador
        ↓
Acesso à página
        ↓
Espera carregamento
        ↓
Busca elemento HTML
        ↓
Interação automática
```

---

## Código principal

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()

driver.get("https://2captcha.com/pt/demo/recaptcha-v2")

recaptcha = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "g-recaptcha"))
)

recaptcha.click()
```

---

## Bibliotecas utilizadas

### Selenium

Utilizado para automação e controle do navegador.

Instalação:

```bash
pip install selenium
```

---

## Como executar o projeto

### Pré-requisitos

Instale:

- Python 3
- Google Chrome
- ChromeDriver compatível com sua versão do navegador

---

### Clonar repositório

```bash
git clone https://github.com/seu-usuario/automacao-recaptcha.git
```

Entre na pasta:

```bash
cd automacao-recaptcha
```

---

### Instalar dependências

```bash
pip install -r requirements.txt
```

ou

```bash
pip install selenium
```

---

### Executar aplicação

```bash
python app.py
```

---

## Conceitos aplicados

✔ Automação Web

✔ Selenium WebDriver

✔ Espera explícita (Explicit Wait)

✔ Manipulação de elementos HTML

✔ Interação com navegador

✔ Sincronização de carregamento de página

---

## Melhorias futuras

- Adicionar tratamento de exceções
- Implementar logs de execução
- Utilizar Page Object Model (POM)
- Adicionar suporte para execução headless
- Implementar configuração via variáveis de ambiente
- Criar testes automatizados

---

## Observações

Este projeto utiliza uma página pública de demonstração do reCAPTCHA exclusivamente para fins de estudo e aprendizado em automação web.

---

## Autor

Sodré Miranda Lopes Moreira
