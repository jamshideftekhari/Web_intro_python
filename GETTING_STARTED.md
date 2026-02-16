# Getting Started Guide

Quick start guide for students learning Python and Flask.

---

## Step-by-Step Instructions

### Phase 1: Install Python (30 minutes)

1. **Install Python**
   - Go to https://python.org/downloads/
   - Download Python 3.11 or later
   - **IMPORTANT (Windows):** Check "Add Python to PATH" during installation
   - Verify: Open Command Prompt and run `python --version`

2. **Verify pip**
   - Run: `pip --version`
   - If this doesn't work, see [PYTHON_INSTALLATION.md](PYTHON_INSTALLATION.md)

**Detailed instructions:** [PYTHON_INSTALLATION.md](PYTHON_INSTALLATION.md)

---

### Phase 2: Learn Python Basics (2-4 hours)

1. **Read the tutorial**
   - Open [PYTHON_BASICS.md](PYTHON_BASICS.md)
   - Read through all sections
   - Try the code examples in Python shell or IDLE

2. **Run the demo**
   ```bash
   python python_demo.py
   ```
   - This demonstrates all Python concepts
   - Read the output carefully
   - Review the code to understand how it works

3. **Practice exercises**
   ```bash
   python python_exercises.py
   ```
   - Try to solve each exercise
   - Solutions are at the bottom
   - Don't peek until you've tried!

**Topics you should understand before Flask:**
- Variables and data types
- Lists and dictionaries
- If statements and loops
- Functions
- Basic file operations
- Classes (basic understanding)

---

### Phase 3: Flask Web Development (2-3 hours)

1. **Create virtual environment**

   **Windows (Command Prompt - Easiest):**
   ```cmd
   python -m venv venv
   venv\Scripts\activate.bat
   ```

   **macOS/Linux:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   You should see `(venv)` in your prompt.

2. **Install Flask**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   - Go to: http://localhost:5000
   - Explore all the pages
   - Try the contact form
   - Try: http://localhost:5000/greet/YourName

5. **Study the code**
   - Read `app.py` - Understand routes
   - Read `templates/base.html` - Template inheritance
   - Read `templates/home.html` - How templates extend base
   - Read `static/css/style.css` - Styling

6. **Experiment**
   - Add a new route in `app.py`
   - Create a new template
   - Modify the CSS
   - Break things and fix them!

---

## Common Issues and Solutions

### Python not recognized (Windows)
**Problem:** `python` command not found
**Solution:**
1. Reinstall Python and check "Add Python to PATH"
2. OR manually add to PATH (see PYTHON_INSTALLATION.md)

### Cannot activate virtual environment (Windows PowerShell)
**Problem:** Script execution error
**Solution:** Use Command Prompt instead of PowerShell, OR see PYTHON_INSTALLATION.md for PowerShell fix

### Module not found: Flask
**Problem:** Flask not installed
**Solution:**
```bash
# Make sure virtual environment is activated (you see (venv))
pip install Flask
# OR
pip install -r requirements.txt
```

### Port already in use
**Problem:** Another app is using port 5000
**Solution:** Edit `app.py`, change the last line to:
```python
app.run(debug=True, port=5001)
```
Then visit http://localhost:5001

---

## Learning Checklist

### Python Basics
- [ ] Python and pip installed and working
- [ ] Can run Python from command line
- [ ] Understand variables and data types
- [ ] Understand lists and dictionaries
- [ ] Understand if/else statements
- [ ] Understand for and while loops
- [ ] Can write and call functions
- [ ] Understand basic classes and objects
- [ ] Completed python_demo.py
- [ ] Completed python_exercises.py

### Flask Web Development
- [ ] Created virtual environment
- [ ] Activated virtual environment
- [ ] Installed Flask
- [ ] Successfully ran app.py
- [ ] Accessed app in browser
- [ ] Understand routing
- [ ] Understand templates
- [ ] Understand template inheritance
- [ ] Understand form handling
- [ ] Understand static files
- [ ] Created a custom route
- [ ] Modified a template
- [ ] Changed CSS styling

---

## Quick Command Reference

### Windows (Command Prompt)
```cmd
# Check Python version
python --version

# Check pip version
pip --version

# Run Python file
python filename.py

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate.bat

# Deactivate virtual environment
deactivate

# Install packages
pip install package_name

# Install from requirements.txt
pip install -r requirements.txt

# Run Flask app
python app.py
```

### macOS/Linux
```bash
# Check Python version
python3 --version

# Check pip version
pip3 --version

# Run Python file
python3 filename.py

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Deactivate virtual environment
deactivate

# Install packages
pip install package_name

# Install from requirements.txt
pip install -r requirements.txt

# Run Flask app
python app.py
```

---

## What to Learn Next

After completing this course, consider:

1. **Database Integration**
   - Learn SQLAlchemy
   - Connect Flask to databases
   - Store and retrieve data

2. **User Authentication**
   - Flask-Login extension
   - Password hashing
   - Session management

3. **Forms with Validation**
   - Flask-WTF extension
   - Form validation
   - CSRF protection

4. **REST APIs**
   - Create JSON endpoints
   - API design
   - Flask-RESTful

5. **Deployment**
   - Deploy to Heroku
   - Or PythonAnywhere
   - Production configuration

6. **Frontend Frameworks**
   - Learn JavaScript
   - React, Vue, or Angular
   - Build modern web apps

---

## File Overview

| File | Purpose | When to Use |
|------|---------|-------------|
| PYTHON_INSTALLATION.md | How to install Python | Start here if Python not installed |
| PYTHON_BASICS.md | Python tutorial | Learn Python fundamentals |
| python_demo.py | Python demonstration | Run to see Python in action |
| python_exercises.py | Practice exercises | Practice Python skills |
| README.md | Flask tutorial | Learn Flask after Python basics |
| app.py | Flask application | Main Flask code |
| requirements.txt | Package list | Install Flask dependencies |
| templates/ | HTML files | Web page templates |
| static/ | CSS files | Styling |

---

## Tips for Success

1. **Don't skip Python basics** - Flask requires Python knowledge
2. **Type code yourself** - Don't just copy/paste
3. **Make mistakes** - Breaking things helps you learn
4. **Read error messages** - They tell you what's wrong
5. **Experiment** - Try changing things to see what happens
6. **Ask questions** - If stuck, ask your instructor
7. **Use version control** - Learn Git to track your changes
8. **Build projects** - Apply what you learn to real projects

---

## Help and Resources

### When You're Stuck

1. Read the error message carefully
2. Check the relevant documentation file
3. Search for the error online
4. Ask your instructor
5. Review the code comments

### Useful Websites

- **Python Docs:** https://docs.python.org/3/
- **Flask Docs:** https://flask.palletsprojects.com/
- **Stack Overflow:** https://stackoverflow.com/
- **Real Python:** https://realpython.com/
- **W3Schools:** https://www.w3schools.com/

---

**You're ready to start! Begin with Phase 1: Install Python**

Good luck and happy coding! 🐍🚀
