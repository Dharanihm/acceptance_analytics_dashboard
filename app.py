from flask import Flask, render_template, request, jsonify
import sqlite3
import hashlib
from datetime import datetime

app = Flask(__name__)


DATABASE = "database.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():

    conn = get_db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS offers(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        candidate TEXT,

        role TEXT,

        status TEXT,

        offered_date TEXT,

        signed_date TEXT,

        signature_hash TEXT

    )
    """)

    conn.commit()

    conn.close()



@app.route("/")
def dashboard():

    conn=get_db()

    data = conn.execute(
        "SELECT * FROM offers"
    ).fetchall()


    total=len(data)

    accepted=len(
        [x for x in data if x["status"]=="Accepted"]
    )

    pending=len(
        [x for x in data if x["status"]=="Pending"]
    )

    rejected=len(
        [x for x in data if x["status"]=="Rejected"]
    )


    acceptance_rate=0

    if total:
        acceptance_rate=round(
            accepted/total*100,2
        )


    return render_template(
        "dashboard.html",
        total=total,
        accepted=accepted,
        pending=pending,
        rejected=rejected,
        rate=acceptance_rate,
        offers=data
    )





@app.route("/add_offer",methods=["POST"])
def add_offer():

    candidate=request.form["candidate"]
    role=request.form["role"]


    status=request.form["status"]


    offered=datetime.now().strftime(
        "%Y-%m-%d"
    )


    signed=None


    if status=="Accepted":

        signed=datetime.now().strftime(
            "%Y-%m-%d"
        )


    raw = candidate + role + offered

    signature = hashlib.sha256(
        raw.encode()
    ).hexdigest()



    conn=get_db()

    conn.execute(
    """
    INSERT INTO offers
    VALUES(NULL,?,?,?,?,?,?)
    """,
    (
        candidate,
        role,
        status,
        offered,
        signed,
        signature
    ))

    conn.commit()

    conn.close()


    return "Offer Added Successfully"





@app.route("/verify/<int:id>")
def verify(id):

    conn=get_db()

    offer=conn.execute(
        "SELECT * FROM offers WHERE id=?",
        (id,)
    ).fetchone()


    raw = (
        offer["candidate"]
        +
        offer["role"]
        +
        offer["offered_date"]
    )


    new_hash=hashlib.sha256(
        raw.encode()
    ).hexdigest()


    result = (
        new_hash==offer["signature_hash"]
    )


    return jsonify({

        "candidate":
        offer["candidate"],

        "authentic":
        result,

        "stored_hash":
        offer["signature_hash"],

        "verification_hash":
        new_hash

    })





if __name__=="__main__":

    create_tables()

    app.run(
        host="0.0.0.0",
        port=5000
    ) 