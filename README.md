# RecaptchaBot — automação web com Selenium

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4-43B02A?logo=selenium&logoColor=white)

Script de estudo em Python que abre a página **pública de demonstração** do reCAPTCHA v2, espera o widget carregar e clica no checkbox.

O objetivo é praticar os pontos que mais quebram automações web:

- **Esperas explícitas** (`WebDriverWait`) em vez de `sleep`
- **Troca de contexto para iframes**, já que o checkbox do reCAPTCHA vive dentro de um
- **Tratamento de timeout** e fechamento correto do navegador
- Execução **headless** para rodar em servidor/CI

> O projeto não resolve nem burla o desafio de imagens do reCAPTCHA. Ele só interage com o checkbox numa página feita para testes.

## Fluxo

```text
Abre o Chrome → acessa a demo → espera o iframe → entra no iframe
→ espera o checkbox ficar clicável → clica → fecha o navegador
```

## Como rodar

Pré-requisitos: Python 3.10+ e Google Chrome. O ChromeDriver é baixado automaticamente pelo Selenium Manager.

```bash
git clone https://github.com/enzonagashima/RecaptchaBot.git
cd RecaptchaBot
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python app.py              # abre a janela do Chrome
python app.py --headless   # sem janela
```

## Próximos passos

- Page Object Model para separar seletores do fluxo
- Logs estruturados
- Teste automatizado com `pytest`

---

Feito por [Enzo Hideki](https://github.com/enzonagashima).
