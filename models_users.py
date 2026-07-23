from database import db
from datetime import datetime

class UserModel(db.Model):
    __tablename__ = "user"
    id = db.Column(db.Integer, primary_key=True,autoincrement=True)
    username = db.Column(db.String(100),unique=True, nullable=False)
    password = db.Column(db.String(256), nullable=False)  # Longer length for hashed passwords
    email = db.Column(db.String(120), unique=True, nullable=True)
    join_time=db.Column(db.DateTime, default=datetime.now)

class QuestionModel(db.Model):
    __tablename__ = 'question'
    id = db.Column(db.Integer,primary_key=True,autoincrement=True)
    title = db.Column(db.String(100), unique=False, nullable=False)
    content = db.Column(db.Text,nullable=False)
    create_time = db.Column(db.DateTime,default=datetime.now)
    #外键
    author_id =db.Column(db.Integer,db.ForeignKey("user.id"))

    author=db.relationship('UserModel',backref="questions")


class AnswerModel(db.Model):
    __tablename__ = 'answer'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True) #答案的id
    content = db.Column(db.Text,nullable=False)  #答案的内容
    create_time = db.Column(db.DateTime, default=datetime.now) #答案的发表时间

    #外键，谁发布，针对哪一个问题
    question_id =db.Column(db.Integer,db.ForeignKey("question.id"))
    author_id = db.Column(db.Integer,db.ForeignKey("user.id"))

    #关系
    question =db.relationship(QuestionModel,backref=db.backref("answers",order_by=create_time.desc()))

    author =db.relationship(UserModel,backref="answers")

    #后面可以加上，用用户名拿到其下全部答案的关系