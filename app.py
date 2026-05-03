# PROFILE MANAGEMENT SYSTEM (Flask)

import os, sqlite3
from flask import Flask,render_template,request,flash,redirect
from werkzeug.utils import secure_filename

app=Flask(__name__)
app.secret_key="secret"

UPLOAD_FOLDER="static/uploads"
ALLOWED={"jpg","jpeg","png"}

app.config["UPLOAD_FOLDER"]=UPLOAD_FOLDER

conn=sqlite3.connect("users.db",check_same_thread=False)
cur=conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY,
name TEXT,
image TEXT
)""")
conn.commit()

def allowed(filename):
 return "." in filename and filename.rsplit(".",1)[1].lower() in ALLOWED

@app.route("/",methods=["GET","POST"])
def dashboard():
 user_id=1

 cur.execute("SELECT * FROM users WHERE id=?",(user_id,))
 user=cur.fetchone()

 if request.method=="POST":
  name=request.form["name"]
  file=request.files["image"]

  if file and allowed(file.filename):
   filename=secure_filename(file.filename)
   file.save(os.path.join(app.config["UPLOAD_FOLDER"],filename))

   if user:
    cur.execute("UPDATE users SET name=?,image=? WHERE id=?",(name,filename,user_id))
   else:
    cur.execute("INSERT INTO users(id,name,image) VALUES(?,?,?)",(user_id,name,filename))

   conn.commit()
   flash("Profile updated successfully!")
   return redirect("/")

  flash("Invalid file type!")

 return render_template("dashboard.html",user=user)

if __name__=="__main__":
 app.run(debug=True,use_reloader=False)