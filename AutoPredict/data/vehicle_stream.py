"""
Enhanced Vehicle Telematics Data Generator
Simulates realistic ECU/sensor data streams with temporal patterns
"""
import random
import numpy as np
from datetime import datetime, timedelta

class VehicleDataSimulator:
    """
    Simulates realistic vehicle telematics data
    Includes temporal patterns, degradation trends, and anomalies
    """
    
    def __init__(self, vehicle_id):
        self.vehicle_id = vehicle_id
        self.base_profiles = self._get_vehicle_profile(vehicle_id)
        self.degradation_factor = random.uniform(0.0, 0.3)  # Cumulative wear
    
    def _get_vehicle_profile(self, vehicle_id):
        """Each vehicle has unique baseline characteristics"""
        
        profiles = {
            "HERO_SPL_1001": {
                'base_temp': 82,
                'temp_variance': 8,
                'base_vib': 0.45,
                'vib_variance': 0.15,
                'condition': 'aging',  # More likely to have issues
                'mileage': 45000,
                'age_years': 3.5,
                'usage_pattern': 'heavy'
            },
            "HERO_XTR_2045": {
                'base_temp': 78,
                'temp_variance': 5,
                'base_vib': 0.38,
                'vib_variance': 0.08,
                'condition': 'good',
                'mileage': 12000,
                'age_years': 1.2,
                'usage_pattern': 'moderate'
            },
            "HERO_HF_3321": {
                'base_temp': 85,
                'temp_variance': 10,
                'base_vib': 0.52,
                'vib_variance': 0.18,
                'condition': 'critical',  # Deliberately set to show critical case
                'mileage': 68000,
                'age_years': 5.0,
                'usage_pattern': 'very_heavy'
            },
            "HERO_EV_9007": {
                'base_temp': 75,
                'temp_variance': 4,
                'base_vib': 0.35,
                'vib_variance': 0.07,
                'condition': 'excellent',  # EV, newer technology
                'mileage': 5000,
                'age_years': 0.5,
                'usage_pattern': 'light'
            },
            "HERO_GLM_7782": {
                'base_temp': 80,
                'temp_variance': 7,
                'base_vib': 0.42,
                'vib_variance': 0.12,
                'condition': 'normal',
                'mileage': 28000,
                'age_years': 2.0,
                'usage_pattern': 'moderate'
            }
        }
        
        return profiles.get(vehicle_id, profiles["HERO_XTR_2045"])
    
    def generate_temperature(self):
        """Generate realistic engine temperature with environmental factors"""
        profile = self.base_profiles
        
        # Base temperature with variance
        temp = np.random.normal(
            profile['base_temp'] + self.degradation_factor * 25,
            profile['temp_variance']
        )
        
        # Add time-of-day effect (hotter during afternoon)
        hour = datetime.now().hour
        if 12 <= hour <= 16:
            temp += random.uniform(3, 8)  # Afternoon heat
        elif 6 <= hour <= 10:
            temp += random.uniform(1, 4)  # Morning warmth
        
        # Critical condition gets extra heat
        if profile['condition'] == 'critical':
            temp += random.uniform(15, 30)
        elif profile['condition'] == 'aging':
            temp += random.uniform(5, 15)
        
        # Usage pattern impact
        if profile['usage_pattern'] == 'very_heavy':
            temp += random.uniform(5, 10)
        elif profile['usage_pattern'] == 'heavy':
            temp += random.uniform(2, 6)
        
        return int(np.clip(temp, 70, 125))
    
    def generate_vibration(self):
        """Generate realistic vibration levels with wear patterns"""
        profile = self.base_profiles
        
        # Base vibration with variance
        vib = np.random.normal(
            profile['base_vib'] + self.degradation_factor * 0.8,
            profile['vib_variance']
        )
        
        # Add mileage-based degradation
        mileage_factor = profile['mileage'] / 100000  # Normalized to 100k km
        vib += mileage_factor * 0.3
        
        # Critical condition has higher vibration
        if profile['condition'] == 'critical':
            vib += random.uniform(0.4, 0.9)
        elif profile['condition'] == 'aging':
            vib += random.uniform(0.1, 0.3)
        
        # Random spikes to simulate road conditions
        if random.random() < 0.1:  # 10% chance of spike
            vib += random.uniform(0.1, 0.3)
        
        return round(np.clip(vib, 0.2, 2.0), 2)
    
    def generate_speed(self):
        """Generate realistic speed data based on time and usage"""
        profile = self.base_profiles
        hour = datetime.now().hour
        
        # Speed patterns based on time of day
        if 7 <= hour <= 9 or 17 <= hour <= 19:
            # Rush hour - slower speeds
            speed_range = (20, 60)
        elif 10 <= hour <= 16:
            # Midday - mixed speeds
            speed_range = (40, 90)
        elif 20 <= hour <= 23:
            # Evening - highway speeds
            speed_range = (50, 100)
        else:
            # Night/early morning - lower speeds
            speed_range = (0, 40)
        
        # Adjust based on usage pattern
        if profile['usage_pattern'] == 'very_heavy':
            speed_range = (speed_range[0] + 10, speed_range[1] + 20)
        elif profile['usage_pattern'] == 'light':
            speed_range = (speed_range[0], speed_range[1] - 20)
        
        return random.randint(max(0, speed_range[0]), min(120, speed_range[1]))
    
    def generate_fault_code(self):
        """Generate fault code based on condition and probabilistic factors"""
        profile = self.base_profiles
        
        # Fault probability based on condition and mileage
        base_probability = {
            'excellent': 0.01,
            'good': 0.02,
            'normal': 0.05,
            'aging': 0.15,
            'critical': 0.40
        }
        
        prob = base_probability.get(profile['condition'], 0.05)
        
        # Increase probability with mileage
        if profile['mileage'] > 50000:
            prob += 0.05
        if profile['mileage'] > 75000:
            prob += 0.10
        
        return 1 if random.random() < prob else 0
    
    def generate_additional_sensors(self):
        """Generate additional sensor data for comprehensive monitoring"""
        profile = self.base_profiles
        
        return {
            "oil_pressure": round(random.uniform(30, 60), 1),  # PSI
            "battery_voltage": round(random.uniform(12.2, 14.4), 1),  # Volts
            "throttle_position": random.randint(0, 100),  # Percentage
            "rpm": random.randint(800, 8000),  # RPM
            "fuel_level": random.randint(10, 100),  # Percentage
            "coolant_temp": random.randint(75, 105),  # Celsius
        }


def generate_telematics(vehicle_id):
    """
    Generate current telematics snapshot for a vehicle
    Returns dict with sensor readings
    """
    
    simulator = VehicleDataSimulator(vehicle_id)
    profile = simulator.base_profiles
    
    telematics = {
        "vehicle_id": vehicle_id,
        "engine_temp": simulator.generate_temperature(),
        "vibration": simulator.generate_vibration(),
        "speed": simulator.generate_speed(),
        "fault_code": simulator.generate_fault_code(),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "mileage": profile['mileage'],
        "vehicle_age_years": profile['age_years'],
        "usage_pattern": profile['usage_pattern']
    }
    
    # Add additional sensors
    additional = simulator.generate_additional_sensors()
    telematics.update(additional)
    
    return telematics


def get_historical_data(vehicle_id, hours=24):
    """
    Generate historical telematics data for visualization
    Simulates data points over the past N hours
    """
    
    simulator = VehicleDataSimulator(vehicle_id)
    profile = simulator.base_profiles
    
    data_points = []
    current_time = datetime.now()
    
    # Generate data point every hour
    for i in range(hours, 0, -1):
        timestamp = current_time - timedelta(hours=i)
        
        # Add time-based variation (temperature rises during day)
        hour_of_day = timestamp.hour
        day_temp_factor = 10 * np.sin((hour_of_day - 6) * np.pi / 12)
        day_temp_factor = max(0, day_temp_factor)
        
        temp = simulator.generate_temperature() + day_temp_factor
        vib = simulator.generate_vibration()
        
        # Simulate gradual degradation over time
        degradation_increase = (hours - i) * 0.001
        temp += degradation_increase * 5
        vib += degradation_increase * 0.02
        
        # Add some realistic noise
        temp += random.uniform(-2, 2)
        vib += random.uniform(-0.05, 0.05)
        
        data_points.append({
            'time': timestamp.strftime("%H:%M"),
            'full_timestamp': timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            'engine_temp': int(np.clip(temp, 70, 125)),
            'vibration': round(np.clip(vib, 0.2, 2.0), 2),
            'speed': simulator.generate_speed(),
            'rpm': random.randint(1000, 7000)
        })
    
    return data_points


def generate_fleet_summary(vehicle_ids):
    """
    Generate summary statistics for entire fleet
    Useful for analytics dashboard
    """
    
    fleet_stats = {
        'total_vehicles': len(vehicle_ids),
        'avg_temperature': 0,
        'avg_vibration': 0,
        'active_faults': 0,
        'high_risk_count': 0,
        'total_mileage': 0,
        'avg_mileage': 0
    }
    
    temps = []
    vibs = []
    mileages = []
    
    for vid in vehicle_ids:
        data = generate_telematics(vid)
        temps.append(data['engine_temp'])
        vibs.append(data['vibration'])
        mileages.append(data['mileage'])
        
        if data['fault_code'] == 1:
            fleet_stats['active_faults'] += 1
        
        # Quick risk assessment
        if data['engine_temp'] > 100 or data['vibration'] > 1.0:
            fleet_stats['high_risk_count'] += 1
    
    fleet_stats['avg_temperature'] = round(np.mean(temps), 1)
    fleet_stats['avg_vibration'] = round(np.mean(vibs), 2)
    fleet_stats['total_mileage'] = sum(mileages)
    fleet_stats['avg_mileage'] = round(np.mean(mileages), 0)
    
    return fleet_stats


def simulate_sensor_failure(vehicle_id, sensor_type="random"):
    """
    Simulate sensor failure scenarios for testing
    """
    
    if sensor_type == "random":
        sensor_type = random.choice(["temperature", "vibration", "speed", "fault"])
    
    base_data = generate_telematics(vehicle_id)
    
    if sensor_type == "temperature":
        base_data['engine_temp'] = -1  # Invalid reading
    elif sensor_type == "vibration":
        base_data['vibration'] = 999.99  # Invalid reading
    elif sensor_type == "speed":
        base_data['speed'] = -1  # Invalid reading
    elif sensor_type == "fault":
        base_data['fault_code'] = 99  # System error code
    
    base_data['sensor_status'] = f"{sensor_type}_sensor_failure"
    
    return base_data


def get_vehicle_health_report(vehicle_id):
    """
    Generate comprehensive health report for a vehicle
    """
    
    current_data = generate_telematics(vehicle_id)
    historical = get_historical_data(vehicle_id, hours=168)  # 1 week
    
    # Calculate trends
    recent_temps = [h['engine_temp'] for h in historical[-24:]]
    recent_vibs = [h['vibration'] for h in historical[-24:]]
    
    report = {
        "vehicle_id": vehicle_id,
        "report_date": datetime.now().strftime("%Y-%m-%d"),
        "current_status": current_data,
        "trends": {
            "temperature": {
                "current": current_data['engine_temp'],
                "24h_avg": round(np.mean(recent_temps), 1),
                "24h_max": max(recent_temps),
                "trend": "increasing" if recent_temps[-1] > np.mean(recent_temps) else "stable"
            },
            "vibration": {
                "current": current_data['vibration'],
                "24h_avg": round(np.mean(recent_vibs), 2),
                "24h_max": round(max(recent_vibs), 2),
                "trend": "increasing" if recent_vibs[-1] > np.mean(recent_vibs) else "stable"
            }
        },
        "historical_data": historical[-24:],  # Last 24 hours
        "mileage": current_data['mileage'],
        "age_years": current_data['vehicle_age_years'],
        "usage_pattern": current_data['usage_pattern']
    }
    
    return report


def simulate_real_time_stream(vehicle_id, duration_seconds=10):
    """
    Simulate real-time data streaming
    Yields data points at regular intervals
    """
    
    import time
    
    start_time = time.time()
    
    while time.time() - start_time < duration_seconds:
        data = generate_telematics(vehicle_id)
        yield data
        time.sleep(1)  # 1 Hz sampling rate


def export_to_csv(vehicle_ids, filename="fleet_telematics.csv"):
    """
    Export fleet telematics data to CSV for analysis
    """
    
    import csv
    
    data = []
    for vid in vehicle_ids:
        telematics = generate_telematics(vid)
        data.append(telematics)
    
    if data:
        keys = data[0].keys()
        
        with open(filename, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(data)
        
        return f"Data exported to {filename}"
    
    return "No data to export"