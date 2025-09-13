from flask import Flask,render_template,request

app=Flask(__name__)

@app.route('/',methods=['GET'])
def home():
    return render_template('form.html')


@app.route('/upload',methods=['POST'])
def getdata():
    request.files
    file=request.files['File']
    print("this it con" ,request.files)
    print("this " ,file)
    path="userfile/"+file.filename
    file.save(path)
    return "Received File"



if __name__=='__main__':
    app.run(debug=True)