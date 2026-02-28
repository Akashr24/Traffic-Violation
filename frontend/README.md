# 🚦 Traffic Dashboard - React Frontend

A modern, responsive React dashboard for the AI Smart Traffic & Violation Monitoring System.

## 📦 Prerequisites

- Node.js 14+ and npm
- Backend API running on `http://127.0.0.1:8000`

## 🚀 Getting Started

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Configure API URL

Edit `.env` file:

```
REACT_APP_API_URL=http://127.0.0.1:8000
```

### 3. Start Development Server

```bash
npm start
```

The dashboard will open at `http://localhost:3000`

## 📊 Dashboard Features

### 1. **Dashboard Tab**
- System status monitoring
- Real-time traffic congestion levels
- Violation counter
- Quick violation reporting form
- Recent violations table

### 2. **Vehicle Detections Tab**
- Real-time vehicle detection statistics
- Detection timeline with confidence scores
- YOLO detection feed integration
- Vehicle type breakdown (Car, Bus, Truck, Motorcycle)

### 3. **Congestion Tab**
- Hourly traffic trends (LineChart)
- Congestion level distribution (PieChart)
- Intersection-wise congestion (BarChart)
- LSTM model performance metrics
- Traffic prediction information

### 4. **Violations Tab**
- Complete violation history
- Violation statistics and insights
- Status tracking (Pending, Paid, Appealed)
- Peak violation hours
- Hotspot intersection identification

### 5. **AI Chat Tab**
- RAG-powered traffic chatbot
- Quick question suggestions
- Real-time conversation with AI backend
- Information about system features
- Traffic rules and regulation Q&A

## 🎨 Design Features

- **Modern UI**: Gradient backgrounds and smooth animations
- **Responsive**: Works on desktop, tablet, and mobile
- **Real-time Updates**: Auto-refresh data every 5 seconds
- **Interactive Charts**: Using Recharts for data visualization
- **Accessibility**: Proper semantic HTML and color contrast
- **Performance**: Optimized rendering and lazy loading

## 📁 File Structure

```
frontend/
├── public/
│   └── index.html          # Main HTML file
├── src/
│   ├── components/
│   │   ├── Dashboard.js     # Main dashboard
│   │   ├── Dashboard.css
│   │   ├── VehicleDetection.js
│   │   ├── VehicleDetection.css
│   │   ├── Congestion.js
│   │   ├── Congestion.css
│   │   ├── Violations.js
│   │   ├── Violations.css
│   │   ├── RAGChat.js       # AI Chat interface
│   │   └── RAGChat.css
│   ├── services/
│   │   └── api.js           # API integration
│   ├── App.js               # Main app component
│   ├── App.css
│   ├── index.js             # React entry point
│   └── index.css
├── package.json
├── .env                     # Environment variables
└── README.md
```

## 🔌 API Integration

The frontend communicates with the FastAPI backend using axios:

- `GET /` - Health check
- `POST /violation` - Report violation
- `GET /predict` - Get congestion prediction
- `GET /chat` - RAG chat queries

## 🎯 Key Technologies

- **React 18** - UI Framework
- **Recharts** - Data visualization
- **Axios** - HTTP client
- **CSS Grid** - Layout
- **React Hooks** - State management

## 🚀 Building for Production

```bash
npm run build
```

Creates an optimized production build in the `build/` folder.

## 🐛 Troubleshooting

### Backend Connection Issues
- Check if FastAPI backend is running: `http://127.0.0.1:8000/docs`
- Verify `.env` file has correct `REACT_APP_API_URL`
- Check browser console for CORS errors

### Data Not Loading
- Verify API endpoints are working
- Check network tab in browser DevTools
- Ensure backend models are trained (`traffic_model.h5`)

## 📱 Responsive Breakpoints

- Desktop: 1024px+
- Tablet: 600px - 1024px
- Mobile: < 600px

## 🔐 Security Notes

- API URL should not contain credentials
- CORS should be properly configured on backend
- Use HTTPS in production

---

**Status:** MVP Ready | Production-Grade React Dashboard
