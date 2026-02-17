from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)



class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer)
    gender = db.Column(db.String(10))
    contact = db.Column(db.String(15))

class Doctor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    specialization = db.Column(db.String(100))
    contact = db.Column(db.String(15))

class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'))
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctor.id'))
    date = db.Column(db.String(20))

    patient = db.relationship('Patient')
    doctor = db.relationship('Doctor')

with app.app_context():
    db.create_all()


@app.route('/')
def index():
    return render_template(
        "index.html",
        patient_count=Patient.query.count(),
        doctor_count=Doctor.query.count(),
        appointment_count=Appointment.query.count()
    )


@app.route('/patients')
def patients_redirect():
    return redirect(url_for('add_patient'))

@app.route('/doctors')
def doctors_redirect():
    return redirect(url_for('add_doctor'))

# -------- ADD PATIENT --------
@app.route('/add_patient', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        p = Patient(
            name=request.form['name'],
            age=request.form['age'],
            gender=request.form['gender'],
            contact=request.form['contact']
        )
        db.session.add(p)
        db.session.commit()
        return redirect(url_for('add_patient'))
    return render_template('add_patient.html')


@app.route('/add_doctor', methods=['GET', 'POST'])
def add_doctor():
    if request.method == 'POST':
        d = Doctor(
            name=request.form['name'],
            specialization=request.form['specialization'],
            contact=request.form['contact']
        )
        db.session.add(d)
        db.session.commit()
        return redirect(url_for('add_doctor'))
    return render_template('add_doctor.html')

@app.route('/appointments')
def appointments():
    return render_template(
        'appointments.html',
        appointments=Appointment.query.all()
    )

@app.route('/add_appointment', methods=['GET', 'POST'])
def add_appointment():
    if request.method == 'POST':
        a = Appointment(
            patient_id=request.form['patient_id'],
            doctor_id=request.form['doctor_id'],
            date=request.form['date']
        )
        db.session.add(a)
        db.session.commit()
        return redirect(url_for('appointments'))

    return render_template(
        'add_appointment.html',
        patients=Patient.query.all(),
        doctors=Doctor.query.all()
    )

if __name__ == '__main__':
    app.run(debug=True)
