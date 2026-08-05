#!/usr/bin/env python3

from app import app
from models import *

with app.app_context():
    """This section handles clearing the database tables to prevent duplicating data each time the database is seeded"""

    Note.query.delete()
    User.query.delete()

    """This section handles declaring new lists that will hold the database table records inform of model objects"""

    users = []
    notes = []

    """This section handles creating the model objects and appending them to their respective list"""

    # Seeding 5 Users
    users.append(User(username="alice_dev", _password_hash="securepass1"))
    users.append(User(username="bob_builder", _password_hash="securepass2"))
    users.append(User(username="charlie_code", _password_hash="securepass3"))
    users.append(User(username="dana_data", _password_hash="securepass4"))
    users.append(User(username="evan_tech", _password_hash="securepass5"))

    # Seeding 10 Notes
    notes.append(
        Note(
            title="Flask Setup",
            content="Remember to initialize the db context before running the seed file.",
            date_created="2026-08-01",
            user_id=1,
        )
    )
    notes.append(
        Note(
            title="Project Ideas",
            content="Build a notes app and a workout tracker using Flask-SQLAlchemy.",
            date_created="2026-08-01",
            user_id=1,
        )
    )

    notes.append(
        Note(
            title="Git Workflow",
            content="Use git branch -m to rename a branch locally.",
            date_created="2026-08-02",
            user_id=2,
        )
    )
    notes.append(
        Note(
            title="Pruning Remote Branches",
            content="Run git fetch --prune to clean up deleted tracking branches.",
            date_created="2026-08-02",
            user_id=2,
        )
    )

    notes.append(
        Note(
            title="Grocery List",
            content="Milk, eggs, coffee beans, and whole wheat bread.",
            date_created="2026-08-03",
            user_id=3,
        )
    )
    notes.append(
        Note(
            title="Meal Prep",
            content="Cook chicken breast and broccoli for the week.",
            date_created="2026-08-03",
            user_id=3,
        )
    )

    notes.append(
        Note(
            title="SQLAlchemy Tip",
            content="Always delete child records before parent records to avoid constraint errors.",
            date_created="2026-08-04",
            user_id=4,
        )
    )
    notes.append(
        Note(
            title="Database Keys",
            content="Foreign keys link the child table id to the parent table primary key.",
            date_created="2026-08-04",
            user_id=4,
        )
    )

    notes.append(
        Note(
            title="Password Security",
            content="Never store plain text passwords. Use hybrid properties or setters.",
            date_created="2026-08-05",
            user_id=5,
        )
    )
    notes.append(
        Note(
            title="Daily Reflection",
            content="Finished setting up the backend database schemas today.",
            date_created="2026-08-05",
            user_id=5,
        )
    )

    """This section handles populating the database with the sample data"""

    db.session.add_all(users)
    db.session.add_all(notes)
    db.session.commit()
