#!/usr/bin/env python3
"""
Run both backend and frontend simultaneously.
Cross-platform script using subprocess.
"""

import subprocess
import sys
import os
import time
import signal
import platform

def check_dependencies():
    """Check if required dependencies are available."""
    print("Checking dependencies...")
    
    # Check Python
    try:
        result = subprocess.run(["python", "--version"], capture_output=True, text=True)
        print(f"  [OK] Python: {result.stdout.strip()}")
    except FileNotFoundError:
        print("  [ERROR] Python not found")
        return False
    
    # Check Node.js
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True)
        print(f"  [OK] Node.js: {result.stdout.strip()}")
    except FileNotFoundError:
        print("  [ERROR] Node.js not found")
        return False
    
    # Check npm
    try:
        result = subprocess.run(["npm", "--version"], capture_output=True, text=True)
        print(f"  [OK] npm: {result.stdout.strip()}")
    except FileNotFoundError:
        print("  [ERROR] npm not found")
        return False
    
    return True

def install_frontend_deps():
    """Install frontend dependencies if needed."""
    frontend_dir = os.path.join("frontend-react")
    node_modules = os.path.join(frontend_dir, "node_modules")
    
    if not os.path.exists(node_modules):
        print("\n[WARNING] Frontend dependencies not installed.")
        print("Installing frontend dependencies...")
        os.chdir(frontend_dir)
        subprocess.run(["npm", "install"], check=True)
        os.chdir("..")
        print("[OK] Frontend dependencies installed\n")

def main():
    """Start both backend and frontend."""
    print("=" * 50)
    print("Starting CBNI Development Environment")
    print("=" * 50)
    print()
    
    if not check_dependencies():
        print("\n[ERROR] Missing required dependencies")
        sys.exit(1)
    
    install_frontend_deps()
    
    # Store process references for cleanup
    processes = []
    
    def cleanup(signum=None, frame=None):
        """Clean up processes on exit."""
        print("\n\nStopping servers...")
        for proc in processes:
            try:
                proc.terminate()
                proc.wait(timeout=5)
            except:
                try:
                    proc.kill()
                except:
                    pass
        sys.exit(0)
    
    # Register signal handlers
    signal.signal(signal.SIGINT, cleanup)
    signal.signal(signal.SIGTERM, cleanup)
    
    try:
        # Start backend
        print("Starting Backend Server (Port 8000)...")
        backend_proc = subprocess.Popen(
            [sys.executable, "server/app.py", "--local-only", "--port", "8000"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        processes.append(backend_proc)
        
        # Wait a moment for backend to start
        time.sleep(2)
        
        # Start frontend
        print("Starting Frontend Dev Server (Port 3000)...")
        frontend_dir = os.path.join("frontend-react")
        frontend_proc = subprocess.Popen(
            ["npm", "run", "dev"],
            cwd=frontend_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        processes.append(frontend_proc)
        
        print()
        print("=" * 50)
        print("Servers Started!")
        print("=" * 50)
        print("Backend API:  http://localhost:8000")
        print("Frontend App: http://localhost:3000")
        print()
        print("Press Ctrl+C to stop both servers")
        print("=" * 50)
        print()
        
        # Stream output from both processes
        import select
        import threading
        
        def stream_output(proc, name):
            """Stream output from a process."""
            try:
                for line in iter(proc.stdout.readline, b''):
                    if line:
                        print(f"[{name}] {line.decode('utf-8', errors='ignore').rstrip()}")
            except:
                pass
        
        # Start output streaming threads
        backend_thread = threading.Thread(
            target=stream_output, 
            args=(backend_proc, "BACKEND"),
            daemon=True
        )
        frontend_thread = threading.Thread(
            target=stream_output,
            args=(frontend_proc, "FRONTEND"),
            daemon=True
        )
        
        backend_thread.start()
        frontend_thread.start()
        
        # Wait for processes
        while True:
            if backend_proc.poll() is not None:
                print("\n[ERROR] Backend process exited")
                cleanup()
            if frontend_proc.poll() is not None:
                print("\n[ERROR] Frontend process exited")
                cleanup()
            time.sleep(1)
            
    except KeyboardInterrupt:
        cleanup()
    except Exception as e:
        print(f"\n[ERROR] {e}")
        cleanup()

if __name__ == "__main__":
    main()

