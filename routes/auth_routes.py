from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from werkzeug.security import (
    check_password_hash
)

from models.user_model import (
    create_user,
    get_user_by_email
)

auth = Blueprint(
    "auth",
    __name__
)


@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        # Check whether email already exists

        existing_user = get_user_by_email(
            email
        )

        if existing_user:

            return "Email already exists!"

        success = create_user(
            name,
            email,
            password
        )

        if success:

            return redirect(
                url_for("auth.login")
            )

        return "Registration Failed!"

    return render_template(
        "auth/register.html"
    )


@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = get_user_by_email(
            email
        )

        if user:

            if check_password_hash(
                user["password"],
                password
            ):

                # Create Session

                session["user_id"] = user["id"]

                session["user_name"] = user["name"]

                session["user_email"] = user["email"]

                return redirect(
                    url_for("dashboard")
                )

        return "Invalid Email or Password!"

    return render_template(
        "auth/login.html"
    )


@auth.route("/logout")
def logout():

    session.clear()

    return redirect(
        url_for("auth.login")
    )