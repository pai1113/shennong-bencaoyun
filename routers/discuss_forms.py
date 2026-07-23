import wtforms
from wtforms.validators import Email, Length, EqualTo,InputRequired
from models_users import QuestionModel

class QuestionForm(wtforms.Form):
    title =wtforms.StringField(validators=[Length(min=3,max=100,message="标题格式错误！")])
    content = wtforms.StringField(validators=[Length(min=3, message="内容格式错误！")])


class AnswerForm(wtforms.Form):
    content =wtforms.StringField(validators=[Length(min=3, message="内容格式错误！")])
    question_id =wtforms.IntegerField(validators=[InputRequired(message="必须要传入问题ID！")])