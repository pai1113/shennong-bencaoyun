import wtforms
from wtforms.validators import Email, Length, EqualTo
from models_users import UserModel

#验证前端提交的数据是否符合要求
class RegisterForm(wtforms.Form):
    username=wtforms.StringField(validators=[Length(min=3,max=20,message="用户名格式错误！")])
    password=wtforms.PasswordField(validators=[Length(min=3,max=20,message="密码格式错误！")])
    password_confirm = wtforms.PasswordField(validators=[EqualTo("password",message="两次密码不一致！")])

    def validate_username(self, field):
        username=field.data
        search_user=UserModel.query.filter_by(username=username).first()
        if search_user:
            raise wtforms.ValidationError(message="该账号已经被注册！")

    


