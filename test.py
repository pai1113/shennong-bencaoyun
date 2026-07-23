from app import  db
from app import app,QuestionModel

with app.app_context():
    questions = QuestionModel.query.all()
    for question in questions:
       print(question.title, question.content)