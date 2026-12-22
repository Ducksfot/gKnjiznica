from flask import Flask, render_template, request, redirect

app = Flask(__name__)

igre = {
    1: {
        "ime": "RimWorld",
        "oznake": ["Colony Sim", "Base Building", "Survival", "Sandbox", "Story Generator"],
        "platforma": "PC",
        "developer": "Ludeon Studios",
        "ure": "120",
        "ocena": "5",
        "tip": "singleplayer",
    }
}

@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        oznake = []
        for oznaka in request.form["oznake"].split(","):
            oznaka = oznaka.strip()
            if oznaka != "":
                oznake.append(oznaka)

        nov_id = len(igre) + 1

        igre[nov_id] = {
            "ime": request.form["ime"],
            "oznake": oznake,
            "platforma": request.form["platforma"],
            "developer": request.form["developer"],
            "ure": request.form["ure"],
            "ocena": request.form["ocena"],
            "tip": request.form["tip"],
        }

        return redirect("/")

    return render_template("index.html", igre=igre)


if __name__ == "__main__":
    app.run(debug=True)
