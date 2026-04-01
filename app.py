from flask import Flask, request, redirect
import urllib.parse

app = Flask(__name__)

# Base URL finale a cui reindirizzare
DESTINATION_BASE = "https://earndrop.b-cdn.net/"

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    user_param = ""
    
    # 1. Pulisce eventuali slash finali
    if path:
        path = path.strip('/')
        
    # 2. Decodifica la stringa Base62 -> Numero di telefono
    try:
        if path and path.isalnum(): # Controlla che siano solo lettere e numeri
            alphabet = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
            num = 0
            for char in path:
                num = num * 62 + alphabet.index(char)
            # Ricostruiamo il numero come stringa e ci rimettiamo il '+'
            user_param = f"+{num}"
    except Exception:
        # Se fallisce (es. bot che fa richieste strane), ignoriamo
        pass
        
    # Se il parametro 'u' è presente nell'URL classico (?u=numero), usiamo quello (fallback)
    if not user_param:
        user_param = request.args.get('u', '')
        
    if user_param:
        # Se il numero ha spazi o + viene codificato per l'URL finale (%2B)
        safe_u = urllib.parse.quote(user_param)
        target_url = f"{DESTINATION_BASE}?u={safe_u}"
    else:
        # Se qualcuno apre il link senza niente, va alla home
        target_url = DESTINATION_BASE
        
    # Esegue il redirect temporaneo (302 Found)
    return redirect(target_url, code=302)

if __name__ == '__main__':
    # Bunny Containers ascoltano di default sulla porta 80 o 8080. Noi usiamo 8080
    app.run(host='0.0.0.0', port=8080)
