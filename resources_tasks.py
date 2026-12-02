from models import Task, db
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from functools import wraps

Session = sessionmaker(bind=db,autocommit=False)

def manage_session(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        with Session() as session:
            try:
                result = func(session,*args,**kwargs)
                return result
            except Exception as e:
                session.rollback()
                print(f"Error: {e}")
                return None
    return wrapper

@manage_session
def register_task(session,tsk: Task):
    tsk.save_task()
    print(f"Task created with success")

@manage_session
def edit_task(session, id: int, tsk: Task):
    task_found: Task = session.get(Task,id)
    if not task_found:
        raise ValueError(f"Task with id {id} not found")
    task_found.update_task(tsk.task,tsk.duration,tsk.scheduled,tsk.user,tsk.state)
    print(f"Task updated with success")

@manage_session
def delete_task(session,id: int):
    task_found: Task = session.query(Task).filter(Task.id==id).first()
    if not task_found:
        raise ValueError(f"Task with id {id} not found")

    task_found.delete_task()
    print(f"Task deleted with success")

t = Task("Atualizar ficheiro Compras",25,datetime(2026,12,10,14,30,0),3,"running")
register_task(t)