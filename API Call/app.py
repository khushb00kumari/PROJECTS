from flask import Flask, render_template, request
import requests

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def search_user():
    user_data = None
    
    if request.method == "POST":
        
        user_id = request.form.get("user_id")
        
         
        url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
        
        
        response = requests.get(url)
        
       
        if response.status_code == 200:
            user_data = response.json()
            
    
    return render_template(
        "index.html",
        user=user_data
    )
app.run(debug=True)






