from database.db import get_connection


class Student:

    @staticmethod
    def get_all():

        conn = get_connection()

        students = conn.execute(
            "SELECT * FROM students"
        ).fetchall()

        conn.close()

        return students

    @staticmethod
    def add(name, roll, dept, email):

        conn = get_connection()

        conn.execute(
            """
            INSERT INTO students
            (name, roll_no, department, email)
            VALUES (?, ?, ?, ?)
            """,
            (name, roll, dept, email)
        )

        conn.commit()
        conn.close()

    @staticmethod
    def get_by_id(student_id):

        conn = get_connection()

        student = conn.execute(
            """
            SELECT *
            FROM students
            WHERE id = ?
            """,
            (student_id,)
        ).fetchone()

        conn.close()

        return student

    @staticmethod
    def update(
        student_id,
        name,
        roll_no,
        department,
        email
    ):

        conn = get_connection()

        conn.execute(
            """
            UPDATE students
            SET
                name = ?,
                roll_no = ?,
                department = ?,
                email = ?
            WHERE id = ?
            """,
            (
                name,
                roll_no,
                department,
                email,
                student_id
            )
        )

        conn.commit()
        conn.close()

    @staticmethod
    def delete(student_id):

        conn = get_connection()

        conn.execute(
            """
            DELETE FROM students
            WHERE id = ?
            """,
            (student_id,)
        )

        conn.commit()
        conn.close()

    @staticmethod
    def search(keyword):

        conn = get_connection()

        students = conn.execute(
            """
            SELECT *
            FROM students
            WHERE name LIKE ?
            OR roll_no LIKE ?
            """,
            (
                f"%{keyword}%",
                f"%{keyword}%"
            )
        ).fetchall()

        conn.close()

        return students