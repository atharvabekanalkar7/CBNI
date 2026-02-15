# Quick Setup Guide

## Prerequisites

- Node.js 18 or higher
- npm, yarn, or pnpm
- Backend API running (see main project README)

## Installation Steps

1. **Navigate to the frontend directory:**
   ```bash
   cd antigravity_build/frontend-react
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Configure API URL (optional):**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` if your API is on a different port/URL.

4. **Start development server:**
   ```bash
   npm run dev
   ```

5. **Open in browser:**
   Navigate to `http://localhost:3000`

## Connecting to Backend

The frontend expects the FastAPI server to be running on `http://localhost:8000` by default.

To start the backend:
```bash
cd antigravity_build/server
python app.py --local-only --port 8000
```

## Building for Production

```bash
npm run build
```

Output will be in the `dist/` directory.

## Troubleshooting

### API Connection Issues
- Ensure backend is running on port 8000
- Check `.env` file has correct `VITE_API_URL`
- Check browser console for CORS errors

### Port Already in Use
- Change port in `vite.config.ts` or use `npm run dev -- --port 3001`

### TypeScript Errors
- Run `npm install` again to ensure all types are installed
- Check that Node.js version is 18+

## Features

✅ Modern React with TypeScript
✅ Tailwind CSS for styling
✅ Dark mode support
✅ Responsive design
✅ Smooth animations
✅ Form validation
✅ Error handling
✅ Loading states
✅ Copy/Download functionality

