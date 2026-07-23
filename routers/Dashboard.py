from flask import Blueprint, session, render_template, request, redirect, url_for, flash

dash = Blueprint("dash", __name__, url_prefix="/")  # Blueprint名称为"dash"

@dash.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# 药材检索页面路由
@dash.route('/search')
def search():
    return render_template('search_medi.html')  # 假设你有一个search.html模板

# 图像识别页面路由
@dash.route('/image_recognition')
def image_recognition():
    return render_template('imagerecognition.html')  # 假设你有一个image_recognition.html模板

# 知识学习页面路由（暂未实现）
@dash.route('/knowledge')
def knowledge():
    return render_template("learn_cm.html")

# 知识论坛页面路由
@dash.route('/all_question')
def all_question():
    return render_template("all_questions.html")  # 假设你有一个.html模板

# 系统设置页面路由
@dash.route('/settings')
def settings():
    return render_template('settings.html')  # 假设你有一个settings.html模板

# 退出登录路由
@dash.route('/logout')
def logout():
    # 清除session中的用户信息
    session.pop('user', None)
    flash("您已成功退出登录！", "info")
    return redirect(url_for('login.login'))  # 重定向到登录页面