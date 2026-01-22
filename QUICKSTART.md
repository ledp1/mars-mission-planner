# Quick Start Guide

## Prerequisites

- Python 3.9 or higher
- Node.js 18 or higher
- npm or yarn

## Setup Instructions

### 1. Backend Setup

```bash
# Navigate to project root
cd /Users/myhomefolder/my-development/mars

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install Python dependencies
pip install -r requirements.txt

# Start the Flask server
python app.py
```

The API will be running at `http://localhost:5000`

### 2. Frontend Setup

Open a new terminal window:

```bash
# Navigate to frontend directory
cd /Users/myhomefolder/my-development/mars/frontend

# Install Node dependencies
npm install

# Start the React development server
npm start
```

The frontend will open at `http://localhost:3000`

## Testing the API

You can test the API endpoints using curl or a tool like Postman:

```bash
# Health check
curl http://localhost:5000/api/health

# Get mission plan
curl -X POST http://localhost:5000/api/mission/plan \
  -H "Content-Type: application/json" \
  -d '{"include_landing": false}'

# Get launch windows
curl http://localhost:5000/api/mission/launch-windows?count=5

# Get trajectory data
curl -X POST http://localhost:5000/api/mission/trajectory \
  -H "Content-Type: application/json" \
  -d '{"num_points": 100}'
```

## Features to Explore

1. **3D Visualization**: Rotate, zoom, and pan the 3D scene to view the Earth-Mars transfer orbit
2. **Mission Planning**: View detailed mission parameters including transfer time and velocities
3. **Launch Windows**: See upcoming optimal launch opportunities
4. **Delta-V Budget**: Understand the propellant requirements for the mission

## Troubleshooting

### Backend Issues

- **Port 5000 already in use**: Change the port in `app.py` (last line)
- **Module not found**: Make sure virtual environment is activated and dependencies are installed
- **CORS errors**: Ensure Flask-CORS is installed (`pip install Flask-CORS`)

### Frontend Issues

- **Port 3000 already in use**: React will prompt to use a different port
- **API connection errors**: Ensure backend is running on port 5000
- **Build errors**: Try deleting `node_modules` and running `npm install` again

## Next Steps

1. Explore the codebase to understand the orbital mechanics calculations
2. Modify mission parameters to see how they affect the trajectory
3. Add new features like mission timeline visualization
4. Extend the calculations to include more complex scenarios

## For SpaceX Application

This project demonstrates:

✅ **Full-Stack Development**: React frontend + Python Flask backend  
✅ **Physics & Engineering**: Real orbital mechanics calculations  
✅ **3D Visualization**: Interactive Three.js rendering  
✅ **RESTful API Design**: Clean, documented endpoints  
✅ **Modern Software Practices**: TypeScript-ready, modular code  
✅ **Mission-Critical Thinking**: Space mission planning and simulation  

Perfect for demonstrating skills relevant to:
- Flight Software Engineer
- GNC Engineer
- Full Stack Software Engineer
- Simulation Software Engineer
- Data Engineer
