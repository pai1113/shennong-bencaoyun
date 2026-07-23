from flask import Flask,session,g
from database import db
from models_users import UserModel, QuestionModel
from routers.login import lg
from routers.Dashboard import dash
from routers.discussion import discuss
from routers.imagerecognition import imagerec
from flask_migrate import Migrate
import config



app = Flask(__name__)
app.config.from_object(config.Config)  # 确保这里使用了正确的配置类

db.init_app(app)
migrate = Migrate(app, db)

app.register_blueprint(lg)
app.register_blueprint(dash)
app.register_blueprint(imagerec)
app.register_blueprint(discuss)
#before_request,after_request
#hook
@app.before_request
def my_before_request():
    user_id = session.get("user_id")
    if user_id:
        # 使用 db.session.get() 替代 query.get()
        user = db.session.get(UserModel, user_id)
        setattr(g, "user", user)
    else:
        setattr(g, "user", None)

@app.context_processor
def my_context_processsor():
    return {"user": g.user}#所有模板当中都可以用

# 创建一个全局的 app 实例，以便 Flask CLI 可以找到它
if __name__ == '__main__':
    app.run(port=5000, debug=True)