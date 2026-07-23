from functools import wraps
from  flask import g,redirect,url_for

def login_required(func):
    #保留func的信息
    @wraps(func)
    def inner (*arges,**kwarges):
        if g.user:
           return  func(*arges,**kwarges)
        else:
            return redirect(url_for("login.html"))
    return  inner