
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        result = analyze_user(request.form)
        return render_template("recommendations.html", result=result)
    return render_template("register.html")


def analyze_user(data):
    sex = data["sex"]
    age = int(data["age"])
    weight = float(data["weight"])
    height = float(data["height"])
    target_weight = float(data["target_weight"])

    # ---- IMC ----
    bmi = round(weight / (height ** 2), 2)

    if bmi < 18.5:
        bmi_status = "Bajo peso"
        diet_general = "Aumentar consumo de calorías saludables."
    elif bmi <= 24.9:
        bmi_status = "Peso normal"
        diet_general = "Mantener una alimentación balanceada."
    elif bmi <= 29.9:
        bmi_status = "Sobrepeso"
        diet_general = "Reducir grasas y azúcares, aumentar vegetales."
    else:
        bmi_status = "Obesidad"
        diet_general = "Plan alimenticio controlado y balanceado."

    min_weight = round(18.5 * (height ** 2), 1)
    max_weight = round(24.9 * (height ** 2), 1)

    exercise_general = "Realizar al menos 150 minutos de actividad física moderada por semana."

    # ---- Medidas corporales ----
    measures = {
        "Bíceps": float(data["biceps"]),
        "Muslo": float(data["thigh"]),
        "Pecho": float(data["chest"]),
        "Cintura": float(data["waist"]),
        "Cadera / Glúteo": float(data["hip"]),
        "Pantorrilla": float(data["calf"])
    }

    reference = {
        "male": {
            "Bíceps": (32, 38),
            "Muslo": (50, 58),
            "Pecho": (95, 105),
            "Cintura": (70, 94),
            "Cadera / Glúteo": (96, 104),
            "Pantorrilla": (34, 40)
        },
        "female": {
            "Bíceps": (27, 33),
            "Muslo": (48, 56),
            "Pecho": (85, 95),
            "Cintura": (60, 80),
            "Cadera / Glúteo": (100, 110),
            "Pantorrilla": (32, 38)
        }
    }

    body_analysis = {}

    for part, value in measures.items():
        min_ref, max_ref = reference[sex][part]

        if value < min_ref:
            estado = "Por debajo del rango saludable"
            recomendacion = "Entrenamiento de fuerza y adecuada ingesta proteica."
        elif value > max_ref:
            estado = "Por encima del rango saludable"
            recomendacion = "Ejercicio cardiovascular y control nutricional."
        else:
            estado = "Dentro del rango saludable"
            recomendacion = "Mantener hábitos saludables."

        body_analysis[part] = {
            "valor": value,
            "rango": f"{min_ref} – {max_ref} cm",
            "estado": estado,
            "recomendacion": recomendacion
        }

    # ---- Seguimiento de meta ----
    diff = round(weight - target_weight, 1)
    if diff > 0:
        goal_msg = f"Faltan {diff} kg para alcanzar tu peso objetivo."
    elif diff < 0:
        goal_msg = "Has superado tu peso objetivo."
    else:
        goal_msg = "Has alcanzado exactamente tu peso objetivo."

    return {
        "imc": bmi,
        "estado_imc": bmi_status,
        "peso_ideal": (min_weight, max_weight),
        "dieta": diet_general,
        "ejercicio": exercise_general,
        "meta": goal_msg,
        "medidas": body_analysis
    }


if __name__ == "__main__":
    app.run(debug=True)




