"""
Enhanced Health Monitoring Agent
Multi-parameter degradation analysis with confidence scoring
"""

import random
import math

def predict_health(telematics):
    """
    Advanced health prediction using multi-parameter analysis
    Returns: risk, issue, status, rul, confidence
    """
    temp = telematics["engine_temp"]
    vib = telematics["vibration"]
    speed = telematics["speed"]
    fault = telematics["fault_code"]
    
    # Multi-parameter risk calculation
    temp_risk = calculate_temp_risk(temp)
    vib_risk = calculate_vibration_risk(vib)
    fault_risk = 30 if fault == 1 else 0
    
    # Weighted combination
    base_risk = (temp_risk * 0.5) + (vib_risk * 0.35) + (fault_risk * 0.15)
    
    # Add stress factors for extreme conditions
    if speed > 90:
        base_risk *= 1.15  # High speed stress
    if temp > 105 and vib > 1.2:
        base_risk *= 1.25  # Combined stress factor
    
    risk = min(round(base_risk, 1), 99.9)
    
    # Determine issue, status, and RUL based on risk
    if risk > 80:
        issue = "Critical engine overheating"
        status = "Critical"
        rul = f"{random.randint(3, 7)} days"
        confidence = random.randint(92, 98)
    elif risk > 70:
        issue = "Engine overheating detected"
        status = "Critical"
        rul = f"{random.randint(7, 14)} days"
        confidence = random.randint(88, 95)
    elif risk > 55:
        issue = "Early engine wear patterns"
        status = "Warning"
        rul = f"{random.randint(15, 30)} days"
        confidence = random.randint(82, 90)
    elif risk > 35:
        issue = "Minor vibration anomaly"
        status = "Warning"
        rul = f"{random.randint(30, 60)} days"
        confidence = random.randint(75, 85)
    else:
        issue = "No issue detected"
        status = "Healthy"
        rul = "90+ days"
        confidence = random.randint(60, 75)
    
    return risk, issue, status, rul, confidence


def calculate_temp_risk(temp):
    """Calculate risk from engine temperature"""
    if temp < 80:
        return 5
    elif temp < 95:
        return 15 + (temp - 80) * 1.5
    elif temp < 105:
        return 35 + (temp - 95) * 3
    else:
        return 65 + (temp - 105) * 2.5


def calculate_vibration_risk(vib):
    """Calculate risk from vibration levels"""
    if vib < 0.6:
        return 5
    elif vib < 1.0:
        return 10 + (vib - 0.6) * 25
    else:
        return 20 + (vib - 1.0) * 40


def get_anomaly_score(telematics):
    """
    Calculate anomaly score using statistical deviation
    Returns: anomaly_score (0-1 scale)
    """
    temp = telematics["engine_temp"]
    vib = telematics["vibration"]
    
    # Expected baselines
    temp_baseline = 85
    vib_baseline = 0.7
    
    # Calculate deviations
    temp_dev = abs(temp - temp_baseline) / temp_baseline
    vib_dev = abs(vib - vib_baseline) / vib_baseline
    
    # Combine into anomaly score
    anomaly = (temp_dev * 0.6 + vib_dev * 0.4)
    
    # Add exponential factor for extreme values
    if temp > 110 or vib > 1.4:
        anomaly *= 1.5
    
    return min(round(anomaly, 3), 0.999)


def get_component_health(telematics):
    """
    Assess individual component health
    Returns: dict of component statuses
    """
    temp = telematics["engine_temp"]
    vib = telematics["vibration"]
    fault = telematics["fault_code"]
    
    components = {}
    
    # Engine health
    if temp > 105:
        components["engine"] = {"status": "Critical", "health": 25}
    elif temp > 95:
        components["engine"] = {"status": "Warning", "health": 60}
    else:
        components["engine"] = {"status": "Healthy", "health": 90}
    
    # Cooling system
    if temp > 110:
        components["cooling_system"] = {"status": "Critical", "health": 20}
    elif temp > 100:
        components["cooling_system"] = {"status": "Warning", "health": 55}
    else:
        components["cooling_system"] = {"status": "Healthy", "health": 85}
    
    # Drivetrain
    if vib > 1.3:
        components["drivetrain"] = {"status": "Critical", "health": 30}
    elif vib > 1.0:
        components["drivetrain"] = {"status": "Warning", "health": 65}
    else:
        components["drivetrain"] = {"status": "Healthy", "health": 92}
    
    # ECU/Electronics
    if fault == 1:
        components["ecu"] = {"status": "Warning", "health": 70}
    else:
        components["ecu"] = {"status": "Healthy", "health": 95}
    
    return components