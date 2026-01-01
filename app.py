from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    
    hasil = None
    
    if request.method == 'POST':
        
        username = request.form.get('input_user')
        password = request.form.get('input_password')
        role = request.form.get('input_role')
        
        hasil = {
            "nama": username,
            "sandi": password,
            "jabatan": role
        }
    return render_template('index.html', data=hasil)

if __name__ == '__main__':
    app.run(debug=True)