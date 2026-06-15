from database.db import get_db_connection


def create_task(
    title,
    description,
    due_date,
    priority,
    category_id,
    user_id
):

    conn = get_db_connection()

    cursor = conn.cursor()

    query = """
    INSERT INTO tasks
    (
        title,
        description,
        due_date,
        priority,
        category_id,
        user_id
    )
    VALUES
    (%s,%s,%s,%s,%s,%s)
    """

    values = (
        title,
        description,
        due_date,
        priority,
        category_id,
        user_id
    )

    cursor.execute(
        query,
        values
    )

    conn.commit()

    cursor.close()
    conn.close()

    return True


def get_tasks_by_user(user_id):

    conn = get_db_connection()

    cursor = conn.cursor(
        dictionary=True
    )

    query = """
    SELECT *
    FROM tasks
    WHERE user_id = %s
    ORDER BY due_date ASC
    """

    cursor.execute(
        query,
        (user_id,)
    )

    tasks = cursor.fetchall()

    cursor.close()
    conn.close()

    return tasks


def search_tasks(user_id, keyword):

    conn = get_db_connection()

    cursor = conn.cursor(
        dictionary=True
    )

    query = """
    SELECT *
    FROM tasks
    WHERE user_id = %s
    AND title LIKE %s
    ORDER BY due_date ASC
    """

    cursor.execute(
        query,
        (
            user_id,
            "%" + keyword + "%"
        )
    )

    tasks = cursor.fetchall()

    cursor.close()
    conn.close()

    return tasks


def get_task_by_id(task_id):

    conn = get_db_connection()

    cursor = conn.cursor(
        dictionary=True
    )

    query = """
    SELECT *
    FROM tasks
    WHERE id = %s
    """

    cursor.execute(
        query,
        (task_id,)
    )

    task = cursor.fetchone()

    cursor.close()
    conn.close()

    return task


def update_task(
    task_id,
    title,
    description,
    due_date,
    priority,
    status
):

    conn = get_db_connection()

    cursor = conn.cursor()

    query = """
    UPDATE tasks
    SET
        title = %s,
        description = %s,
        due_date = %s,
        priority = %s,
        status = %s
    WHERE id = %s
    """

    values = (
        title,
        description,
        due_date,
        priority,
        status,
        task_id
    )

    cursor.execute(
        query,
        values
    )

    conn.commit()

    cursor.close()
    conn.close()

    return True


def delete_task(task_id):

    conn = get_db_connection()

    cursor = conn.cursor()

    query = """
    DELETE FROM tasks
    WHERE id = %s
    """

    cursor.execute(
        query,
        (task_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return True


# =========================
# DASHBOARD STATISTICS
# =========================

def get_total_tasks(user_id):

    conn = get_db_connection()

    cursor = conn.cursor()

    query = """
    SELECT COUNT(*)
    FROM tasks
    WHERE user_id = %s
    """

    cursor.execute(
        query,
        (user_id,)
    )

    total = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return total


def get_completed_tasks(user_id):

    conn = get_db_connection()

    cursor = conn.cursor()

    query = """
    SELECT COUNT(*)
    FROM tasks
    WHERE user_id = %s
    AND status = 'Completed'
    """

    cursor.execute(
        query,
        (user_id,)
    )

    total = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return total


def get_pending_tasks(user_id):

    conn = get_db_connection()

    cursor = conn.cursor()

    query = """
    SELECT COUNT(*)
    FROM tasks
    WHERE user_id = %s
    AND status = 'Pending'
    """

    cursor.execute(
        query,
        (user_id,)
    )

    total = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return total


# =========================
# RECENT TASKS
# =========================

def get_recent_tasks(user_id):

    conn = get_db_connection()

    cursor = conn.cursor(
        dictionary=True
    )

    query = """
    SELECT *
    FROM tasks
    WHERE user_id = %s
    ORDER BY id DESC
    LIMIT 5
    """

    cursor.execute(
        query,
        (user_id,)
    )

    tasks = cursor.fetchall()

    cursor.close()
    conn.close()

    return tasks


# =========================
# COMPLETE TASK
# =========================

def complete_task(task_id):

    conn = get_db_connection()

    cursor = conn.cursor()

    query = """
    UPDATE tasks
    SET status = 'Completed'
    WHERE id = %s
    """

    cursor.execute(
        query,
        (task_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return True