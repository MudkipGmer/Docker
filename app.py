from flask import Flask, request, render_template
import os
import platform
import getpass
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    ipadd = request.remote_addr
    sistema = platform.system()
    version = platform.uname()
    usuario = getpass.getuser()
    fecha_hora = datetime.now()
    ruta = os.getcwd()

    return render_template(
        'index.html',
        ip=ipadd,
        sistema=sistema,
        version=version,
        usuario=usuario,
        fecha_hora=fecha_hora,
        ruta=ruta
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

