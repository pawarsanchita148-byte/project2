from flask import Flask, request
app = Flask(__name__)

#GET
@app.route('/', methodS=['GET'])
def index():
    return {'msg':"ig got request"}

#POST
@app.route('/login',method=['POST'])
def login():

    data=request.form

    username=data.get('username')
    password=data.get('password')
    
    return {"msg":f"your username is{username} and password is{password}"}

#PUT
@app.route('/update',method=['PUT'])
def UPDATE():


    data=request.form


    username=data.get('username')
    password=data.get('password')
    
    return {"msg":f"your username is{username} and password is{password}"}


#DELETE
@app.route('/delete/<username>',methods=['DELETE'])
def delete(username):
    return {"msg":f"user {username}deleted successfully"}
   


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, debug=True)
 