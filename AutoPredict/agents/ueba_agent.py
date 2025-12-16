"""
User and Entity Behavior Analytics (UEBA) Security Agent
Monitors AI agent behavior and detects anomalies
"""

import random
from datetime import datetime

# Normal behavior baselines
BASELINE_BEHAVIOR = {
    "health_agent": {
        "normal_prediction_range": (10, 90),
        "normal_confidence": (60, 98),
        "expected_call_frequency": 5  # per minute
    },
    "voice_agent": {
        "normal_message_length": (50, 300),
        "expected_call_frequency": 3
    },
    "scheduler_agent": {
        "normal_booking_rate": (0, 3),  # bookings per cycle
        "expected_call_frequency": 5
    }
}

# Threat classification
THREAT_LEVELS = {
    "NONE": {"score": 0, "action": "No action required"},
    "LOW": {"score": 25, "action": "Log for review"},
    "MEDIUM": {"score": 50, "action": "Alert security team"},
    "HIGH": {"score": 75, "action": "Suspend agent temporarily"},
    "CRITICAL": {"score": 95, "action": "Immediate shutdown and investigation"}
}


def check_security_anomaly(vehicle_id, risk_score):
    """
    Check for security anomalies in agent behavior
    Args:
        vehicle_id: Vehicle identifier
        risk_score: Current risk score from health agent
    Returns:
        dict with security assessment
    """
    
    # Simulate normal behavior most of the time
    anomaly_probability = 0.05  # 5% chance of anomaly
    
    if random.random() > anomaly_probability:
        return {
            "vehicle_id": vehicle_id,
            "anomaly_detected": False,
            "risk_score": 0,
            "threat_level": "NONE",
            "description": "All agents operating within normal parameters",
            "action": "Continue monitoring",
            "timestamp": datetime.now().isoformat()
        }
    
    # If anomaly detected, generate details
    anomaly_type = random.choice([
        "unusual_prediction_pattern",
        "excessive_api_calls",
        "unauthorized_data_access",
        "abnormal_confidence_scores",
        "scheduling_manipulation"
    ])
    
    result = generate_anomaly_details(anomaly_type, vehicle_id, risk_score)
    return result


def generate_anomaly_details(anomaly_type, vehicle_id, risk_score):
    """
    Generate detailed anomaly information
    """
    anomalies = {
        "unusual_prediction_pattern": {
            "description": "Health Agent predictions deviate from statistical norms",
            "risk_score": random.randint(30, 60),
            "threat_level": "MEDIUM",
            "indicators": [
                "Prediction variance exceeds 3 standard deviations",
                "Sudden change in risk assessment pattern",
                "Inconsistent with historical vehicle data"
            ],
            "affected_agent": "Health Monitoring Agent"
        },
        "excessive_api_calls": {
            "description": "Agent making unusually high number of API requests",
            "risk_score": random.randint(40, 70),
            "threat_level": "HIGH",
            "indicators": [
                f"API calls: {random.randint(100, 500)}/min (normal: 5-10/min)",
                "Possible data scraping or DoS attempt",
                "Resource consumption spike detected"
            ],
            "affected_agent": "Scheduler Agent"
        },
        "unauthorized_data_access": {
            "description": "Agent attempting to access restricted data",
            "risk_score": random.randint(70, 95),
            "threat_level": "CRITICAL",
            "indicators": [
                "Access attempt to customer PII without authorization",
                "Query patterns suggest data exfiltration",
                "Role-based access control violation"
            ],
            "affected_agent": "Voice Agent"
        },
        "abnormal_confidence_scores": {
            "description": "AI confidence scores suspiciously high or low",
            "risk_score": random.randint(25, 50),
            "threat_level": "LOW",
            "indicators": [
                f"Confidence: {random.randint(5, 20)}% (normal: 60-98%)",
                "May indicate model degradation or tampering",
                "Pattern inconsistent with training data"
            ],
            "affected_agent": "Health Monitoring Agent"
        },
        "scheduling_manipulation": {
            "description": "Suspicious service booking patterns detected",
            "risk_score": random.randint(50, 80),
            "threat_level": "HIGH",
            "indicators": [
                "Multiple bookings for same vehicle",
                "Scheduling at closed service centers",
                "Timestamp manipulation detected"
            ],
            "affected_agent": "Scheduler Agent"
        }
    }
    
    anomaly_data = anomalies[anomaly_type]
    threat = THREAT_LEVELS[anomaly_data["threat_level"]]
    
    return {
        "vehicle_id": vehicle_id,
        "anomaly_detected": True,
        "anomaly_type": anomaly_type,
        "risk_score": anomaly_data["risk_score"],
        "threat_level": anomaly_data["threat_level"],
        "description": anomaly_data["description"],
        "affected_agent": anomaly_data["affected_agent"],
        "indicators": anomaly_data["indicators"],
        "action": threat["action"],
        "timestamp": datetime.now().isoformat(),
        "investigation_required": anomaly_data["risk_score"] > 60
    }


def monitor_agent_behavior(agent_name, agent_metrics):
    """
    Continuous monitoring of individual agent behavior
    Args:
        agent_name: Name of the agent to monitor
        agent_metrics: Current operational metrics
    Returns:
        dict with monitoring results
    """
    
    baseline = BASELINE_BEHAVIOR.get(agent_name, {})
    anomalies = []
    
    # Check API call frequency
    if "call_frequency" in agent_metrics:
        expected = baseline.get("expected_call_frequency", 5)
        actual = agent_metrics["call_frequency"]
        
        if actual > expected * 3:
            anomalies.append(f"Excessive API calls: {actual}/min (expected: {expected}/min)")
    
    # Check prediction ranges for health agent
    if agent_name == "health_agent" and "predictions" in agent_metrics:
        for pred in agent_metrics["predictions"]:
            if pred < 0 or pred > 100:
                anomalies.append(f"Prediction out of valid range: {pred}%")
    
    # Check confidence scores
    if "confidence" in agent_metrics:
        conf = agent_metrics["confidence"]
        expected_range = baseline.get("normal_confidence", (60, 98))
        if conf < expected_range[0] or conf > expected_range[1]:
            anomalies.append(f"Abnormal confidence: {conf}% (expected: {expected_range[0]}-{expected_range[1]}%)")
    
    return {
        "agent": agent_name,
        "status": "NORMAL" if not anomalies else "ANOMALY_DETECTED",
        "anomalies": anomalies,
        "timestamp": datetime.now().isoformat()
    }


def generate_security_report(all_security_checks):
    """
    Generate comprehensive security report
    """
    if not all_security_checks:
        return "No security data available."
    
    total_checks = len(all_security_checks)
    anomalies = [s for s in all_security_checks if s["anomaly_detected"]]
    anomaly_count = len(anomalies)
    
    report = f"""
    ═══════════════════════════════════════════════════
    UEBA SECURITY MONITORING REPORT
    ═══════════════════════════════════════════════════
    
    Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    
    ───────────────────────────────────────────────────
    SUMMARY
    ───────────────────────────────────────────────────
    Total Vehicles Monitored: {total_checks}
    Anomalies Detected: {anomaly_count}
    Success Rate: {((total_checks - anomaly_count) / total_checks * 100):.1f}%
    
    """
    
    if anomalies:
        report += "\n───────────────────────────────────────────────────\n"
        report += "ANOMALIES DETECTED\n"
        report += "───────────────────────────────────────────────────\n\n"
        
        for anomaly in anomalies:
            report += f"Vehicle: {anomaly['vehicle_id']}\n"
            report += f"Threat Level: {anomaly['threat_level']}\n"
            report += f"Description: {anomaly['description']}\n"
            report += f"Action: {anomaly['action']}\n"
            report += f"Risk Score: {anomaly['risk_score']}\n\n"
    
    report += "═══════════════════════════════════════════════════\n"
    
    return report


def get_threat_statistics(security_checks):
    """
    Calculate threat statistics across fleet
    """
    threat_counts = {
        "NONE": 0,
        "LOW": 0,
        "MEDIUM": 0,
        "HIGH": 0,
        "CRITICAL": 0
    }
    
    for check in security_checks:
        level = check.get("threat_level", "NONE")
        threat_counts[level] += 1
    
    return threat_counts


def recommend_security_actions(anomaly_data):
    """
    Generate actionable security recommendations
    """
    if not anomaly_data["anomaly_detected"]:
        return ["Continue normal monitoring"]
    
    recommendations = [
        f"1. {anomaly_data['action']}",
        f"2. Review {anomaly_data['affected_agent']} logs for past 24 hours",
        "3. Verify agent authentication credentials",
        "4. Check for unauthorized system access",
        "5. Document incident in security audit log"
    ]
    
    if anomaly_data["risk_score"] > 70:
        recommendations.extend([
            "6. Notify security operations center (SOC)",
            "7. Initiate incident response protocol",
            "8. Consider temporary agent suspension"
        ])
    
    return recommendations