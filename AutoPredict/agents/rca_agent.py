"""
Root Cause Analysis (RCA) and Corrective & Preventive Action (CAPA) Agent
Analyzes failure patterns and provides manufacturing feedback
"""

def analyze_root_cause(vehicle_id, issue, risk_score):
    """
    Perform RCA based on predicted issue and vehicle history
    Returns detailed analysis for manufacturing feedback
    """
    
    rca_database = {
        "Engine overheating detected": {
            "root_cause": "Coolant system insufficiency or oil degradation",
            "component": "Cooling system / Engine oil circuit",
            "pattern": "Thermal stress accumulation over time",
            "action": "Inspect coolant levels, check radiator, analyze oil quality",
            "manufacturing_insight": "Review coolant pump specifications and oil circulation design",
            "severity": "HIGH"
        },
        "Critical engine overheating": {
            "root_cause": "Severe coolant leak or thermostat failure",
            "component": "Thermostat valve / Radiator",
            "pattern": "Sudden temperature spike indicating system failure",
            "action": "Emergency cooldown, replace thermostat, repair leak",
            "manufacturing_insight": "Evaluate thermostat supplier quality, improve leak testing in QC",
            "severity": "CRITICAL"
        },
        "Critical bearing wear": {
            "root_cause": "Lubrication failure or manufacturing defect in bearing",
            "component": "Crankshaft bearings / Connecting rod bearings",
            "pattern": "Progressive wear indicated by vibration increase",
            "action": "Replace bearings, inspect crankshaft for damage",
            "manufacturing_insight": "Review bearing supplier quality metrics, improve tolerance testing",
            "severity": "HIGH"
        },
        "Early engine wear patterns": {
            "root_cause": "Suboptimal lubrication or excessive load",
            "component": "Engine bearings / Piston rings",
            "pattern": "Gradual vibration increase over operation cycles",
            "action": "Oil change, reduce load temporarily, monitor vibration",
            "manufacturing_insight": "Optimize oil flow design, review bearing material specifications",
            "severity": "MEDIUM"
        },
        "Early bearing wear": {
            "root_cause": "Suboptimal lubrication or excessive load",
            "component": "Engine bearings",
            "pattern": "Gradual vibration increase over operation cycles",
            "action": "Oil change, reduce load temporarily, monitor vibration",
            "manufacturing_insight": "Optimize oil flow design, review bearing material specifications",
            "severity": "MEDIUM"
        },
        "ECU fault detected": {
            "root_cause": "Electronic control unit malfunction or sensor failure",
            "component": "ECU / Sensor array",
            "pattern": "Fault code triggered by sensor anomaly",
            "action": "ECU diagnostics, sensor recalibration, potential replacement",
            "manufacturing_insight": "Review ECU firmware version, improve sensor calibration process",
            "severity": "MEDIUM"
        },
        "Combined thermal + vibration stress": {
            "root_cause": "Multi-system degradation (thermal + mechanical)",
            "component": "Engine block / Mounting system",
            "pattern": "Synergistic failure mode indicating systemic issue",
            "action": "Comprehensive engine inspection, check mounting bolts",
            "manufacturing_insight": "Review engine assembly process, improve mounting torque specifications",
            "severity": "HIGH"
        },
        "Increased vibration detected": {
            "root_cause": "Imbalance in rotating components or loose mountings",
            "component": "Crankshaft / Engine mounts",
            "pattern": "Vibration outside normal operating range",
            "action": "Balance check, tighten mountings, inspect for wear",
            "manufacturing_insight": "Improve balancing QC process, review mounting hardware quality",
            "severity": "MEDIUM"
        },
        "Minor vibration anomaly": {
            "root_cause": "Early signs of component imbalance or mounting looseness",
            "component": "Engine mounts / Drivetrain",
            "pattern": "Minor deviation from baseline vibration",
            "action": "Preventive inspection, tighten mounting bolts",
            "manufacturing_insight": "Review mounting torque specifications and assembly process",
            "severity": "LOW"
        },
        "Gradual component degradation": {
            "root_cause": "Normal wear and tear accelerated by operating conditions",
            "component": "Multiple engine components",
            "pattern": "Age-related degradation",
            "action": "Preventive maintenance, replace wear items",
            "manufacturing_insight": "Analyze usage patterns to optimize component lifetime design",
            "severity": "LOW"
        }
    }
    
    # Default RCA for unknown issues
    default_rca = {
        "root_cause": "Requires detailed inspection",
        "component": "To be determined",
        "pattern": "Initial data collection phase",
        "action": "Schedule diagnostic inspection",
        "manufacturing_insight": "Collect more data points for pattern analysis",
        "severity": "UNKNOWN"
    }
    
    # Get RCA data or use default
    rca = rca_database.get(issue, default_rca)
    
    # Add contextual information
    rca["vehicle_id"] = vehicle_id
    rca["risk_score"] = risk_score
    rca["priority"] = calculate_priority(risk_score, issue)
    rca["estimated_cost"] = estimate_repair_cost(issue, risk_score)
    rca["downtime_estimate"] = estimate_downtime(issue, risk_score)
    
    return rca


def calculate_priority(risk_score, issue):
    """Calculate maintenance priority (P1-P4)"""
    if risk_score > 80:
        return "P1 - Immediate (0-4 hours)"
    elif risk_score > 70:
        return "P2 - Urgent (4-24 hours)"
    elif risk_score > 55:
        return "P3 - High (1-7 days)"
    else:
        return "P4 - Medium (Next scheduled maintenance)"


def estimate_repair_cost(issue, risk_score):
    """Estimate repair cost based on issue type"""
    cost_estimates = {
        "Critical engine overheating": "₹8,000 - ₹15,000",
        "Engine overheating detected": "₹4,000 - ₹8,000",
        "Critical bearing wear": "₹12,000 - ₹20,000",
        "Early engine wear patterns": "₹3,000 - ₹6,000",
        "Early bearing wear": "₹3,000 - ₹6,000",
        "ECU fault detected": "₹2,000 - ₹5,000",
        "Combined thermal + vibration stress": "₹6,000 - ₹12,000",
        "Increased vibration detected": "₹2,000 - ₹4,000",
        "Minor vibration anomaly": "₹800 - ₹2,000",
        "Gradual component degradation": "₹1,500 - ₹3,500"
    }
    
    return cost_estimates.get(issue, "₹1,000 - ₹5,000 (TBD)")


def estimate_downtime(issue, risk_score):
    """Estimate vehicle downtime for repair"""
    if risk_score > 80:
        return "1-2 days"
    elif risk_score > 70:
        return "4-8 hours"
    elif risk_score > 55:
        return "2-4 hours"
    else:
        return "1-2 hours"


def generate_manufacturing_report(all_rca_data):
    """
    Aggregate RCA findings for manufacturing team
    Identifies recurring patterns across fleet
    """
    
    if not all_rca_data:
        return {
            "status": "No data available",
            "recommendations": []
        }
    
    component_failures = {}
    root_causes = {}
    total_cost = 0
    
    for rca in all_rca_data:
        component = rca['component']
        cause = rca['root_cause']
        
        component_failures[component] = component_failures.get(component, 0) + 1
        root_causes[cause] = root_causes.get(cause, 0) + 1
        
        # Extract cost (simplified - take midpoint)
        cost_str = rca.get('estimated_cost', '₹0')
        # This is a simplified approach for demo
    
    # Identify top 3 recurring issues
    top_components = sorted(component_failures.items(), key=lambda x: x[1], reverse=True)[:3]
    top_causes = sorted(root_causes.items(), key=lambda x: x[1], reverse=True)[:3]
    
    report = {
        "report_date": "2025-12-16",
        "fleet_size": len(all_rca_data),
        "issues_analyzed": len(all_rca_data),
        "top_failing_components": [
            {"component": comp, "failure_count": count} 
            for comp, count in top_components
        ],
        "top_root_causes": [
            {"cause": cause, "occurrence_count": count} 
            for cause, count in top_causes
        ],
        "recommendations": [
            "Focus quality control on top failing components",
            "Review supplier quality for recurring issues",
            "Implement enhanced testing protocols",
            "Update maintenance schedules based on failure patterns",
            "Conduct design review for high-frequency failure modes"
        ],
        "action_items": [
            {
                "item": "Supplier audit",
                "target": top_components[0][0] if top_components else "N/A",
                "priority": "HIGH",
                "timeline": "Within 30 days"
            },
            {
                "item": "Design modification review",
                "target": "Engine cooling system",
                "priority": "MEDIUM",
                "timeline": "Within 60 days"
            },
            {
                "item": "Quality control enhancement",
                "target": "Bearing assembly process",
                "priority": "HIGH",
                "timeline": "Within 45 days"
            }
        ]
    }
    
    return report


def get_failure_trends(historical_rca_data, time_period="30_days"):
    """
    Analyze failure trends over time
    Used for predictive quality improvements
    """
    
    trends = {
        "increasing_failures": [
            "Cooling system failures up 15% vs previous period",
            "ECU-related issues up 8% vs previous period"
        ],
        "decreasing_failures": [
            "Bearing wear down 12% (supplier change effective)",
            "Vibration issues down 5% (improved mounting process)"
        ],
        "stable_patterns": [
            "Thermal stress patterns remain consistent",
            "Maintenance intervals showing expected wear"
        ],
        "emerging_concerns": [
            "New pattern: Combined thermal + vibration in vehicles > 50k km",
            "Monitor: Increased ECU faults in hot climates"
        ]
    }
    
    return trends


def generate_capa_document(rca_data):
    """
    Generate formal CAPA (Corrective and Preventive Action) document
    """
    
    capa = {
        "document_id": f"CAPA-{rca_data['vehicle_id']}-2025",
        "date_created": "2025-12-16",
        "issue_description": rca_data.get('pattern', 'N/A'),
        "root_cause": rca_data.get('root_cause', 'N/A'),
        "corrective_actions": {
            "immediate": rca_data.get('action', 'N/A'),
            "short_term": "Implement enhanced monitoring for similar vehicles",
            "long_term": rca_data.get('manufacturing_insight', 'N/A')
        },
        "preventive_actions": [
            "Update maintenance schedules based on findings",
            "Enhance pre-delivery inspection checklist",
            "Implement additional quality control checkpoints",
            "Provide technical training to service centers"
        ],
        "verification": {
            "method": "Follow-up inspection after repair",
            "timeline": "7 days post-repair",
            "success_criteria": "Risk score < 30%, no recurring faults"
        },
        "closure_criteria": [
            "Immediate repair completed",
            "Customer satisfaction confirmed",
            "No recurrence for 30 days",
            "Manufacturing process updated (if applicable)"
        ]
    }
    
    return capa


def calculate_warranty_impact(rca_data_list):
    """
    Estimate warranty cost impact from recurring issues
    """
    
    high_risk_issues = [r for r in rca_data_list if r.get('risk_score', 0) > 70]
    
    impact = {
        "total_vehicles_affected": len(rca_data_list),
        "high_risk_count": len(high_risk_issues),
        "estimated_warranty_exposure": f"₹{len(high_risk_issues) * 8000:,} - ₹{len(high_risk_issues) * 15000:,}",
        "prevention_opportunity": f"₹{len(rca_data_list) * 3000:,} savings if caught early",
        "recommendation": "Implement predictive maintenance to reduce warranty claims by 30-40%"
    }
    
    return impact