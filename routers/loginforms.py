import wtforms
from wtforms.validators import Email, Length, EqualTo
from models_users import UserModel


class LoginForm(wtforms.Form):
    username = wtforms.StringField(validators=[Length(min=3, max=20, message="用户名格式错误！")])
    password = wtforms.StringField(validators=[Length(min=3, max=20, message="密码格式错误！")])


