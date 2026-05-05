from flask import Flask
from flask import url_for, redirect, request, render_template, jsonify, session

app = Flask(__name__)

from models import Potato
grid = [[None for n in range(4)] for n in range(4)] #4x4 grid
inventory = {
    "seeds" : [
     Potato(),Potato(),Potato()
    ]
}
def show_plant(i) -> None:
    return(f'''{i.species} {i.name}
        genome:
{i.genome.get_alleles(i.known_alleles)}
        days alive {i.days_alive}

        nitrogen {i.nitrogen}\tphosphorus {i.phosphorus}\tpotassium {i.potassium}\twater {i.water_level}
        health: {i.health}%
        ''')

@app.post("/get_inventory")
def show():
    t = []
    for x in inventory["seeds"]:
         t.append(x.get_json())
    return jsonify(t)

@app.get("/")
def start():
    return  render_template("point.html")


if __name__ == "__main__":
	app.run(debug=True)
    