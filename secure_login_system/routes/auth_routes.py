import pyotp
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from flask_login import login_user, logout_user, login_required, current_user
from models.user_model import User
from utils.database import db
from utils.security import (
    hash_password,
    verify_password,
    generate_2fa_secret,
    verify_2fa
)

from utils.validators import validate_password

import qrcode
import os
from datetime import datetime

auth = Blueprint("auth", __name__)

@auth.route("/")
def index():
    return render_template("index.html")


@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")

        if password != confirm_password:
            flash("Passwords do not match", "danger")
            return redirect(url_for("auth.register"))

        if not validate_password(password):
            flash("Weak password", "danger")
            return redirect(url_for("auth.register"))

        existing_user = User.query.filter(
            (User.username == username) |
            (User.email == email)
        ).first()

        if existing_user:
            flash("User already exists", "danger")
            return redirect(url_for("auth.register"))

        hashed = hash_password(password)

        new_user = User(
            username=username,
            email=email,
            password_hash=hashed
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful", "success")

        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user and verify_password(password, user.password_hash):

            if user.is_2fa_enabled:
                session["pre_2fa_user"] = user.id
                return redirect(url_for("auth.verify_2fa_route"))

            login_user(user)

            user.last_login = datetime.utcnow()
            db.session.commit()

            flash("Login successful", "success")

            return redirect(url_for("auth.dashboard"))

        flash("Invalid credentials", "danger")

    return render_template("login.html")


@auth.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")


@auth.route("/logout")
@login_required
def logout():

    logout_user()

    session.clear()

    flash("Logged out successfully", "info")

    return redirect(url_for("auth.login"))


@auth.route("/setup-2fa")
@login_required
def setup_2fa():

    secret = generate_2fa_secret()

    current_user.twofa_secret = secret
    db.session.commit()

    uri = pyotp.totp.TOTP(secret).provisioning_uri(
        name=current_user.email,
        issuer_name="SecureLoginSystem"
    )

    img = qrcode.make(uri)

    path = os.path.join("static/images", "qrcode.png")
    img.save(path)

    return render_template(
        "setup_2fa.html",
        qr_path=path
    )


@auth.route("/enable-2fa")
@login_required
def enable_2fa():

    current_user.is_2fa_enabled = True
    db.session.commit()

    flash("2FA enabled", "success")

    return redirect(url_for("auth.dashboard"))


@auth.route("/verify-2fa", methods=["GET", "POST"])
def verify_2fa_route():

    user_id = session.get("pre_2fa_user")

    if not user_id:
        return redirect(url_for("auth.login"))

    user = User.query.get(user_id)

    if request.method == "POST":

        otp = request.form.get("otp")

        if verify_2fa(user.twofa_secret, otp):

            login_user(user)

            session.pop("pre_2fa_user", None)

            return redirect(url_for("auth.dashboard"))

        flash("Invalid OTP", "danger")

    return render_template("verify_2fa.html")