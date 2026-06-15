from database.db import get_db_connection
from werkzeug.security import generate_password_hash


def create_user(
    name,
    email,
    password
):

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        hashed_password = generate_password_hash(password)

        query = """
        INSERT INTO users
        (name,email,password)
        VALUES (%s,%s,%s)
        """

        values = (
            name,
            email,
            hashed_password
        )

        cursor.execute(
            query,
            values
        )

        conn.commit()

        return True

    except Exception as e:

        print("DATABASE ERROR:", e)

        conn.rollback()

        return False

    finally:

        cursor.close()

        conn.close()


def get_user_by_email(email):

    conn = get_db_connection()

    cursor = conn.cursor(
        dictionary=True
    )

    query = """
    SELECT *
    FROM users
    WHERE email = %s
    """

    cursor.execute(
        query,
        (email,)
    )

    user = cursor.fetchone()

    cursor.close()

    conn.close()

    return user


def get_user_by_id(user_id):

    conn = get_db_connection()

    cursor = conn.cursor(
        dictionary=True
    )

    query = """
    SELECT *
    FROM users
    WHERE id = %s
    """

    cursor.execute(
        query,
        (user_id,)
    )

    user = cursor.fetchone()

    cursor.close()

    conn.close()

    return user


def update_user(
    user_id,
    name,
    email
):

    conn = get_db_connection()

    cursor = conn.cursor()

    query = """
    UPDATE users
    SET
        name = %s,
        email = %s
    WHERE id = %s
    """

    cursor.execute(
        query,
        (
            name,
            email,
            user_id
        )
    )

    conn.commit()

    cursor.close()

    conn.close()

    return True