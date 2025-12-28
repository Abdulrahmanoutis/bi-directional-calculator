#!/usr/bin/env python3
"""
Setup script for Intelligent Calculator project
"""

import os
import sys
import subprocess

def check_python_version():
    """Check if Python version is compatible"""
    print("🔍 Checking Python version...")
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def install_dependencies():
    """Install required Python packages"""
    print("\n📦 Installing dependencies...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def create_database_directory():
    """Create database directory if it doesn't exist"""
    print("\n🗄️  Setting up database...")
    
    db_dir = os.path.join(os.path.dirname(__file__), 'database')
    
    if not os.path.exists(db_dir):
        os.makedirs(db_dir)
        print("✅ Database directory created")
    else:
        print("✅ Database directory already exists")
    
    return True

def run_tests():
    """Run test suite"""
    print("\n🧪 Running tests...")
    
    if os.path.exists('test_arithmetic.py'):
        try:
            subprocess.check_call([sys.executable, 'test_arithmetic.py'])
            print("✅ Tests completed successfully")
        except subprocess.CalledProcessError:
            print("⚠️  Some tests failed")
    else:
        print("⚠️  Test file not found")
    
    return True

def print_next_steps():
    """Print next steps for the user"""
    print("\n" + "="*50)
    print("🚀 SETUP COMPLETE!")
    print("="*50)
    print("\nNext steps:")
    print("1. Start the server:")
    print("   python app.py")
    print("\n2. Open your browser to:")
    print("   http://localhost:5000")
    print("\n3. To test arithmetic:")
    print("   python test_arithmetic.py")
    print("\n4. Common operations:")
    print("   • Type numbers: '123' → see words")
    print("   • Type words: 'two hundred' → see number")
    print("   • Do math: '200 + three hundred' → see result")
    print("   • Use Nigerian currency: '500 naira' → see conversion")
    print("\nNeed help? Check README.md for more details")

def main():
    """Main setup function"""
    print("="*50)
    print("Intelligent Calculator - Setup")
    print("="*50)
    
    steps = [
        ("Python version check", check_python_version),
        ("Install dependencies", install_dependencies),
        ("Setup database", create_database_directory),
        ("Run tests", run_tests),
    ]
    
    all_passed = True
    
    for step_name, step_func in steps:
        print(f"\n[{step_name}]")
        if not step_func():
            all_passed = False
            print(f"❌ {step_name} failed")
            break
    
    if all_passed:
        print_next_steps()
    else:
        print("\n❌ Setup failed. Please check the errors above.")
        sys.exit(1)

if __name__ == "__main__":
    main()