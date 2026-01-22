"""
Flask REST API for Mars Mission Planning

Provides endpoints for:
- Mission planning and trajectory calculations
- Launch window optimization
- Delta-v calculations
- Orbital mechanics computations
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from orbital_mechanics import OrbitalMechanics, PLANETS
import numpy as np

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'Mars Mission Planning API'})


@app.route('/api/mission/plan', methods=['POST'])
def plan_mission():
    """
    Calculate mission parameters for Earth-Mars transfer
    
    Request body (optional):
    {
        "include_landing": false
    }
    """
    data = request.get_json() or {}
    include_landing = data.get('include_landing', False)
    
    # Calculate Hohmann transfer
    transfer = OrbitalMechanics.earth_mars_hohmann()
    
    # Calculate delta-v breakdown
    delta_v = OrbitalMechanics.mission_delta_v_breakdown(include_landing=include_landing)
    
    # Get launch window info
    phase_angle = OrbitalMechanics.launch_window_angle()
    synodic_period = OrbitalMechanics.synodic_period()
    
    return jsonify({
        'transfer': {
            'semi_major_axis_au': transfer['semi_major_axis'] / (1.496e11),
            'transfer_time_days': transfer['transfer_time_days'],
            'departure_velocity_ms': transfer['departure_velocity'],
            'arrival_velocity_ms': transfer['arrival_velocity']
        },
        'delta_v': {
            'earth_escape_ms': delta_v['earth_escape'],
            'hohmann_transfer_ms': transfer['total_delta_v'],
            'mars_capture_ms': delta_v['mars_capture'],
            'total_transit_ms': delta_v['total_transit'],
            **({'mars_landing_ms': delta_v.get('mars_landing'),
                'total_mission_ms': delta_v.get('total_mission')} if include_landing else {})
        },
        'launch_window': {
            'phase_angle_deg': phase_angle,
            'synodic_period_days': synodic_period
        }
    })


@app.route('/api/mission/launch-windows', methods=['GET'])
def get_launch_windows():
    """
    Get optimal launch windows for Earth-Mars missions
    
    Query params:
    - count: Number of windows to return (default: 5)
    """
    count = request.args.get('count', 5, type=int)
    windows = OrbitalMechanics.next_launch_windows(count=count)
    
    return jsonify({
        'windows': windows,
        'synodic_period_days': OrbitalMechanics.synodic_period()
    })


@app.route('/api/mission/trajectory', methods=['POST'])
def calculate_trajectory():
    """
    Calculate trajectory points for visualization
    
    Request body (optional):
    {
        "num_points": 100
    }
    """
    data = request.get_json() or {}
    num_points = data.get('num_points', 100)
    
    earth_radius = PLANETS['earth']['a'] * 1.496e11  # Convert AU to meters
    mars_radius = PLANETS['mars']['a'] * 1.496e11
    
    x, y = OrbitalMechanics.trajectory_points(earth_radius, mars_radius, num_points)
    
    # Convert to AU for easier visualization
    x_au = x / 1.496e11
    y_au = y / 1.496e11
    
    # Create trajectory points array
    trajectory = [
        {'x': float(x_au[i]), 'y': float(y_au[i]), 'z': 0.0}
        for i in range(len(x_au))
    ]
    
    return jsonify({
        'trajectory': trajectory,
        'earth_position': {'x': PLANETS['earth']['a'], 'y': 0.0, 'z': 0.0},
        'mars_position': {'x': PLANETS['mars']['a'], 'y': 0.0, 'z': 0.0}
    })


@app.route('/api/orbit/hohmann-transfer', methods=['POST'])
def hohmann_transfer():
    """
    Calculate Hohmann transfer between two circular orbits
    
    Request body:
    {
        "r1_au": 1.0,  # Initial orbit radius in AU
        "r2_au": 1.524  # Final orbit radius in AU
    }
    """
    data = request.get_json()
    
    if not data or 'r1_au' not in data or 'r2_au' not in data:
        return jsonify({'error': 'Missing r1_au or r2_au in request body'}), 400
    
    r1 = data['r1_au'] * 1.496e11  # Convert AU to meters
    r2 = data['r2_au'] * 1.496e11
    
    transfer = OrbitalMechanics.hohmann_transfer(r1, r2)
    
    return jsonify({
        'semi_major_axis_au': transfer['semi_major_axis'] / 1.496e11,
        'transfer_time_days': transfer['transfer_time_days'],
        'delta_v_departure_ms': transfer['delta_v_departure'],
        'delta_v_arrival_ms': transfer['delta_v_arrival'],
        'total_delta_v_ms': transfer['total_delta_v']
    })


@app.route('/api/orbit/delta-v', methods=['POST'])
def calculate_delta_v():
    """
    Calculate delta-v for mission profile
    
    Request body:
    {
        "mission_type": "earth_mars",  # or "custom"
        "include_landing": false
    }
    """
    data = request.get_json() or {}
    mission_type = data.get('mission_type', 'earth_mars')
    include_landing = data.get('include_landing', False)
    
    if mission_type == 'earth_mars':
        delta_v = OrbitalMechanics.mission_delta_v_breakdown(include_landing=include_landing)
        return jsonify(delta_v)
    else:
        return jsonify({'error': 'Unsupported mission type'}), 400


@app.route('/api/orbit/planets', methods=['GET'])
def get_planets():
    """Get planetary ephemeris data"""
    planets_data = {}
    
    for name, params in PLANETS.items():
        planets_data[name] = {
            'semi_major_axis_au': params['a'],
            'eccentricity': params['e'],
            'orbital_period_days': params['period'],
            'mass_kg': params['mass'],
            'radius_m': params['radius']
        }
    
    return jsonify({'planets': planets_data})


@app.route('/api/mission/timeline', methods=['POST'])
def mission_timeline():
    """
    Generate mission timeline
    
    Request body:
    {
        "launch_date": "2026-09-01",  # ISO format
        "pre_launch_days": 30,
        "post_arrival_days": 500
    }
    """
    data = request.get_json() or {}
    
    from datetime import datetime, timedelta
    
    # Default launch date (next optimal window approximation)
    launch_date_str = data.get('launch_date', '2026-09-01')
    try:
        launch_date = datetime.fromisoformat(launch_date_str)
    except:
        launch_date = datetime(2026, 9, 1)
    
    pre_launch = data.get('pre_launch_days', 30)
    post_arrival = data.get('post_arrival_days', 500)
    
    transfer = OrbitalMechanics.earth_mars_hohmann()
    transfer_days = transfer['transfer_time_days']
    
    timeline = [
        {
            'event': 'Mission Start',
            'date': (launch_date - timedelta(days=pre_launch)).isoformat(),
            'days_from_launch': -pre_launch
        },
        {
            'event': 'Launch',
            'date': launch_date.isoformat(),
            'days_from_launch': 0
        },
        {
            'event': 'Earth Departure',
            'date': launch_date.isoformat(),
            'days_from_launch': 0
        },
        {
            'event': 'Mid-Course Correction',
            'date': (launch_date + timedelta(days=transfer_days/2)).isoformat(),
            'days_from_launch': transfer_days/2
        },
        {
            'event': 'Mars Arrival',
            'date': (launch_date + timedelta(days=transfer_days)).isoformat(),
            'days_from_launch': transfer_days
        },
        {
            'event': 'Mars Orbit Insertion',
            'date': (launch_date + timedelta(days=transfer_days)).isoformat(),
            'days_from_launch': transfer_days
        },
        {
            'event': 'Mission End',
            'date': (launch_date + timedelta(days=transfer_days + post_arrival)).isoformat(),
            'days_from_launch': transfer_days + post_arrival
        }
    ]
    
    return jsonify({
        'timeline': timeline,
        'total_mission_days': pre_launch + transfer_days + post_arrival
    })


if __name__ == '__main__':
    print("🚀 Mars Mission Planning API starting...")
    print("📡 API available at http://localhost:5000")
    print("📚 API Documentation:")
    print("   - GET  /api/health")
    print("   - POST /api/mission/plan")
    print("   - GET  /api/mission/launch-windows")
    print("   - POST /api/mission/trajectory")
    print("   - POST /api/orbit/hohmann-transfer")
    print("   - POST /api/orbit/delta-v")
    print("   - GET  /api/orbit/planets")
    print("   - POST /api/mission/timeline")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
