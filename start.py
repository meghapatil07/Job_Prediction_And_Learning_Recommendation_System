#!/usr/bin/env python3
"""
CareerPath AI - Quick Start Script
Launches the integrated job prediction and roadmap application
"""

import subprocess
import sys
import webbrowser
import time

def main():
    """Launch the CareerPath AI application"""
    print("=" * 60)
    print("🎯 CareerPath AI - Smart Job Role Predictor")
    print("🤖 With AI-Powered Career Roadmaps")
    print("=" * 60)
    print()
    print("🚀 Starting application...")
    print("📍 URL: http://localhost:8501")
    print()
    print("💡 Features:")
    print("   ✅ Job Role Prediction based on your skills")
    print("   ✅ AI-Generated Career Roadmaps")
    print("   ✅ 3 Related Career Path Suggestions")
    print("   ✅ Project Ideas & Learning Resources")
    print("   ✅ Download all generated content")
    print()
    print("⚠️  Press Ctrl+C to stop the application")
    print("=" * 60)
    print()
    
    try:
        # Start the Streamlit application
        print("🌐 Opening application in browser...")
        
        # Start Streamlit in background and open browser
        process = subprocess.Popen([
            sys.executable, "-m", "streamlit", "run", "ui.py", 
            "--server.port", "8501",
            "--server.headless", "false",
            "--browser.gatherUsageStats", "false"
        ])
        
        # Wait a moment for the server to start
        time.sleep(3)
        
        print("✅ Application is running!")
        print("🔗 If browser didn't open, visit: http://localhost:8501")
        print()
        print("📝 Quick Start Guide:")
        print("   1. Register an account or use Demo Mode")
        print("   2. Fill in your skills and preferences")
        print("   3. Get your job role prediction")
        print("   4. Click 'Generate AI Roadmap' for detailed guidance")
        print()
        
        # Keep the process running
        process.wait()
        
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down application...")
        try:
            process.terminate()
        except:
            pass
        print("👋 Thank you for using CareerPath AI!")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        print("💡 Try running manually: streamlit run ui.py")
        sys.exit(1)

if __name__ == "__main__":
    main() 