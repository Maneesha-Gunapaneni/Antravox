import os
from flask import Flask, request, render_template, redirect, url_for
import psycopg2
from flask import session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import date

# ================= APP CONFIG =================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, "FRONTEND")

app = Flask(
    __name__,
    template_folder=os.path.join(FRONTEND_DIR, "TEMPLATES"),
    static_folder=os.path.join(FRONTEND_DIR, "STATIC")
)

app.secret_key = "antravox_secret_key"

# ================= ROUTES =================

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/index')
def index():
    return render_template('index.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/careers')
def careers():
    return render_template('careers.html')


# @app.route('/login')
# def login():
#     return render_template('login.html')

# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         email = request.form.get('email')
#         password = request.form.get('password')

#         try:
#             cursor = conn.cursor()

#             # 1️⃣ Fetch user
#             cursor.execute(
#                 "SELECT id, password_hash, account_status FROM users WHERE email = %s",
#                 (email,)
#             )
#             user = cursor.fetchone()

#             if not user:
#                 flash("User not found")
#                 return redirect(url_for('login'))

#             user_id, password_hash, account_status = user

#             # 2️⃣ Check password
#             if not check_password_hash(password_hash, password):
#                 flash("Invalid password")
#                 return redirect(url_for('login'))

#             # 3️⃣ Check subscription
#             cursor.execute(
#                 """
#                 SELECT payment_status, expiry_date
#                 FROM subscriptions
#                 WHERE user_id = %s
#                 """,
#                 (user_id,)
#             )
#             subscription = cursor.fetchone()

#             if not subscription:
#                 flash("Payment not completed")
#                 return redirect(url_for('login'))

#             payment_status, expiry_date = subscription

#             if payment_status != 'Active':
#                 flash("Payment not active")
#                 return redirect(url_for('login'))

#             if expiry_date < date.today():
#                 flash("Subscription expired")
#                 return redirect(url_for('login'))

#             # 4️⃣ Login success
#             session['user_id'] = user_id
#             return redirect(url_for('dashboard'))

#         except Exception as e:
#             return f"Database Error: {str(e)}"

#     return render_template('login.html')




@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')

        password_hash = generate_password_hash(password)

        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO users (name, email, password_hash)
            VALUES (%s, %s, %s)
            """,
            (name, email, password_hash)
        )
        conn.commit()
        cursor.close()

        flash("Registration successful. Please login.")
        return redirect(url_for('login'))

    return render_template('register.html')




@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, password_hash FROM users WHERE email = %s",
                (email,)
            )
            user = cursor.fetchone()

            if not user:
                flash("User not found")
                return render_template('login.html')

            if not check_password_hash(user[1], password):
                flash("Invalid password")
                return render_template('login.html')

            # ✅ LOGIN SUCCESS
            session['user_id'] = user[0]
            flash("Login successful!")
            return render_template('login.html')

        except Exception as e:
            return f"Database Error: {str(e)}"

    return render_template('login.html')





# @app.route('/dashboard')
# def dashboard():
#     if 'user_id' not in session:
#         return redirect(url_for('login'))

#     return render_template('dashboard.html')

# @app.route('/logout')
# def logout():
#     session.clear()
#     return redirect(url_for('login'))



@app.route('/apply')
def apply():
    role = request.args.get('role')
    return render_template('apply.html', role=role)


@app.route('/success')
def success():
    return render_template('success.html')


@app.route('/ivr')
def ivr():
    return render_template('products/ivr.html')


@app.route('/messaging')
def messaging():
    return render_template('products/messaging.html')


@app.route('/sip')
def sip():
    return render_template('products/sip.html')


@app.route('/voip')
def voip():
    return render_template('products/voip.html')


@app.route('/aiivr')
def ai_ivr():
    return render_template('products/AI-ivr.html')


@app.route('/aiagent')
def ai_agent():
    return render_template('products/AI-agent.html')


@app.route('/developer')
def developer():
    return render_template('careers/developer.html')


@app.route('/marketing')
def marketing():
    return render_template('careers/marketing.html')


@app.route('/internship')
def internship():
    return render_template('careers/internship.html')


# ================= DATABASE CONNECTION =================

try:
    conn = psycopg2.connect(
        host="localhost",
        database="client_login_and_access",
        user="postgres",
        password="Mansha@18",
        port="5432"
    )
    print(" Database connected successfully")
except Exception as e:
    print(" Database connection failed:", e)


# ================= FORM SUBMISSIONS =================

@app.route('/submit', methods=['POST'])
def submit():
    try:
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO applications
            (Student_Name, Student_Email, Student_Qualification, Student_Role,
             Student_Gender, Student_College_University, Student_Branch)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            request.form.get('Student_Name'),
            request.form.get('Student_Email'),
            request.form.get('Student_Qualification'),
            request.form.get('Student_Role'),
            request.form.get('Student_Gender'),
            request.form.get('Student_College_University'),
            request.form.get('Student_Branch')
        ))

        conn.commit()
        cursor.close()
        return redirect(url_for('success'))

    except Exception as e:
        conn.rollback()
        return f"Database Error: {str(e)}"


@app.route('/submit-contact', methods=['POST'])
def submit_contact():
    try:
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO contact_messages (full_name, email, service, message)
            VALUES (%s, %s, %s, %s)
        """, (
            request.form.get('full_name'),
            request.form.get('email'),
            request.form.get('service'),
            request.form.get('message')
        ))

        conn.commit()
        cursor.close()
        return render_template("success.html")

    except Exception as e:
        conn.rollback()
        return f"Database Error: {str(e)}"


# @app.route('/register', methods=['GET', 'POST'])
# def register():
#     if request.method == 'POST':
#         name = request.form.get('name')
#         email = request.form.get('email')
#         password = request.form.get('password')

#         password_hash = generate_password_hash(password)

#         try:
#             cursor = conn.cursor()
#             cursor.execute(
#                 """
#                 INSERT INTO users (name, email, password_hash)
#                 VALUES (%s, %s, %s)
#                 """,
#                 (name, email, password_hash)
#             )
#             conn.commit()
#             cursor.close()

#             flash("Registration successful. Please login.")
#             return redirect(url_for('login'))

#         except Exception as e:
#             conn.rollback()
#             return f"Database Error: {str(e)}"

#     return render_template('register.html')


# ================= RUN APP =================

if __name__ == '__main__':
    app.run(debug=True)
