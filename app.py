# import flask
from flask import*
import pymysql
import pymysql.cursors
import os
# create flask app
app = Flask(__name__)
# configure our upload folder
app.config['UPLOAD_FOLDER']='static/images'
@app.route('/api/signup',methods = ['POST'])
def signup():
    # extract values posted by the user
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']
    phone = request.form['phone']
    # connection DB
    connection = pymysql.connect(host='localhost',user='root',password='',database='dailyyoughurts_twiga')
    # create a cursor to initialize the connection
    cursor = connection.cursor()
    # write sql query
    sql ='INSERT INTO users(username,email,password,phone)VALUE(%s,%s,%s,%s)'

    # prepare data to replace the placeholders
    data = (username,email,password,phone)
    # execute the data and the sql using the cursor
    cursor.execute(sql,data)
    # commit./save changes to the database
    connection.commit()
    return jsonify ({'success':"Thanks for joining"})

# signin route
@app.route ('/api/signin',methods=['POST'])
def signin():
    username=request.form['username']
    password=request.form['password']
    # connection
    connection= pymysql.connect(host='localhost',user='root',password='',database='dailyyoughurts_twiga')
    # create a cursor object
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    # write sql query
    sql='SELECT* FROM users WHERE username=%s AND password=%s'
    # prepare data to replace the placeholders
    data=(username,password)
    # execute the data and sql using cursor
    cursor.execute(sql,data)
    # check if there were rows found
    count=cursor.rowcount#as the cursor returns zero or one row
    if count==0:#if rows is zero==imvalid cerdentials
        return jsonify({'message':'login failed'})
    else:
        # if the cursor has returned a valid user or atleast a row
        user=cursor.fetchone()
        user.pop('password',None)
        return jsonify ({'message':'login successful','user':user})
# add product
@app.route('/api/add_product',methods=['POST'])
def addproducts():
    # extract post data
    product_name=request.form['product_name']
    product_description=request.form['product_description']
    product_cost=request.form['product_cost']
    # extract image data
    photo=request.files['product_photo']
    # get the image file name
    filename= photo.filename
    # specify where the image will be saved (path)
    photo_path=os.path.join(app.config['UPLOAD_FOLDER'],filename)
    # save your images with the path specified above
    photo.save(photo_path)
    # connection
    connection=pymysql.connect(host='localhost',user='root',password='',database='dailyyoughurts_twiga')
    # create cursor object
    cursor=connection.cursor()
    # sql
    sql='INSERT INTO product_details(product_name,product_description,product_cost,product_photo)VALUES(%s,%s,%s,%s)'
    # prepare data replace the placeholders
    data=(product_name,product_description,product_cost,filename)
    cursor.execute(sql,data)
    connection.commit()
    
    return jsonify ({'message':'product Added successfully'})
#  get product
@app.route('/api/get_products_details')
def getproducts():
    connection=pymysql.connect(host='localhost',user='root',password='',database='dailyyoughurts_twiga')
    # create cursor object
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    
    sql='SELECT* FROM product_details'
    # execute the sql alone
    cursor.execute(sql)
    # get the products in dictionary format
    product_details= cursor.fetchall()

    return jsonify(product_details)

if __name__== '__main__':
    app.run(debug=True)

    