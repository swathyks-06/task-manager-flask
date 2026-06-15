from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from models.task_model import (
    create_task,
    get_task_by_id,
    update_task,
    delete_task,
    complete_task
)

task = Blueprint(
    "task",
    __name__
)


@task.route(
    "/add-task",
    methods=["GET", "POST"]
)
def add_task():

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )

    if request.method == "POST":

        title = request.form["title"]
        description = request.form["description"]
        due_date = request.form["due_date"]
        priority = request.form["priority"]
        category_id = request.form["category"]

        create_task(
            title,
            description,
            due_date,
            priority,
            category_id,
            session["user_id"]
        )

        return redirect(
            url_for("tasks")
        )

    return render_template(
        "tasks/add_task.html"
    )


@task.route(
    "/edit-task/<int:task_id>",
    methods=["GET", "POST"]
)
def edit_task(task_id):

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )

    task_data = get_task_by_id(task_id)

    if request.method == "POST":

        title = request.form["title"]
        description = request.form["description"]
        due_date = request.form["due_date"]
        priority = request.form["priority"]
        status = request.form["status"]

        update_task(
            task_id,
            title,
            description,
            due_date,
            priority,
            status
        )

        return redirect(
            url_for("tasks")
        )

    return render_template(
        "tasks/edit_task.html",
        task=task_data
    )


@task.route("/delete-task/<int:task_id>")
def delete_task_route(task_id):

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )

    delete_task(task_id)

    return redirect(
        url_for("tasks")
    )


@task.route("/complete-task/<int:task_id>")
def complete_task_route(task_id):

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )

    complete_task(task_id)

    return redirect(
        url_for("tasks")
    )