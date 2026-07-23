from flask import Blueprint,session, render_template, request, redirect, url_for, flash
from routers.loginforms import LoginForm
from routers.registerforms import RegisterForm
from database import db
from models_users import UserModel
from werkzeug.security import generate_password_hash, check_password_hash

# 创建蓝图，所有路由以 /login 开头
lg = Blueprint("login", __name__, url_prefix="/")

@lg.route("/")
def login():
    form = LoginForm(request.form)
    # 渲染登录页面
    return render_template("login.html",form=form)

@lg.route('/password_login', methods=['POST', 'GET'])
def password_login():
    if request.method == 'GET':
        return render_template("login.html")
    else:
        form = LoginForm(request.form)  # 创建表单实例
        if form.validate():
            password = form.password.data
            username = form.username.data
            # 查询数据库中是否存在该用户名
            user = UserModel.query.filter_by(username=username).first()
            if not user:
                print("该用户名不存在！")
                flash("用户名不存在！", "error")  # 使用 flash 提示错误信息
                return redirect(url_for("login.login"))  # 重定向到登录页面
            if check_password_hash(user.password, password):
                session['user_id'] = user.id
                return redirect(url_for("dash.dashboard"))  # 登录成功，跳转到主页
            else:
                print("密码错误！")
                flash("密码错误！", "error")  # 使用 flash 提示错误信息
                return redirect(url_for("login.login"))  # 重定向到登录页面
        else:
            print(form.errors)
            flash("表单验证失败，请检查输入！", "error")  # 使用 flash 提示错误信息
            return redirect(url_for("login.login"))  # 重定向到登录页面


@lg.route('/sms', methods=['POST'])
def sms_login():
    # 处理短信登录逻辑
    phone = request.form.get("phone")
    code = request.form.get("code")
    # 这里可以添加验证逻辑
    return f"短信登录成功！手机号 {phone}"

#GET：从服务器上获取数据
#POST:将客户端的数据提交给服务器


@lg.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm(request.form)  # 创建表单实例
    if request.method == 'GET':
        # 渲染注册页面，并传递表单实例
        return render_template("register.html", form=form)
    else:
        # 处理注册逻辑
        if form.validate():
            username = form.username.data
            password = form.password.data
            user = UserModel(username=username, password=generate_password_hash(password))

            try:
                db.session.add(user)
                db.session.commit()
                session['registered'] = True  # 设置会话变量
                return redirect(url_for("login.login"))
            except Exception as e:
                db.session.rollback()
                flash("注册失败，请稍后再试！", "error")
        else:
            # 将表单错误传递到模板
            for field, errors in form.errors.items():
                for error in errors:
                    flash(f"{field}: {error}", "error")
        # 重新渲染注册页面，并传递表单实例
        return render_template("register.html", form=form)
        # 清除 flash 消息
    with app.test_request_context():
        flash.pop_to_current('error')
        flash.pop_to_current('success')