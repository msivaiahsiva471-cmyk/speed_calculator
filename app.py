from flask import Flask, render_template, request
from database import get_connection

app = Flask(__name__)


@app.route("/")
def home():
    return render_template(
        "index.html",
        speed=None,
        error=None
    )


@app.route("/calculate", methods=["POST"])
def calculate():

    try:
        distance = float(request.form["distance"])
        time = float(request.form["time"])

        if distance < 0 or time <= 0:
            raise ValueError(
                "Distance must be non-negative and time must be positive."
            )

        # Calculate speed on the server
        speed = distance / time

        # Connect to MySQL
        db = get_connection()
        cursor = db.cursor()

        # Save result in database
        sql = """
        INSERT INTO speed_records
        (distance, time, speed)
        VALUES (%s, %s, %s)
        """

        cursor.execute(sql, (distance, time, speed))

        db.commit()

        cursor.close()
        db.close()

        return render_template(
            "index.html",
            speed=round(speed, 2),
            error=None
        )

    except ValueError as e:
        return render_template(
            "index.html",
            speed=None,
            error=str(e)
        )

    except Exception as e:
        return render_template(
            "index.html",
            speed=None,
            error="Error: " + str(e)
        )


if __name__ == "__main__":
    app.run(debug=True)