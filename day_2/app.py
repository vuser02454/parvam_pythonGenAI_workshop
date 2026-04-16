from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    # Render the Invitation Page
    return render_template('home.html')

@app.route('/contact', methods=['GET'])
def contact():
    # Render the Contact Form Page
    return render_template('contact.html')

@app.route('/submit', methods=['POST'])
def submit():
    # Handle form submission
    email = request.form.get('email')
    password = request.form.get('password')
    
    # Print the output to the terminal/console
    print("\n" + "="*40)
    print("      NEW FORM SUBMISSION RECEIVED")
    print("="*40)
    print(f"  EMAIL:    {email}")
    print(f"  PASSWORD: {password}")
    print("="*40 + "\n")
    
    # Return a simple thank you or redirect
    return "<h1>Success! Information displayed in terminal.</h1><p><a href='/'>Return Home</a></p>"

if __name__ == '__main__':
    app.run(debug=True)