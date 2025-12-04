from flask import Blueprint, render_template, request, session, redirect, flash
from models import insert_data
from datetime import datetime

upload_bp = Blueprint('upload', __name__, url_prefix='/')

@upload_bp.route('/upload', methods=['GET','POST'])
def upload_page():
    if 'user_id' not in session:
        return redirect('/login')
    if request.method == 'POST':
        try:
            steps = int(request.form.get('steps', '0'))
            hr = float(request.form.get('heart_rate', '0'))
            sleep = float(request.form.get('sleep_hours', '0'))
        except ValueError:
            flash("Invalid numeric values")
            return redirect('/upload')
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        insert_data(session['user_id'], steps, hr, sleep, date)
        flash("Uploaded")
        return redirect('/dashboard')
    return render_template('upload.html')
