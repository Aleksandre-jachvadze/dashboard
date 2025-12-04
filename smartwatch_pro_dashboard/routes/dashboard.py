from flask import Blueprint, render_template, session, redirect, request, flash
from models import fetch_user_data, fetch_alerts, mark_alert_seen
from utils.summary import calculate_summary_from_rows

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/')

@dashboard_bp.route('/dashboard')
def show_dashboard():
    if 'user_id' not in session:
        return redirect('/login')
    user_id = session['user_id']
    # optional ?limit=N to show recent N records on chart
    limit = request.args.get('limit', None)
    limit = int(limit) if limit and limit.isdigit() else None
    rows = fetch_user_data(user_id, limit=limit)
    summary = calculate_summary_from_rows(rows)
    alerts = fetch_alerts(user_id, only_unseen=False)
    return render_template('dashboard.html', data=rows, summary=summary, alerts=alerts)

@dashboard_bp.route('/alerts/seen/<int:alert_id>', methods=['POST'])
def mark_seen(alert_id):
    if 'user_id' not in session:
        return redirect('/login')
    try:
        mark_alert_seen(alert_id)
    except Exception:
        flash("Error marking alert")
    return redirect('/dashboard')
