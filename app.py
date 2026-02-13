from flask import Flask, render_template_string

app = Flask(__name__)

html_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Valentine 💘</title>
    <style>
        body {
            text-align: center;
            font-family: Arial, sans-serif;
            background-color: #ffe6f0;
            margin-top: 100px;
        }
        h1 { color: #d63384; }
        button {
            padding: 12px 25px;
            font-size: 18px;
            margin: 10px;
            border: none;
            border-radius: 10px;
            cursor: pointer;
        }
        #yes { background-color: #ff4d6d; color: white; }
        #no { background-color: #6c757d; color: white; position: absolute; }
    </style>
</head>
<body>

<h1>Will you be my Valentine? 💖</h1>

<button id="yes" onclick="sayYes()">Yes 💕</button>
<button id="no" onmouseover="moveButton()">No 😅</button>

<script>
function sayYes() {
    document.body.innerHTML = "<h1>Yayyyy!! 💘🥰<br>You just made my day ❤️<br> So dinner tomorrow? Sushi or Ramen or anything you want!</h1>";
}

function moveButton() {
    const button = document.getElementById('no');
    button.style.top = Math.random() * window.innerHeight + "px";
    button.style.left = Math.random() * window.innerWidth + "px";
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html_page)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
