from sqlalchemy import create_engine, Column, Integer, String, Boolean, ForeignKey, DateTime, event
from sqlalchemy.orm import declarative_base,sessionmaker

Base = declarative_base()
db = create_engine("sqlite:///tasks.db")
Session = sessionmaker(bind=db,autocommit=False)
session = Session()

@event.listens_for(db, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

class User(Base):
    __tablename__ = "users"
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    username = Column("username",String,nullable=False)
    profile = Column("profile",String,default="Technical Worker")
    active = Column("active",Boolean,default=True)
    admin = Column("admin",Boolean,default=False)
    def __init__(self,username,profile="Technical Worker",active=True,admin="False"):
        self.username = username
        self.profile = profile
        self.active = active
        self.admin = admin
        
class Task(Base):
    __tablename__ = "tasks"
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    task = Column("task",String,nullable=False)
    duration = Column("duration",Integer,nullable=False)
    scheduled = Column("scheduled",DateTime)
    user = Column("user",ForeignKey("users.id"))
    state = Column("state",String,default="pending") # pending, running, finished
    def __init__(self,task,duration,scheduled,user,state="pending"):
        self.task = task
        self.duration = duration
        self.scheduled = scheduled
        self.user = user
        self.state = state
    
    def save_task(self):
        session.add(self)
        session.commit()
    
    def update_task(self,task,duration,scheduled,user,state):
        self.task = task
        self.duration = duration
        self.scheduled = scheduled
        self.user = user
        self.state = state
        session.commit()
    
    def delete_task(self):
        session.delete(self)
        session.commit()