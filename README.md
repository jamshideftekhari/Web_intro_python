# Introduction to Web Applications with Python Flask

A comprehensive educational resource for learning Python programming and web development with Flask.

## Overview

This project is designed as a complete teaching resource that takes students from Python basics through web application development with Flask. It includes installation guides, Python fundamentals, hands-on exercises, and a fully-functional Flask web application.

## Learning Path

This course is structured in three parts:

### Part 1: Python Installation
**Start here if Python is not installed**
- [PYTHON_INSTALLATION.md](PYTHON_INSTALLATION.md) - Complete installation guide for Windows, macOS, and Linux
- Learn about Python, pip, and virtual environments
- Verify your installation is working correctly

### Part 2: Python Programming Basics
**Learn Python fundamentals before web development**
- [PYTHON_BASICS.md](PYTHON_BASICS.md) - Comprehensive Python tutorial
- [python_demo.py](python_demo.py) - Interactive demonstration of Python concepts
- [python_exercises.py](python_exercises.py) - Hands-on practice exercises with solutions

**Topics covered:**
- Variables and data types
- Operators and expressions
- Lists, dictionaries, and data structures
- Control flow (if/else, loops)
- Functions
- File operations
- Object-oriented programming
- Modules and packages

### Part 3: Flask Web Development
**Build web applications with Flask**
- This README - Flask web application tutorial
- Complete working Flask application with examples
- Routing, templates, forms, and more

## Project Structure

```
Web_intro_python/
│
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
│
├── templates/              # HTML templates
│   ├── base.html          # Base template (used by all pages)
│   ├── home.html          # Home page
│   ├── about.html         # About page
│   ├── contact.html       # Contact form page
│   ├── greet.html         # Dynamic route example
│   └── 404.html           # Custom error page
│
└── static/                 # Static files (CSS, JS, images)
    └── css/
        └── style.css      # Stylesheet
```

## Prerequisites

Before starting this Flask tutorial, you should have:

- **Python 3.7 or higher** installed
- **pip** (Python package manager) installed
- **Basic Python knowledge** (variables, functions, loops, etc.)

**New to Python?** See [PYTHON_INSTALLATION.md](PYTHON_INSTALLATION.md) for installation instructions and [PYTHON_BASICS.md](PYTHON_BASICS.md) to learn Python fundamentals first.

## Flask Application Setup

### Step 1: Create a Virtual Environment (Recommended)

**On Windows (Command Prompt - Recommended):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**On Windows (PowerShell):**
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```
*Note: If you get an error about script execution, see [PYTHON_INSTALLATION.md](PYTHON_INSTALLATION.md#solution-1-run-powershell-as-administrator) or use Command Prompt instead.*

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

### Step 4: Access the Application

Open your web browser and navigate to:
- **Home:** http://localhost:5000/
- **About:** http://localhost:5000/about
- **Contact:** http://localhost:5000/contact
- **Dynamic Greeting:** http://localhost:5000/greet/YourName

## Key Concepts Demonstrated

### 1. Routing

Flask uses decorators to map URLs to Python functions:

```python
@app.route('/')
def home():
    return render_template('home.html')
```

- **Static routes:** `/`, `/about`, `/contact`
- **Dynamic routes:** `/greet/<name>` - captures URL parameters
- **Multiple HTTP methods:** Contact page handles both GET and POST

### 2. Templates (Jinja2)

Templates allow you to generate dynamic HTML:

- **Template inheritance:** `base.html` provides a common structure
- **Variables:** `{{ variable_name }}` displays Python variables in HTML
- **Control structures:** `{% if %}`, `{% for %}`, etc.
- **URL generation:** `{{ url_for('function_name') }}` creates links

Example:
```html
{% extends "base.html" %}

{% block content %}
    <h1>Hello, {{ name }}!</h1>
{% endblock %}
```

### 3. Static Files

CSS, JavaScript, and images are served from the `static/` folder:

```html
<link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
```

### 4. Form Handling

The contact page demonstrates form processing:

```python
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        # Process the form data
        return render_template('contact.html', success=True, name=name)
    return render_template('contact.html', success=False)
```

### 5. Error Handling

Custom error pages improve user experience:

```python
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404
```

## Features Included

1. **Home Page** - Introduction and overview
2. **About Page** - Educational content explaining Flask concepts
3. **Contact Page** - Form submission example
4. **Dynamic Greeting** - URL parameter demonstration
5. **Custom 404 Page** - Error handling
6. **Responsive Design** - Mobile-friendly CSS
7. **Navigation Bar** - Consistent navigation across pages

## Teaching Points

### For Instructors:

This example is structured to teach students:

1. **The Request-Response Cycle:**
   - Client sends HTTP request
   - Flask routes the request to a function
   - Function processes and returns a response
   - Template engine renders HTML
   - Server sends response back to client

2. **MVC Pattern (Model-View-Controller):**
   - **Model:** Data handling (not implemented, but can be extended with databases)
   - **View:** Templates (HTML files)
   - **Controller:** Route functions in `app.py`

3. **Separation of Concerns:**
   - HTML for structure (templates/)
   - CSS for styling (static/css/)
   - Python for logic (app.py)

4. **Web Development Fundamentals:**
   - HTTP methods (GET, POST)
   - Status codes (200, 404)
   - URL routing
   - Form data processing

### For Students:

**Before starting Flask, make sure you:**
1. Have completed [PYTHON_BASICS.md](PYTHON_BASICS.md) and understand:
   - Variables, functions, and loops
   - Lists and dictionaries
   - Classes and objects
2. Have tried [python_demo.py](python_demo.py)
3. Have practiced with [python_exercises.py](python_exercises.py)

**Then work through Flask in this order:**

1. **Start with `app.py`:**
   - Understand how routes are defined
   - See how data is passed to templates
   - Learn about HTTP methods

2. **Examine `templates/base.html`:**
   - Understand template inheritance
   - Learn about blocks and extending templates

3. **Review other templates:**
   - See how templates extend the base
   - Understand template variables and logic

4. **Study `static/css/style.css`:**
   - Learn how styling is applied
   - Understand responsive design

5. **Experiment:**
   - Add a new route
   - Create a new template
   - Modify the styling
   - Add new form fields

## Extending This Project

### Easy Extensions:

1. **Add a new page:**
   - Create a route in `app.py`
   - Create a template in `templates/`
   - Add navigation link in `base.html`

2. **Style modifications:**
   - Edit `static/css/style.css`
   - Try different colors, fonts, layouts

3. **Add more form fields:**
   - Modify `contact.html`
   - Update the contact route to process new fields

### Advanced Extensions:

1. **Database Integration:**
   - Add SQLAlchemy for database support
   - Store contact form submissions

2. **User Authentication:**
   - Implement login/logout functionality
   - Use Flask-Login extension

3. **RESTful API:**
   - Add API endpoints
   - Return JSON responses

4. **Deployment:**
   - Deploy to Heroku, PythonAnywhere, or AWS
   - Configure production settings

## Common Issues and Solutions

### Issue: Module not found error
**Solution:** Make sure you've activated your virtual environment and installed dependencies

### Issue: Port already in use
**Solution:** Change the port in `app.py`: `app.run(debug=True, port=5001)`

### Issue: Template not found
**Solution:** Ensure templates are in the `templates/` folder and filenames are correct

### Issue: CSS not loading
**Solution:** Check that static files are in `static/css/` and you're using `url_for()` correctly

## Development Tips

1. **Debug Mode:** Keep `debug=True` during development for automatic reloading
2. **Virtual Environment:** Always use a virtual environment for Python projects
3. **Git:** Consider using version control to track changes
4. **Comments:** Read the comments in `app.py` for detailed explanations

## Learning Resources

### Python Resources
- **Official Python Tutorial:** https://docs.python.org/3/tutorial/
- **Python for Beginners:** https://www.python.org/about/gettingstarted/
- **Real Python:** https://realpython.com/

### Flask Resources
- **Official Flask Documentation:** https://flask.palletsprojects.com/
- **Jinja2 Documentation:** https://jinja.palletsprojects.com/
- **Flask Mega-Tutorial:** https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world

### Web Development Resources
- **MDN Web Docs (HTML/CSS):** https://developer.mozilla.org/
- **W3Schools:** https://www.w3schools.com/

## License

This project is created for educational purposes and is free to use and modify.

## Questions and Feedback

This is a teaching tool designed to be modified and experimented with. Encourage students to:
- Break things and fix them
- Add their own features
- Ask questions about how it works
- Share their modifications

---

## Quick Reference: All Files

### Documentation Files
- **README.md** - This file, Flask tutorial overview
- **PYTHON_INSTALLATION.md** - How to install Python and pip
- **PYTHON_BASICS.md** - Python programming fundamentals

### Python Learning Files
- **python_demo.py** - Interactive Python demonstration (run this!)
- **python_exercises.py** - Practice exercises with solutions

### Flask Application Files
- **app.py** - Main Flask application
- **requirements.txt** - Python package dependencies
- **templates/** - HTML templates (Jinja2)
  - base.html - Base template for all pages
  - home.html - Homepage
  - about.html - About page with Flask concepts
  - contact.html - Contact form example
  - greet.html - Dynamic route example
  - 404.html - Custom error page
- **static/css/** - Stylesheets
  - style.css - Main stylesheet

### Getting Started Checklist

- [ ] Install Python ([PYTHON_INSTALLATION.md](PYTHON_INSTALLATION.md))
- [ ] Verify installation works
- [ ] Read Python basics ([PYTHON_BASICS.md](PYTHON_BASICS.md))
- [ ] Run python_demo.py
- [ ] Complete python_exercises.py
- [ ] Set up virtual environment
- [ ] Install Flask (pip install -r requirements.txt)
- [ ] Run Flask app (python app.py)
- [ ] Explore the web application
- [ ] Modify and experiment!

---

**Happy Learning!** 🚀
