from flask import Flask, render_template, request, redirect

app = Flask(__name__)

igre = {
    1: {
        "ime": "RimWorld",
        "platforma": "PC",
        "developer": "Ludeon Studios",
        "ure": "120",
        "ocena": "5",
        "tip": "singleplayer",
    }
}

PLATFORME = ["PC", "Console", "Handheld"]
TIPI_IGER = ["singleplayer", "multiplayer", "coop"]
OCENE = ["1", "2", "3", "4", "5"]

@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        nov_id = len(igre) + 1

        igre[nov_id] = {
            "ime": request.form["ime"],
            "platforma": request.form["platforma"],
            "developer": request.form["developer"],
            "ure": request.form["ure"],
            "ocena": request.form["ocena"],
            "tip": request.form["tip"],
        }

        return redirect("/")

    return render_template(
        "index.html",
        igre=igre,
        platforme=PLATFORME,
        tipi=TIPI_IGER,
        ocene=OCENE,
    )


if __name__ == "__main__":
    app.run(debug=True)
