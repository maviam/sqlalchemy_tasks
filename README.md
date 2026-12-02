# sqlalchemy_tasks
# Modules
    # SQLAlchemy (ORM)
    # Alembic (Migration to database)

# Activate Foreign Keys in Sqlite
from sqlalchey import event

@event.listens_for(db, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

# Initialize alembic
    # alembic init alembic

# Configure alembic.ini 
    # Line 89 - Database

# Configure env.py
    # After imports
        # import os, sys
        # sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))

# Create version file to migrate
    # alembic revision --autogenerate -m "Message"

# Migrate data to database
    # alembic upgrade head
