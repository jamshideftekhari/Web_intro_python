"""
Simple Flask Web Application - Educational Example
This demonstrates the basics of building a web application with Flask.
"""

from flask import Flask, render_template, request, redirect, url_for

# Create a Flask application instance
app = Flask(__name__)

# Route 1: Home page
# The @app.route decorator maps a URL path to a Python function
@app.route('/')
def home():
    """
    Home page route - accessed at http://localhost:5000/
    """
    return render_template('home.html', title='Home')

# Route 2: About page
@app.route('/about')
def about():
    """
    About page route - accessed at http://localhost:5000/about
    """
    return render_template('about.html', title='About')

# Route 3: Contact page with GET and POST methods
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """
    Contact page route - demonstrates handling form submissions
    GET: Display the contact form
    POST: Process the submitted form data
    """
    if request.method == 'POST':
        # Get form data
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        # In a real application, you would save this to a database
        # or send an email. For now, we'll just display a success message.
        return render_template('contact.html',
                             title='Contact',
                             success=True,
                             name=name)

    # If GET request, just show the form
    return render_template('contact.html', title='Contact', success=False)

# Route 4: Dynamic route with URL parameter
@app.route('/greet/<name>')
def greet(name):
    """
    Dynamic route example - accessed at http://localhost:5000/greet/YourName
    The <name> part captures whatever is in the URL
    """
    return render_template('greet.html', title='Greetings', name=name)

# Error handler for 404 (Page Not Found)
@app.errorhandler(404)
def page_not_found(e):
    """
    Custom 404 error page
    """
    return render_template('404.html', title='Page Not Found'), 404

# Run the application
if __name__ == '__main__':
    # debug=True enables auto-reload and provides detailed error messages
    # Set to False in production
    app.run(debug=True, host='0.0.0.0', port=5000)
