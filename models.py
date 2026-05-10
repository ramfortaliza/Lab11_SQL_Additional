from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db=SQLAlchemy()

class User(db.Model,UserMixin):
	id=db.Column(db.Integer,primary_key=True)
	# Removing 'unique=True' here if you want to allow same names, 
	# but the code above handles the logic for you!
	username=db.Column(db.String(100),unique=True) 
	display_name=db.Column(db.String(150))
	image_filename=db.Column(db.String(200))