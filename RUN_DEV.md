# Running Frontend and Backend Simultaneously

This guide shows you how to run both the backend API and frontend React app at the same time.

## Quick Start (Recommended)

### Option 1: PowerShell Script (Windows)

```powershell
.\run_dev.ps1
```

### Option 2: Python Script (Cross-platform)

```bash
python run_dev.py
```

Both scripts will:
- Check dependencies
- Install frontend dependencies if needed
- Start backend on port 8000
- Start frontend on port 3000
- Stream output from both servers

## Manual Method (Two Terminals)

### Terminal 1: Backend Server

```bash
# Navigate to project root
cd C:\Users\drsac\Downloads\opie\antigravity_build

# Start backend
python server/app.py --local-only --port 8000
```

Backend will be available at: **http://localhost:8000**

### Terminal 2: Frontend Dev Server

```bash
# Navigate to frontend directory
cd C:\Users\drsac\Downloads\opie\antigravity_build\frontend-react

# Install dependencies (first time only)
npm install

# Start frontend
npm run dev
```

Frontend will be available at: **http://localhost:3000**

## Access the Application

Once both servers are running:

1. **Frontend UI**: Open http://localhost:3000 in your browser
2. **Backend API**: http://localhost:8000 (API endpoint)
3. **API Health Check**: http://localhost:8000/ (JSON status)

## Prerequisites

Before running, make sure you have:

1. **Python 3.8+** installed
   ```bash
   python --version
   ```

2. **Node.js and npm** installed
   ```bash
   node --version
   npm --version
   ```

3. **Backend dependencies** installed
   ```bash
   pip install -r requirements.txt
   ```

4. **Trained models** (optional, but recommended)
   ```bash
   python train_model.py
   ```

## Troubleshooting

### Port Already in Use

**Backend (Port 8000):**
```bash
# Use a different port
python server/app.py --local-only --port 8001
```
Then update frontend `api.ts` to use port 8001.

**Frontend (Port 3000):**
```bash
# Use a different port
npm run dev -- --port 3001
```

### Backend Not Starting

- Check if models are trained (optional, will use fallback if not)
- Verify Python dependencies: `pip install fastapi uvicorn transformers torch`
- Check for port conflicts

### Frontend Not Connecting to Backend

- Verify backend is running on port 8000
- Check browser console for CORS errors
- Ensure `frontend-react/src/services/api.ts` has correct API URL
- Check that backend CORS middleware is enabled

### Models Not Loading

If you see warnings about models not found:
- Models are optional - server will use fallback mode
- To use trained models, run: `python train_model.py`
- Models should be in `models/workflow_model/` and `models/grounded_model/`

## Development Workflow

1. **Start both servers** using one of the methods above
2. **Make changes** to code
3. **Frontend**: Vite will hot-reload automatically
4. **Backend**: Restart the server to see changes
5. **Test**: Use the frontend UI or test script:
   ```bash
   python test_refactored_system.py
   ```

## Stopping Servers

- **Script method**: Press `Ctrl+C` in the terminal
- **Manual method**: Press `Ctrl+C` in each terminal window

## Production Build

To build the frontend for production:

```bash
cd frontend-react
npm run build
```

Output will be in `frontend-react/dist/` directory.

---

**Note**: The frontend is configured to connect to `http://localhost:8000` by default. If you change the backend port, update the frontend API configuration.

