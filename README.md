# Mars Mission Planning & Simulation System

A comprehensive full-stack application for planning and simulating Mars missions, demonstrating skills relevant to SpaceX software engineering positions.

## 🚀 Features

- **Orbital Mechanics Engine**: Precise calculations for Hohmann transfers, delta-v requirements, and trajectory planning
- **3D Visualization**: Interactive 3D rendering of Earth-Mars trajectories using Three.js
- **Mission Planning**: Calculate optimal launch windows, transfer orbits, and mission timelines
- **Real-time Simulation**: Visualize spacecraft trajectories and orbital mechanics
- **RESTful API**: Backend service for trajectory calculations and mission planning
- **Modern Tech Stack**: React, Python (Flask), Three.js, and scientific computing libraries

## 🎯 Why This Project?

This project demonstrates skills highly valued at SpaceX:

1. **Full-Stack Development**: Modern web technologies (React, Python, REST APIs)
2. **Physics & Engineering**: Real orbital mechanics calculations
3. **Real-time Systems**: Live trajectory visualization
4. **Mission-Critical Thinking**: Planning and simulation for space missions
5. **Data Engineering**: Processing and visualizing complex trajectory data
6. **Problem Solving**: Complex mathematical calculations and 3D visualization

## 🛠️ Tech Stack

### Backend
- **Python 3.9+**: Core language
- **Flask**: REST API framework
- **NumPy**: Numerical computations
- **SciPy**: Scientific computing
- **Astropy**: Astronomical calculations

### Frontend
- **React 18**: UI framework
- **Three.js**: 3D visualization
- **React Three Fiber**: React wrapper for Three.js
- **D3.js**: Data visualization
- **TypeScript**: Type safety

## 📦 Installation

### Prerequisites
- Python 3.9+
- Node.js 18+
- npm or yarn

### Backend Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
python app.py
```

The API will be available at `http://localhost:5000`

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

The frontend will be available at `http://localhost:3000`

## 📚 API Endpoints

### Mission Planning
- `POST /api/mission/plan` - Calculate mission parameters
- `GET /api/mission/launch-windows` - Get optimal launch windows
- `POST /api/mission/trajectory` - Calculate Hohmann transfer trajectory

### Orbital Mechanics
- `POST /api/orbit/hohmann-transfer` - Calculate Hohmann transfer parameters
- `POST /api/orbit/delta-v` - Calculate delta-v requirements
- `GET /api/orbit/planets` - Get planetary ephemeris data

## 🧮 Key Calculations

### Hohmann Transfer
Calculates the optimal transfer orbit between Earth and Mars:
- Semi-major axis of transfer orbit
- Transfer time
- Required delta-v for departure and arrival
- Launch window optimization

### Delta-V Budget
Complete mission delta-v breakdown:
- Earth departure burn
- Mars arrival burn
- Orbital insertion
- Surface landing (optional)

## 🎨 Features in Detail

### 3D Visualization
- Interactive 3D scene showing Earth, Mars, and transfer orbit
- Real-time trajectory updates
- Camera controls for different viewing angles
- Time controls for mission timeline

### Mission Planning
- Optimal launch window calculator (every ~26 months)
- Transfer time estimation (~7-9 months)
- Delta-v requirements for different mission profiles
- Mission timeline visualization

## 📈 Future Enhancements

- [ ] Real-time orbital propagation using numerical integration
- [ ] Multiple mission profiles (direct, aerocapture, etc.)
- [ ] Landing site selection and visualization
- [ ] Crew mission planning with life support considerations
- [ ] Integration with NASA/JPL ephemeris data
- [ ] Multi-body gravitational effects (n-body problem)
- [ ] Mission cost estimation
- [ ] Export mission plans to standard formats

## 🎓 Learning Resources

This project implements concepts from:
- Orbital Mechanics (Curtis)
- Fundamentals of Astrodynamics (Bate, Mueller, White)
- NASA Technical Reports on Mars missions

## 📝 License

MIT License - Feel free to use this as a portfolio project!

## 🤝 Contributing

This is a portfolio project, but suggestions and improvements are welcome!

---

**Built with passion for space exploration and software engineering** 🚀
