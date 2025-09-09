from flask import Flask,render_template,jsonify # type: ignore

app = Flask(__name__)

JOBS = [
    {
        "id":1,
        'title':"Data Analyst",
        'location':"Bengaluru,India",
        'Salary':"Rs. 1,00,000"
    },
    {
        "id":2,
        'title':"Backend Engineer",
        'location':"Delhi,India",
        'Salary':"Rs. 15,00,000"
    },
    {
        "id":3,
        'title':"Frontend Engineer",
        'location':"Pune,India",
        # 'Salary':"Rs. 12,00,000"
    },
    {
        "id":4,
        'title':"UI/UX Designer",
        'location':"Remote",
        'Salary':"$50,000"
    }
]

@app.route("/")
def helloworld():
    return render_template('home.html',jobs=JOBS,company_name='Jovian')

@app.route("/api/jobs")
def list_jobs():
    return jsonify(JOBS)

if __name__=="__main__":
    app.run(host='0.0.0.0',debug = True)
