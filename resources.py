from models import User, db
from sqlalchemy.orm import sessionmaker
   
def register(u: User, ):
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

u3 = User("ghost","Director",True)
register(u3)



