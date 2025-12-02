from selenium import webdriver
import time 

navegador = webdriver.Chrome()
navegador.maximize_window()

navegador.get("https://www.crunchyroll.com/pt-br")
time.sleep(2)

título = navegador.title

if "Instagram" in título: 
    print("Teste aprovado: título correto")
else: 
    print("Teste reprovado: titulo incorreto")
time.sleep(2)
navegador.quit()