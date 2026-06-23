from flask import Flask, render_template, request, redirect, url_for, flash, session
from config import Config
from models import db, User, Route, PassType, BusPass
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)


# ---------------- Helper functions ----------------
def is_logged_in():
    return "user_id" in session

def is_admin():
    return session.get("role") == "admin"


# ---------------- Home ----------------
@app.route("/")
def index():
    return render_template("index.html")


# ---------------- Register ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        password = request.form["password"]

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("Email already registered!", "danger")
            return redirect(url_for("register"))

        user = User(
            name=name,
            email=email,
            password_hash=generate_password_hash(password),
            role="user"
        )
        db.session.add(user)
        db.session.commit()

        flash("Registration successful! Please login.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


# ---------------- Login ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password_hash, password):
            session["user_id"] = user.id
            session["user_name"] = user.name
            session["role"] = user.role

            flash("Login successful!", "success")

            if user.role == "admin":
                return redirect(url_for("admin_dashboard"))
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid email or password!", "danger")

    return render_template("login.html")


# ---------------- Logout ----------------
@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully!", "info")
    return redirect(url_for("index"))


# ---------------- User dashboard ----------------
@app.route("/dashboard")
def dashboard():
    if not is_logged_in() or is_admin():
        return redirect(url_for("login"))
    return render_template("dashboard.html")


# ---------------- Apply pass ----------------
@app.route("/apply-pass", methods=["GET", "POST"])
def apply_pass():
    if not is_logged_in() or is_admin():
        return redirect(url_for("login"))

    routes = Route.query.all()
    pass_types = PassType.query.all()

    if request.method == "POST":
        route_id = request.form.get("route_id")
        pass_type_id = request.form.get("pass_type_id")

        route = Route.query.get(route_id)
        pass_type = PassType.query.get(pass_type_id)

        if not route or not pass_type:
            flash("Invalid route or pass type selected.", "danger")
            return redirect(url_for("apply_pass"))

        fare = round(route.base_fare * pass_type.multiplier, 2)

        bus_pass = BusPass(
            user_id=session["user_id"],
            route_id=route.id,
            pass_type_id=pass_type.id,
            fare=fare,
            status="Pending"
        )

        db.session.add(bus_pass)
        db.session.commit()

        flash("Bus pass application submitted successfully!", "success")
        return redirect(url_for("my_passes"))

    return render_template("apply_pass.html", routes=routes, pass_types=pass_types)


# ---------------- My passes ----------------
@app.route("/my-passes")
def my_passes():
    if not is_logged_in() or is_admin():
        return redirect(url_for("login"))

    passes = BusPass.query.filter_by(user_id=session["user_id"]).order_by(BusPass.created_at.desc()).all()
    return render_template("my_passes.html", passes=passes)


# ---------------- Admin dashboard ----------------
@app.route("/admin")
def admin_dashboard():
    if not is_logged_in() or not is_admin():
        return redirect(url_for("login"))

    passes = BusPass.query.order_by(BusPass.created_at.desc()).all()
    return render_template("admin_dashboard.html", passes=passes)


# ---------------- Approve pass ----------------
@app.route("/approve/<int:pass_id>")
def approve_pass(pass_id):
    if not is_logged_in() or not is_admin():
        return redirect(url_for("login"))

    bus_pass = BusPass.query.get_or_404(pass_id)
    bus_pass.status = "Approved"
    db.session.commit()

    flash("Pass approved successfully!", "success")
    return redirect(url_for("admin_dashboard"))


# ---------------- Reject pass ----------------
@app.route("/reject/<int:pass_id>")
def reject_pass(pass_id):
    if not is_logged_in() or not is_admin():
        return redirect(url_for("login"))

    bus_pass = BusPass.query.get_or_404(pass_id)
    bus_pass.status = "Rejected"
    db.session.commit()

    flash("Pass rejected successfully!", "warning")
    return redirect(url_for("admin_dashboard"))


# ---------------- Manage routes ----------------
@app.route("/manage-routes", methods=["GET", "POST"])
def manage_routes():
    if not is_logged_in() or not is_admin():
        return redirect(url_for("login"))

    if request.method == "POST":
        source = request.form["source"].strip()
        destination = request.form["destination"].strip()
        base_fare = request.form["base_fare"]

        if not source or not destination or not base_fare:
            flash("All fields are required.", "danger")
            return redirect(url_for("manage_routes"))

        route = Route(
            source=source,
            destination=destination,
            base_fare=float(base_fare)
        )
        db.session.add(route)
        db.session.commit()

        flash("Route added successfully!", "success")
        return redirect(url_for("manage_routes"))

    routes = Route.query.order_by(Route.id.desc()).all()
    return render_template("manage_routes.html", routes=routes)


if __name__ == "__main__":
    app.run(debug=True)