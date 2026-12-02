from models import User, Task, db
from sqlalchemy.orm import sessionmaker
from datetime import datetime

def register_task(trf: Task):
    Session = sessionmaker(bind=db,autocommit=False)
    with Session() as session:
        try:
            session.add(trf)
            session.commit()
            print(f"Task nr. {trf.id} created with success")
        except Exception as e:
            session.rollback()
            print(f"Error: {e}")

def edit_task(id: int, task: Task):
    Session = sessionmaker(bind=db,autocommit=False)
    with Session() as session:
        task_found = session.query(Task).filter(Task.id==id).first()
        if not task_found:
            print(f"Task with id {id} not found")
        else:
            try:
                task_found.task = task.task
                task_found.duration = task.duration
                task_found.scheduled = task.scheduled
                task_found.user = task.user
                task_found.state = task.state
                session.commit()
                print(f"Task nr. {id} updated with success")
            except Exception as e:
                session.rollback()
                print(f"Error: {e}")

def delete_task(id: int):
    Session = sessionmaker(bind=db,autocommit=False)
    with Session() as session:
        task_found = session.query(Task).filter(Task.id==id).first()
        if not task_found:
            print(f"Task with id {id} not found")
        else:
            try:
                session.delete(task_found)
                session.commit()
                print(f"Task nr. {id} deleted with success")
            except Exception as e:
                session.rollback()
                print(f"Error: {e}")

delete_task(3)
delete_task(4)