from flask import Blueprint, session, render_template, request, redirect, url_for, flash,g
from routers.discuss_forms import QuestionForm ,AnswerForm
from models_users import  QuestionModel,AnswerModel
from database import db
from decorators import login_required

discuss=Blueprint("discuss", __name__, url_prefix="/")

@discuss.route("/all_questions")
def all_questions():
    questions = QuestionModel.query.order_by(QuestionModel.create_time.desc()).all()
    return render_template("all_questions.html", questions=questions)

@discuss.route("/post_question",methods=['GET','POST'])
def post_question():
   if request.method == 'GET':
    return render_template("post_question.html")
   else:
        form= QuestionForm(request.form)
        if form.validate():
            title = form.title.data
            content = form.content.data
            question=QuestionModel(title =title,content=content,author=g.user)
            db.session.add(question)
            db.session.commit()
            #跳转到详情页额，因为现在没有写详情页可以先回到主页
            return redirect(url_for("discuss.all_questions"))
        else:
            print(form.errors)
            return redirect(url_for("dash.dashboard"))

@discuss.route("/question_details/<qa_id>")
def question_details(qa_id):
    question = QuestionModel.query.get(qa_id)
    return render_template("question_details.html",question=question)


@discuss.route("/post_answer",methods=['POST'])
@login_required
def post_answer():
    form=AnswerForm(request.form)
    if form.validate():
      content= form.content.data
      question_id =form.question_id.data
      answer=AnswerModel(content=content,question_id=question_id,author_id=g.user.id)
      db.session.add(answer)
      db.session.commit()
      return redirect(url_for("discuss.question_details",qa_id=question_id))
    else:
        for error in form.content.errors:
            flash(f"评论内容错误：{error}")
        return redirect(url_for("discuss.question_details",qa_id=request.form.get("question_id")))

