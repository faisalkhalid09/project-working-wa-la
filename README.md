# Rantilini Portfolio Website

A sophisticated, interactive portfolio website showcasing a decade of work in Robotics, AI/ML & Computer Vision, and Electronics across various industries. Built with FastAPI backend and vanilla JavaScript frontend, designed for deployment on Hugging Face Spaces.

## ✨ Features

### 🎯 Core Functionality
- **Dynamic Filtering**: Multi-select filters for disciplines and industries
- **NDA-Gated Content**: Secure access to confidential project details
- **Responsive Design**: Mobile-first approach with smooth animations
- **Interactive UI**: Sophisticated hover effects and transitions
- **Dark/Light Theme**: Toggle between theme modes
- **Portfolio Cards**: Rich project cards with thumbnails, tags, and metadata

### 🔐 Security Features
- **Rate Limiting**: Protection against brute-force NDA code attacks
- **Secure Hashing**: NDA codes stored as SHA-256 hashes
- **Session Management**: Secure token-based authentication
- **Input Validation**: Comprehensive data validation using Pydantic

### 📱 User Experience
- **Progressive Disclosure**: NDA content is blurred until authenticated
- **Smart Filtering**: Results sorted by relevance and priority
- **Smooth Animations**: CSS transitions and JavaScript interactions
- **Accessibility**: WCAG-AA compliant design
- **Performance**: ≤200ms response times for up to 100 entries

## 🏗️ Architecture

### Backend (FastAPI)
```
app.py                 # Main FastAPI application
├── API Endpoints
│   ├── GET /          # Serve main page
│   ├── GET /health    # Health check
│   ├── GET /api/entries # Portfolio entries with filtering
│   ├── GET /api/entries/{id} # Individual entry details
│   └── POST /api/auth/nda # NDA authentication
├── Security
│   ├── Rate limiting
│   ├── Input validation
│   └── CORS middleware
└── Data Management
    └── JSON-based storage
```

### Frontend
```
index.html            # Main HTML structure
styles.css            # Comprehensive styling with CSS variables
scripts.js            # Interactive JavaScript (ES6 classes)
├── Portfolio App Class
│   ├── Filter management
│   ├── NDA authentication
│   ├── Dynamic content loading
│   └── UI interactions
└── Responsive Design
    ├── Mobile-first approach
    ├── Theme switching
    └── Animation system
```

### Data Structure
```
data/
└── portfolio_entries.json   # Portfolio data
    ├── Project metadata
    ├── Institution affiliations
    ├── Skills and technologies
    ├── NDA requirements
    └── Links and media
```

## 🚀 Quick Start

### Local Development

1. **Clone the repository**
```bash
git clone <repository-url>
cd rantilini-portfolio
```

2. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the development server**
```bash
python app.py
```

4. **Access the application**
```
http://localhost:8080
```

### 🐳 Docker Deployment

1. **Build the Docker image**
```bash
docker build -t rantilini-portfolio .
```

2. **Run the container**
```bash
docker run -p 8080:8080 rantilini-portfolio
```

## 🌐 Hugging Face Spaces Deployment

This project is optimized for Hugging Face Spaces deployment:

1. **Create a new Space** on Hugging Face
2. **Select Docker** as the SDK
3. **Upload all project files** to your Space repository
4. **The Dockerfile** will automatically build and deploy

### Environment Variables
Set these in your Hugging Face Space settings:
```
PYTHONUNBUFFERED=1
PYTHONPATH=/app
```

## 📊 Project Data Management

### Adding New Portfolio Entries

Edit `data/portfolio_entries.json` with the following structure:

```json
{
  "id": "unique-project-id",
  "title": "Project Title",
  "brief": "Two-line project description",
  "project_division": "Division/Department Name",
  "project_media": "Types of media available",
  "thumbnail": "/static/images/project-thumb.jpg",
  "affiliate_institutions": ["Institution 1", "Institution 2"],
  "date_start": "YYYY-MM",
  "date_end": "YYYY-MM", // null for ongoing projects
  "disciplines": ["Robotics", "AI/ML & Computer Vision", "Electronics"],
  "industries": ["Healthcare", "Surgery", "Metrology", "Agriculture", "AR/VR"],
  "skills": ["Python", "TensorFlow", "etc"],
  "priority": 10, // 1-10 ranking
  "nda_required": true/false,
  "links": {
    "demo": "https://...",
    "github": "https://...",
    "publications": "https://..."
  }
}
```

### Managing NDA Codes

Edit the `nda_codes` dictionary in `app.py`:

```python
# Generate hash for new code
import hashlib
code_hash = hashlib.sha256("YOUR_CODE".encode()).hexdigest()

# Add to nda_codes dictionary
nda_codes[code_hash] = {"valid": True, "expires": None}
```

### Adding Thumbnail Images

1. Add images to `static/images/` directory
2. Recommended size: 400x250px (16:10 aspect ratio)
3. Supported formats: JPG, PNG, WebP
4. For NDA content, create blurred versions with `_blurred.jpg` suffix

## 🎨 Customization

### Theme Colors
Edit CSS variables in `styles.css`:

```css
body {
    --bg-clr: #f9fafb;        /* Background */
    --text-clr: #333;         /* Text */
    --accent-clr: #ff9900;    /* Accent */
    --industry-clr: #555;     /* Industry tape */
    --tag-bg: #e7e7e7;       /* Tag background */
}
```

### Animation Customization
Modify animation durations and effects in the CSS animation keyframes and JavaScript transition timings.

### Filter Categories
Update the mapping functions in `scripts.js`:

```javascript
getDisciplineFromId(id) {
    const mapping = {
        'disc-rob': 'Robotics',
        'disc-ai': 'AI/ML & Computer Vision',
        'disc-elec': 'Electronics'
    };
    return mapping[id] || id;
}
```

## 🔍 API Documentation

### GET /api/entries
Retrieve filtered portfolio entries.

**Query Parameters:**
- `disciplines` (string): Comma-separated discipline names
- `industries` (string): Comma-separated industry names  
- `nda_authenticated` (boolean): Whether user has NDA access

**Response:**
```json
{
  "entries": [...],
  "count": 8
}
```

### POST /api/auth/nda
Authenticate NDA code.

**Request Body:**
```json
{
  "code": "user-provided-code"
}
```

**Response:**
```json
{
  "valid": true,
  "session_token": "secure-token",
  "message": "NDA code validated successfully"
}
```

## 🧪 Testing

### Manual Testing Checklist
- [ ] Portfolio cards load and display correctly
- [ ] Filtering works for both disciplines and industries
- [ ] NDA authentication flow functions properly
- [ ] Theme switching works in both light and dark modes
- [ ] Responsive design works on mobile devices
- [ ] All animations and hover effects function smoothly

### NDA Test Codes
For testing purposes, use these codes:
- `DEMO2024`
- `TEST1234`

## 🐛 Troubleshooting

### Common Issues

**Portfolio cards not loading:**
- Check that `data/portfolio_entries.json` exists and is valid JSON
- Verify FastAPI server is running on port 8080

**NDA authentication failing:**
- Ensure the code is correctly hashed and stored in `app.py`
- Check browser console for network errors

**Styling issues:**
- Clear browser cache
- Check that `styles.css` is loading properly
- Verify CSS variable definitions

**Docker build failing:**
- Ensure all required files are present
- Check Dockerfile syntax
- Verify requirements.txt is complete

## 📈 Performance

### Optimization Features
- **Lazy Loading**: Images load only when needed
- **Efficient Filtering**: Client-side filtering with server validation
- **Minimal Dependencies**: Vanilla JavaScript, no heavy frameworks
- **CSS Animations**: Hardware-accelerated transitions
- **Responsive Images**: Optimized thumbnail sizes

### Monitoring
- Health check endpoint at `/health`
- Response time monitoring built-in
- Rate limiting prevents abuse

## 🤝 Contributing

### Development Workflow
1. Make changes to relevant files
2. Test locally using `python app.py`
3. Verify responsive design on different screen sizes
4. Test NDA functionality
5. Update documentation if needed

### Code Style
- **Python**: Follow PEP 8 guidelines
- **JavaScript**: Use ES6+ features, consistent naming
- **CSS**: Use CSS custom properties, mobile-first approach
- **HTML**: Semantic markup, accessibility attributes

## 📄 License

This project is proprietary and confidential. All rights reserved.

---

**Built with ❤️ for showcasing a decade of innovation in Robotics, AI/ML, and Electronics**

For questions or support, contact: [Your Contact Information]
