import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import get_connection, create_tables

create_tables()


def validate_profile(name, age, gender, height, weight, goal):
    """بترجّع قائمة أخطاء. لو القائمة فاضية يبقى البيانات صحيحة."""
    errors = []

    if name is None or not name.strip():
        errors.append("Please enter your name.")

    if age is None or age <= 0:
        errors.append("Please enter a valid age.")

    if height is None or height <= 0:
        errors.append("Height must be a positive number.")

    if weight is None or weight <= 0:
        errors.append("Weight must be a positive number.")

    if gender is None:
        errors.append("Please choose your gender.")

    if goal is None:
        errors.append("Please choose your fitness goal.")

    return errors


def save_profile(user_id, profile_data):
    conn = get_connection()
    conn.execute(
        """INSERT INTO profiles (user_id, name, age, gender, height, weight, goal)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (
            user_id,
            profile_data["name"],
            profile_data["age"],
            profile_data["gender"],
            profile_data["height"],
            profile_data["weight"],
            profile_data["goal"],
        ),
    )
    conn.commit()
    conn.close()


def get_profile(user_id):
    conn = get_connection()
    row = conn.execute(
        "SELECT name, age, gender, height, weight, goal FROM profiles WHERE user_id = ?",
        (user_id,),
    ).fetchone()
    conn.close()

    if row is None:
        return None

    return {
        "name": row[0],
        "age": row[1],
        "gender": row[2],
        "height": row[3],
        "weight": row[4],
        "goal": row[5],
    }


def update_profile(user_id, profile_data):
    conn = get_connection()
    conn.execute(
        """UPDATE profiles
           SET name = ?, age = ?, gender = ?, height = ?, weight = ?, goal = ?
           WHERE user_id = ?""",
        (
            profile_data["name"],
            profile_data["age"],
            profile_data["gender"],
            profile_data["height"],
            profile_data["weight"],
            profile_data["goal"],
            user_id,
        ),
    )
    conn.commit()
    conn.close()


def save_or_update_profile(user_id, profile_data):
    """لو المستخدم عنده بيانات قديمة تعدّلها، لو لأ تحفظها لأول مرة."""
    if get_profile(user_id) is None:
        save_profile(user_id, profile_data)
    else:
        update_profile(user_id, profile_data)