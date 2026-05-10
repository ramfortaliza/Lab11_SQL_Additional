from flask import Flask,render_template,request,redirect,url_for,flash
from werkzeug.utils import secure_filename
import os
from models import db,User

app=Flask(__name__)
app.config['SECRET_KEY']='secret'
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///database.db'
app.config['UPLOAD_FOLDER']=os.path.join('static','uploads')

db.init_app(app)

ALLOWED_EXTENSIONS={'png','jpg','jpeg'}

def allowed_file(filename):
	return '.' in filename and filename.rsplit('.',1)[1].lower() in ALLOWED_EXTENSIONS
@app.route('/',methods=['GET','POST'])
def profile():
	if request.method=='POST':
		display_name=request.form.get('display_name')
		file=request.files.get('profile_pic')
		if not display_name or not file or file.filename=='':
			flash("Both name and picture are required!")
			return redirect(url_for('profile'))
		if allowed_file(file.filename):
			filename=secure_filename(file.filename)
			unique_name=f"{display_name}_{filename}"
			existing_name=User.query.filter_by(display_name=display_name).first()
			if existing_name:
				file.save(os.path.join(app.root_path,'static','uploads',unique_name))
				existing_name.image_filename=unique_name
				db.session.commit()
				flash(f"Updated picture for {display_name}!")
				return redirect(url_for('profile'))
			existing_img=User.query.filter(User.image_filename.contains(filename)).first()
			if existing_img:
				existing_img.display_name=display_name
				db.session.commit()
				flash(f"Updated name to {display_name} for this image!")
				return redirect(url_for('profile'))
			file.save(os.path.join(app.root_path,'static','uploads',unique_name))
			new_user=User(username=display_name,display_name=display_name,image_filename=unique_name)
			db.session.add(new_user)
			db.session.commit()
			return redirect(url_for('profile'))
	all_users=User.query.all()
	return render_template('display.html',users=all_users)
if __name__=='__main__':
	os.makedirs(app.config['UPLOAD_FOLDER'],exist_ok=True)
	with app.app_context():
		db.create_all()
	app.run(debug=True)