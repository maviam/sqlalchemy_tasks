from models import User, Task, db
from sqlalchemy.orm import sessionmaker
from datetime import datetime
   
def register_user(u: User):
    Session = sessionmaker(bind=db,autocommit=False)
    with Session() as session:
        user_found = session.query(User).filter(User.username==u.username).first()

        if user_found:
            print("Already exists an user with this username")
        else:
            try:
                session.add(u)
                session.commit()
                print("User created with success")
            except Exception as e:
                session.rollback()
                print(f"Error: {e}")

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

t2 = Task("Meet with suppliers",10,datetime(2026,12,4,10,0,0),5)
register_task(t2)




