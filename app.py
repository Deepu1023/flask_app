from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# User Table Model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    phone = db.Column(db.String(20))
    address = db.Column(db.String(200))
    age = db.Column(db.Integer)
    nationality = db.Column(db.String(50))

with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        # Create new record
        new_user = User(
            first_name=request.form['fname'],
            last_name=request.form['lname'],
            phone=request.form['phone'],
            address=request.form['address'],
            age=request.form['age'],
            nationality=request.form['nat']
        )
        db.session.add(new_user)
        db.session.commit()
        
        # This time, we re-render index.html but tell it 'success' is True
        return render_template('index.html', success=True)
    
    # Normal page load
    return render_template('index.html', success=False)

if __name__ == '__main__':
    app.run(debug=True)