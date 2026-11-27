from playwright.sync_api import sync_playwright
import pandas as pd

lista = []

with sync_playwright() as p:
    navegador = p.chromium.launch(headless=True)
    pagina = navegador.new_page()
    pagina.goto("https://www.qapractice.com/register")

    pagina.wait_for_load_state("domcontentloaded")

    email = pagina.get_by_placeholder("Enter your email")
    senha = pagina.get_by_placeholder("Create a password")
    confirma_senha = pagina.get_by_placeholder("Confirm your password")

    email.fill("Aleatorio@gmail.com")
    senha.fill("SenhaAleatorio12@gmail.com")
    confirma_senha.fill("SenhaAleatorio12@gmail.com")

    bnt_submit = pagina.locator("#register-submit")
    bnt_submit.wait_for(state="visible")

    extrair_email = email.input_value()

    bnt_submit.click()

    lista.append({
        "email":extrair_email
    })

    input("clique enter para encerrar")
    navegador.close()

df = pd.DataFrame(lista)
df.to_excel("output/planilha.xlsx", index=False)
