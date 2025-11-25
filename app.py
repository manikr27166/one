from flask import Flask,request,redirect,url_for,render_template,make_response

app = Flask(__name__)

userdata = {}

# HOME
@app.route('/')
def home():
    return render_template('welcome.html')


# REGISTER
@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        username = request.form.get('uname')
        useremail = request.form.get('uemail')
        userpassword = request.form.get('upassword')

        if username not in userdata:
            userdata[username] = {'email': useremail, 'password': userpassword, 'sports': {} }
            return redirect(url_for('login'))
        else:
            return 'username already existed'
    else:
        return render_template('register.html')


# LOGIN
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        login_username=request.form.get('name')
        login_password=request.form.get('password')

        if login_username in userdata:
            if userdata[login_username]['password']==login_password:
                resp=make_response(redirect(url_for('dashboard')))
                resp.set_cookie('userdata',login_username)
                return resp
            else:
                return 'password wrong'
        else:
            return 'username wrong'
    else:
        return render_template('login.html')


# DASHBOARD
@app.route('/dashboard')
def dashboard():
    if request.cookies.get('userdata'):
        username=request.cookies.get('userdata')
        return render_template('dashboard.html',username=username)
    else:
        return redirect(url_for('login'))


# ADD SPORT
@app.route('/add_sport',methods=['GET','POST'])
def add_sport():
    if request.cookies.get('userdata'):
        username=request.cookies.get('userdata')
        user_sports = userdata[username]['sports']

        if request.method=='POST':
            sportname = request.form.get('sport_name')
            no_of_players = request.form.get('players')
            sport_type = request.form.get('type')
            country = request.form.get('country')
            description = request.form.get('description')

            if sportname not in user_sports:
                user_sports[sportname] = {'players':no_of_players, 'type':sport_type,
                    'country':country, 'desc':description }
                return render_template('add_sport_s.html',sportname=sportname)
            else:
                return render_template('already_add.html',sportname=sportname)
        else:
            return render_template('add_sport.html')
    else:
        return redirect(url_for('login'))


# VIEW SPORTS
@app.route('/view')
def view():
    if request.cookies.get('userdata'):
        username=request.cookies.get('userdata')
        return render_template('view_sport.html', sports=userdata[username]['sports'])
    else:
        return redirect(url_for('login'))


# UPDATE SPORT
@app.route('/updatesport', methods=['GET','POST'])
def updatesport():
    if request.cookies.get('userdata'):
        username=request.cookies.get('userdata')
        user_sports = userdata[username]['sports']

        if request.method == 'POST':
            sportname = request.form.get('update_sport_name')
            
            if sportname in user_sports:
                user_sports[sportname]['players'] = request.form.get('uplayers')
                user_sports[sportname]['type'] = request.form.get('utype')
                user_sports[sportname]['country'] = request.form.get('ucountry')
                user_sports[sportname]['desc'] = request.form.get('udescription')

                return render_template('update_sport_s.html', sportname=sportname)
            else:
                return f"{sportname} does not exist."
        else:
            return render_template('update_sport.html')
    else:
        return redirect(url_for('login'))


# DELETE SPORT
@app.route('/deletesport',methods=['GET','POST'])
def deletesport():
    if request.cookies.get('userdata'):
        username=request.cookies.get('userdata')
        user_sports = userdata[username]['sports']

        if request.method == 'POST':
            sportname = request.form.get('sport_name')

            if sportname in user_sports:
                user_sports.pop(sportname)
                return redirect(url_for('view'))
            else:
                return f'{sportname} not in list'
        else:
            return render_template('delete_sport.html')
    else:
        return redirect(url_for('login'))


# DELETE ACCOUNT
@app.route('/delete')
def delete():
    if request.cookies.get('userdata'):
        username = request.cookies.get('userdata')
        userdata.pop(username)
        resp = make_response(redirect(url_for('home')))
        resp.delete_cookie('userdata')
        return resp
    else:
        return redirect(url_for('login'))


# LOGOUT
@app.route('/logout')
def logout():
    if request.cookies.get('userdata'):
        resp = make_response(redirect(url_for('register')))
        resp.delete_cookie('userdata')
        return resp
    else:
        return redirect(url_for('login'))


app.run(use_reloader=True, debug=True)
