from flask import Flask, render_template, request
import os, re
from topsis import topsis
import smtplib
from email.message import EmailMessage

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
RESULT_FOLDER = "results"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

def send_email(receiver, file_path):
    msg = EmailMessage()
    msg['Subject'] = 'TOPSIS Result'
    msg['From'] = 'your_email@gmail.com'
    msg['To'] = receiver
    msg.set_content('Please find the attached TOPSIS result file.')

    with open(file_path, 'rb') as f:
        msg.add_attachment(f.read(), maintype='application',
                           subtype='octet-stream', filename='result.csv')

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login('your_email@gmail.com', 'your_app_password')
        smtp.send_message(msg)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files['file']
        weights = request.form['weights']
        impacts = request.form['impacts']
        email = request.form['email']

        # Email validation
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            return "Invalid Email Format"

        weights = list(map(float, weights.split(',')))
        impacts = impacts.split(',')

        if len(weights) != len(impacts):
            return "Weights and impacts count must be equal"

        if not all(i in ['+', '-'] for i in impacts):
            return "Impacts must be + or - only"

        input_path = os.path.join(UPLOAD_FOLDER, file.filename)
        output_path = os.path.join(RESULT_FOLDER, "result.csv")

        file.save(input_path)
        topsis(input_path, weights, impacts, output_path)
        send_email(email, output_path)

        return "Result sent successfully to your email!"

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
