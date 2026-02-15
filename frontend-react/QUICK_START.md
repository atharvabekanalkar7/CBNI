# 🚀 Quick Start Guide

## 1. Install Dependencies

```bash
cd antigravity_build/frontend-react
npm install
```

## 2. Start Backend API (in another terminal)

```bash
cd antigravity_build/server
python app.py --local-only --port 8000
```

## 3. Start Frontend

```bash
cd antigravity_build/frontend-react
npm run dev
```

## 4. Open Browser

Navigate to: **http://localhost:3000**

## That's it! 🎉

The frontend will automatically connect to the backend API running on port 8000.

---

## Troubleshooting

### Port 3000 already in use?
Change it in `vite.config.ts` or run:
```bash
npm run dev -- --port 3001
```

### Backend not connecting?
- Make sure backend is running on port 8000
- Check browser console for errors
- Verify `.env` file has correct URL (optional, defaults to localhost:8000)

### TypeScript errors?
```bash
npm install
```

---

## Build for Production

```bash
npm run build
```

Output will be in `dist/` directory.

