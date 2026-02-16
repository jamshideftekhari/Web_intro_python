# Installing Python and pip

A complete guide for installing Python and pip on Windows, macOS, and Linux.

---

## Table of Contents
- [What is Python?](#what-is-python)
- [What is pip?](#what-is-pip)
- [Installation on Windows](#installation-on-windows)
- [Installation on macOS](#installation-on-macos)
- [Installation on Linux](#installation-on-linux)
- [Verifying Installation](#verifying-installation)
- [Troubleshooting](#troubleshooting)

---

## What is Python?

Python is a high-level, interpreted programming language known for:
- **Easy to learn** - Clear, readable syntax
- **Versatile** - Used for web development, data science, automation, AI, and more
- **Large community** - Extensive libraries and frameworks
- **Cross-platform** - Works on Windows, macOS, and Linux

## What is pip?

**pip** (Pip Installs Packages) is Python's package manager:
- Installs third-party libraries and frameworks
- Manages package dependencies
- Comes bundled with Python 3.4+

---

## Installation on Windows

### Step 1: Download Python

1. Visit the official Python website: https://www.python.org/downloads/
2. Click the **"Download Python 3.x.x"** button (latest version)
3. The download will start automatically

### Step 2: Run the Installer

1. **IMPORTANT:** Check the box **"Add Python to PATH"** at the bottom
   - This allows you to run Python from any command prompt

2. Click **"Install Now"** for default installation
   - Or click **"Customize installation"** for advanced options

3. Wait for installation to complete

4. Click **"Close"** when finished

### Step 3: Verify Installation

1. Open **Command Prompt**:
   - Press `Windows + R`
   - Type `cmd` and press Enter

2. Check Python version:
   ```cmd
   python --version
   ```

   Should display: `Python 3.x.x`

3. Check pip version:
   ```cmd
   pip --version
   ```

   Should display: `pip 23.x.x from ...`

### If Python is Not Recognized

If you forgot to check "Add Python to PATH":

**Option 1: Reinstall Python**
- Uninstall Python from Control Panel
- Reinstall and check "Add Python to PATH"

**Option 2: Add to PATH Manually**
1. Search for "Environment Variables" in Windows
2. Click "Environment Variables"
3. Under "System Variables", find "Path"
4. Click "Edit"
5. Click "New" and add:
   - `C:\Users\YourUsername\AppData\Local\Programs\Python\Python3xx`
   - `C:\Users\YourUsername\AppData\Local\Programs\Python\Python3xx\Scripts`
6. Click OK and restart Command Prompt

---

## Installation on macOS

### Method 1: Official Installer (Recommended for Beginners)

1. Visit https://www.python.org/downloads/
2. Download the macOS installer
3. Open the downloaded `.pkg` file
4. Follow the installation wizard
5. Enter your password when prompted

### Method 2: Using Homebrew (Recommended for Developers)

1. Install Homebrew (if not already installed):
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

2. Install Python:
   ```bash
   brew install python
   ```

3. Homebrew automatically installs pip with Python

### Verify Installation

Open **Terminal** and run:

```bash
python3 --version
pip3 --version
```

**Note:** On macOS, use `python3` and `pip3` (not just `python` and `pip`)

---

## Installation on Linux

### Ubuntu/Debian

Python 3 is usually pre-installed. To verify:

```bash
python3 --version
```

If not installed:

```bash
sudo apt update
sudo apt install python3 python3-pip
```

### Fedora

```bash
sudo dnf install python3 python3-pip
```

### Arch Linux

```bash
sudo pacman -S python python-pip
```

### Verify Installation

```bash
python3 --version
pip3 --version
```

---

## Verifying Installation

After installation, verify everything works:

### Windows

```cmd
python --version
pip --version
python -c "print('Hello, Python!')"
```

### macOS/Linux

```bash
python3 --version
pip3 --version
python3 -c "print('Hello, Python!')"
```

### Expected Output

```
Python 3.11.x
pip 23.x.x from ...
Hello, Python!
```

---

## Upgrading pip

It's good practice to upgrade pip to the latest version:

### Windows
```cmd
python -m pip install --upgrade pip
```

### macOS/Linux
```bash
python3 -m pip install --upgrade pip
```

---

## Installing Packages with pip

Once pip is installed, you can install packages:

### Install a Single Package
```bash
pip install package_name
```

### Install from requirements.txt
```bash
pip install -r requirements.txt
```

### Install Specific Version
```bash
pip install package_name==1.2.3
```

### List Installed Packages
```bash
pip list
```

### Uninstall a Package
```bash
pip uninstall package_name
```

---

## Python Virtual Environments

Virtual environments isolate project dependencies. This is a best practice!

### Why Use Virtual Environments?

- Different projects can use different package versions
- Keeps your global Python installation clean
- Makes projects portable and reproducible

### Creating a Virtual Environment

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### When Activated

Your prompt will show `(venv)`:
```
(venv) C:\Users\YourName\project>
```

### Deactivating

```bash
deactivate
```

---

## Troubleshooting

### Issue: "Python is not recognized as an internal or external command"

**Solution:**
- Python is not in your PATH
- See [If Python is Not Recognized](#if-python-is-not-recognized) above

### Issue: "pip is not recognized"

**Solution:**
```cmd
python -m pip --version
```
If this works, use `python -m pip` instead of just `pip`

### Issue: Multiple Python Versions Installed

**Windows:**
- Use Python Launcher: `py -3.11` or `py -3.10`
- Check all versions: `py --list`

**macOS/Linux:**
- Specify version: `python3.11` or `python3.10`
- Check installed: `ls /usr/bin/python*`

### Issue: Permission Denied (macOS/Linux)

**Solution:**
Don't use `sudo` with pip in virtual environments. If you must install globally:
```bash
pip3 install --user package_name
```

### Issue: SSL Certificate Error

**Solution:**
Update certificates:
- **macOS:** Run `/Applications/Python 3.x/Install Certificates.command`
- **Windows:** Update Python to the latest version

---

## Quick Reference

### Common Commands

| Task | Windows | macOS/Linux |
|------|---------|-------------|
| Check Python version | `python --version` | `python3 --version` |
| Check pip version | `pip --version` | `pip3 --version` |
| Run Python | `python` | `python3` |
| Install package | `pip install package` | `pip3 install package` |
| Create virtual env | `python -m venv venv` | `python3 -m venv venv` |
| Activate virtual env | `venv\Scripts\activate` | `source venv/bin/activate` |
| Deactivate virtual env | `deactivate` | `deactivate` |

---

## Next Steps

Once Python and pip are installed:

1. **Learn Python Basics** - See [PYTHON_BASICS.md](PYTHON_BASICS.md)
2. **Try the Python Demo** - See [python_demo.py](python_demo.py)
3. **Start Flask Development** - See [README.md](README.md)

---

## Additional Resources

- **Official Python Tutorial:** https://docs.python.org/3/tutorial/
- **Python Package Index (PyPI):** https://pypi.org/
- **Real Python Tutorials:** https://realpython.com/
- **Python for Beginners:** https://www.python.org/about/gettingstarted/

---

**You're now ready to start programming with Python!** 🐍
