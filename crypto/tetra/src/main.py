from flask import Flask, request, render_template
from Crypto.Util.number import bytes_to_long, long_to_bytes
from secrets import tetra, flag
from asgiref.wsgi import WsgiToAsgi

app = Flask(__name__)
asgi_app = WsgiToAsgi(app)

n = 952894136693

async def hash(input: bytes) -> str:
    g = bytes_to_long(input)
    # prevent unintended
    if g == 0:
        return ""
    a = ((g + 1) << 3) + (g % 11)

    val = await tetra(a, 3)

    # timeout computing tetration
    if val < 0:
        return ""

    return long_to_bytes(val % n, 5).hex()

@app.route("/", methods=['GET', 'POST'])
async def index():
    result = None
    if request.method == 'POST':
        if 'is_hex' in request.form and request.form['is_hex']:
            try:
                entry1 = bytes.fromhex(request.form['entry1'])
                entry2 = bytes.fromhex(request.form['entry2'])
            except Exception:
                result = "Invalid hex input"
                return render_template('index.html', result=result)
        else:
            entry1 = request.form['entry1'].encode()
            entry2 = request.form['entry2'].encode()

        entry1 = entry1.lstrip(b'\x00')
        entry2 = entry2.lstrip(b'\x00')

        if len(entry1) > 100 or len(entry2) > 100:
            result = "Trying to slow server down :(" # ):
            return render_template('index.html', result=result)
        elif entry1 == entry2:
            result = "Try again. With effort, maybe."
            return render_template('index.html', result=result)

        h1 = await hash(entry1)
        h2 = await hash(entry2)
        if h1 == '' or h2 == '':
            result = "Timeout"
        elif h1 == h2:
            result = f"Success! Your flag is: {flag}"
        else:
            result = "That wasn't a collision!"

    return render_template('index.html', result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
