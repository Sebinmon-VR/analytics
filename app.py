from flask import Flask, render_template, jsonify
from read import read_excel_file
from functions import *
import pandas as pd
from flask import request

app = Flask(__name__)

# File path configuration
file_path = r"C:\Users\ansha\OneDrive - HAMDAZ TECHNOLOGIES\test db.xlsx"
dataframe = None
# -------------------------------------------------------------------------------------------------
df= read_excel_file(file_path)
userslist = get_unique_users(df)




# -------------------------------------------------------------------------------------------------

@app.route('/' , methods=['GET' , 'POST'])
def index():
    if request.method == 'POST':
        selected_user = request.form.get('user')
        user_analytics = get_user_analytics(df, selected_user)
        

        
        return render_template('users_analytics.html', users=userslist, analytics=user_analytics )


    return render_template('index.html', users=userslist , analytics= get_overall_analytics(df) )





if __name__ == "__main__":
    app.run(debug=True)
    