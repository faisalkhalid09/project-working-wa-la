# Railway Deployment Guide for Rantilini Portfolio

## Files Fixed

1. ✅ `scripts.js` - Fixed API calls to load JSON directly
2. ✅ `index.html` - Fixed malformed HTML structure
3. ✅ `package.json` - Added Express server configuration
4. ✅ `start.js` - Created Express server for Railway
5. ✅ Removed `vercel.json` - Conflicting configuration

## Required Files for Deployment

Make sure these files are in your GitHub repository:

### Core Files

- `index.html` (fixed)
- `scripts.js` (fixed)
- `styles.css`
- `data/portfolio_entries.json`

### Server Configuration

- `package.json` (updated)
- `start.js` (new Express server)
- `railway.json` (Railway configuration)

### Optional

- `static/` folder (for images)
- `README.md`

## Deployment Steps

### 1. Upload to GitHub

```bash
git init
git add .
git commit -m "Fixed portfolio for Railway deployment"
git remote add origin YOUR_GITHUB_REPO_URL
git push -u origin main
```

### 2. Deploy on Railway

1. Go to Railway.app
2. Connect your GitHub repository
3. Railway will automatically:
   - Detect Node.js project (from package.json)
   - Install dependencies (`npm install`)
   - Run the start command (`node start.js`)

### 3. Environment Variables

No environment variables needed for this static portfolio.

## Testing Locally

```bash
cd "your-project-folder"
npm install
npm start
# Visit http://localhost:3000
```

## Troubleshooting

### Portfolio not showing?

1. Check browser console for errors
2. Verify `data/portfolio_entries.json` exists
3. Ensure all file paths use relative paths (no leading `/`)

### 404 errors?

1. Make sure `start.js` is in the root directory
2. Verify `package.json` has correct start script

### JavaScript errors?

1. Check that `scripts.js` loads properly
2. Verify JSON file is valid
3. Check browser network tab for failed requests

## File Structure

```
your-project/
├── index.html
├── scripts.js
├── styles.css
├── package.json
├── start.js
├── railway.json
├── data/
│   └── portfolio_entries.json
└── static/
    └── images/
        └── (placeholder images)
```
