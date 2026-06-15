from flask import (
    Flask,
    render_template,
    session,
    redirect,
    url_for,
    request
)

from routes.auth_routes import auth
from routes.task_routes import task

from models.task_model import (
    get_tasks_by_user,
    search_tasks,
    get_total_tasks,
    get_completed_tasks,
    get_pending_tasks,
    get_recent_tasks
)

from models.user_model import (
    get_user_by_id,
    update_user
)

app = Flask(__name__)

# Secret Key for Sessions
app.secret_key = "task_manager_secret_key"

# Register Blueprints
app.register_blueprint(auth)
app.register_blueprint(task)


@app.route("/")
def home():

    return redirect(
        url_for("auth.login")
    )


@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:

        return redirect(
            url_for("auth.login")
        )

    total_tasks = get_total_tasks(
        session["user_id"]
    )

    completed_tasks = get_completed_tasks(
        session["user_id"]
    )

    pending_tasks = get_pending_tasks(
        session["user_id"]
    )

    recent_tasks = get_recent_tasks(
        session["user_id"]
    )

    return render_template(
        "dashboard/dashboard.html",
        user_name=session["user_name"],
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        recent_tasks=recent_tasks
    )


@app.route("/tasks")
def tasks():

    if "user_id" not in session:

        return redirect(
            url_for("auth.login")
        )

    keyword = request.args.get(
        "search",
        ""
    )

    if keyword:

        tasks = search_tasks(
            session["user_id"],
            keyword
        )

    else:

        tasks = get_tasks_by_user(
            session["user_id"]
        )

    return render_template(
        "tasks/tasks.html",
        tasks=tasks,
        search=keyword
    )


@app.route("/profile", methods=["GET", "POST"])
def profile():

    if "user_id" not in session:

        return redirect(
            url_for("auth.login")
        )

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]

        update_user(
            session["user_id"],
            name,
            email
        )

        session["user_name"] = name
        session["user_email"] = email

    user = get_user_by_id(
        session["user_id"]
    )

    return render_template(
        "profile/profile.html",
        user=user
    )


@app.route("/logout")
def logout():

    session.clear()

    return redirect(
        url_for("auth.login")
    )


if __name__ == "__main__":
    app.run(debug=True)