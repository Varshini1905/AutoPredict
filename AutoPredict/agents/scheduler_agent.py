"""
Autonomous Service Scheduler Agent
Intelligently books service appointments based on risk and availability
"""

from datetime import datetime, timedelta
import random

# Service center database
SERVICE_CENTERS = {
    "Bangalore": [
        {
            "name": "Bosch Auto – Whitefield",
            "location": "Whitefield, Bangalore",
            "rating": 4.7,
            "capacity": 15,
            "specialization": ["Engine", "Electronics", "Cooling System"],
            "wait_time": "2-4 hours"
        },
        {
            "name": "Hero Service Center – Koramangala",
            "location": "Koramangala, Bangalore",
            "rating": 4.5,
            "capacity": 12,
            "specialization": ["General Maintenance", "Bearings", "Drivetrain"],
            "wait_time": "3-5 hours"
        },
        {
            "name": "Premium Care – Indiranagar",
            "location": "Indiranagar, Bangalore",
            "rating": 4.8,
            "capacity": 10,
            "specialization": ["Engine", "Electrical", "Diagnostics"],
            "wait_time": "1-3 hours"
        }
    ],
    "Delhi": [
        {
            "name": "Hero MotoCorp Service – Connaught Place",
            "location": "CP, Delhi",
            "rating": 4.6,
            "capacity": 20,
            "specialization": ["All Services"],
            "wait_time": "2-4 hours"
        }
    ],
    "Mumbai": [
        {
            "name": "Authorized Service Center – Andheri",
            "location": "Andheri, Mumbai",
            "rating": 4.5,
            "capacity": 18,
            "specialization": ["All Services"],
            "wait_time": "3-5 hours"
        }
    ],
    "default": [
        {
            "name": "Bosch Auto – Whitefield",
            "location": "Whitefield, Bangalore",
            "rating": 4.7,
            "capacity": 15,
            "specialization": ["Engine", "Electronics", "Cooling System"],
            "wait_time": "2-4 hours"
        }
    ]
}


def auto_schedule(vehicle_id, risk):
    """
    Automatically schedule service based on risk level
    Args:
        vehicle_id: Vehicle identifier
        risk: Risk score (0-100)
    Returns:
        dict with scheduling details
    """
    
    if risk > 70:
        # Critical - book immediately
        service_center = select_optimal_service_center(vehicle_id, risk, urgency="critical")
        slot = get_next_available_slot(service_center, urgency="critical")
        
        return {
            "status": "Auto-booked",
            "service_center": service_center["name"],
            "location": service_center["location"],
            "date": slot["date"],
            "time": slot["time"],
            "booking_id": generate_booking_id(vehicle_id),
            "estimated_duration": service_center["wait_time"],
            "priority": "CRITICAL",
            "services_included": determine_required_services(risk),
            "estimated_cost": estimate_service_cost(risk),
            "confirmation_sent": True,
            "pickup_available": True if risk > 80 else False
        }
    
    elif risk > 55:
        # Warning - suggest booking
        service_center = select_optimal_service_center(vehicle_id, risk, urgency="high")
        slot = get_next_available_slot(service_center, urgency="high")
        
        return {
            "status": "Recommended",
            "service_center": service_center["name"],
            "location": service_center["location"],
            "date": slot["date"],
            "time": slot["time"],
            "booking_id": f"PENDING-{vehicle_id}",
            "estimated_duration": service_center["wait_time"],
            "priority": "HIGH",
            "services_included": determine_required_services(risk),
            "estimated_cost": estimate_service_cost(risk),
            "confirmation_sent": False,
            "pickup_available": False
        }
    
    else:
        # Healthy - no immediate action
        return {
            "status": "No action",
            "service_center": "-",
            "location": "-",
            "date": "-",
            "time": "-",
            "booking_id": "-",
            "estimated_duration": "-",
            "priority": "LOW",
            "services_included": ["Routine maintenance only"],
            "estimated_cost": "₹500 - 1,500",
            "confirmation_sent": False,
            "pickup_available": False
        }


def select_optimal_service_center(vehicle_id, risk, urgency="normal"):
    """
    Select best service center based on multiple factors:
    - Vehicle location
    - Center specialization
    - Availability
    - Rating
    - Distance
    """
    
    # In production, this would use customer location from database
    # For demo, we'll use Bangalore centers
    centers = SERVICE_CENTERS.get("Bangalore", SERVICE_CENTERS["default"])
    
    # Score each center
    scored_centers = []
    for center in centers:
        score = 0
        
        # Rating weight (30%)
        score += center["rating"] * 6
        
        # Capacity weight (20%)
        score += (center["capacity"] / 20) * 20
        
        # Specialization match (30%)
        if risk > 80 and "Engine" in center["specialization"]:
            score += 30
        elif risk > 70 and "Cooling System" in center["specialization"]:
            score += 25
        elif "All Services" in center["specialization"]:
            score += 20
        
        # Wait time weight (20%) - lower is better
        if "1-3" in center["wait_time"]:
            score += 20
        elif "2-4" in center["wait_time"]:
            score += 15
        else:
            score += 10
        
        scored_centers.append((center, score))
    
    # Sort by score and return best match
    scored_centers.sort(key=lambda x: x[1], reverse=True)
    return scored_centers[0][0]


def get_next_available_slot(service_center, urgency="normal"):
    """
    Find next available slot at service center
    In production, this would check real availability via API
    """
    
    now = datetime.now()
    
    if urgency == "critical":
        # Next day morning slot
        slot_date = now + timedelta(days=1)
        slot_time = "10:30 AM"
    elif urgency == "high":
        # Within 2-3 days
        slot_date = now + timedelta(days=random.randint(2, 3))
        slot_time = random.choice(["9:00 AM", "11:00 AM", "2:00 PM", "4:00 PM"])
    else:
        # Within a week
        slot_date = now + timedelta(days=random.randint(3, 7))
        slot_time = random.choice(["9:00 AM", "11:00 AM", "2:00 PM", "4:00 PM"])
    
    return {
        "date": slot_date.strftime("%Y-%m-%d"),
        "date_formatted": format_date(slot_date),
        "time": slot_time,
        "day_of_week": slot_date.strftime("%A")
    }


def format_date(date_obj):
    """Format date in human-readable form"""
    today = datetime.now().date()
    date_only = date_obj.date()
    
    if date_only == today:
        return "Today"
    elif date_only == today + timedelta(days=1):
        return "Tomorrow"
    elif date_only == today + timedelta(days=2):
        return "Day after tomorrow"
    else:
        return date_obj.strftime("%B %d, %Y")


def determine_required_services(risk):
    """
    Determine which services are needed based on risk profile
    """
    
    if risk > 80:
        return [
            "Emergency diagnostics",
            "Engine inspection",
            "Cooling system check",
            "Critical component replacement",
            "Safety inspection"
        ]
    elif risk > 70:
        return [
            "Comprehensive diagnostics",
            "Engine service",
            "Fluid levels check",
            "Bearing inspection",
            "Preventive maintenance"
        ]
    elif risk > 55:
        return [
            "Standard diagnostics",
            "Oil change",
            "Filter replacement",
            "General inspection",
            "Minor adjustments"
        ]
    else:
        return [
            "Routine maintenance",
            "Visual inspection",
            "Fluid top-up"
        ]


def estimate_service_cost(risk):
    """
    Estimate service cost based on risk and required work
    """
    
    if risk > 80:
        return "₹8,000 - 15,000"
    elif risk > 70:
        return "₹4,000 - 8,000"
    elif risk > 55:
        return "₹2,000 - 4,000"
    else:
        return "₹500 - 1,500"


def generate_booking_id(vehicle_id):
    """Generate unique booking ID"""
    timestamp = datetime.now().strftime("%Y%m%d%H%M")
    return f"HERO-{vehicle_id[-4:]}-{timestamp}"


def check_service_center_availability(center_name, date, time):
    """
    Check if service center has availability
    In production, this would query real-time availability
    """
    
    # Simulate availability check
    # 90% chance of availability
    available = random.random() > 0.1
    
    return {
        "available": available,
        "center": center_name,
        "date": date,
        "time": time,
        "alternative_slots": generate_alternative_slots() if not available else None
    }


def generate_alternative_slots():
    """Generate alternative time slots if primary is unavailable"""
    
    now = datetime.now()
    alternatives = []
    
    for i in range(3):
        slot_date = now + timedelta(days=i+1)
        slot_time = random.choice(["9:00 AM", "11:00 AM", "2:00 PM", "4:00 PM"])
        
        alternatives.append({
            "date": slot_date.strftime("%Y-%m-%d"),
            "time": slot_time,
            "day": slot_date.strftime("%A")
        })
    
    return alternatives


def send_booking_confirmation(booking_details, customer_contact):
    """
    Send booking confirmation via SMS and Email
    In production, this would integrate with Twilio/SendGrid
    """
    
    confirmation = {
        "sms_sent": True,
        "email_sent": True,
        "whatsapp_sent": True,
        "confirmation_number": booking_details["booking_id"],
        "message": f"""
        Booking Confirmed! ✅
        
        Booking ID: {booking_details['booking_id']}
        Vehicle: {booking_details.get('vehicle_id', 'N/A')}
        Service Center: {booking_details['service_center']}
        Date: {booking_details['date']}
        Time: {booking_details['time']}
        
        Estimated Cost: {booking_details['estimated_cost']}
        Duration: {booking_details['estimated_duration']}
        
        Please arrive 10 minutes early.
        Bring your vehicle documents.
        
        Need to reschedule? Call 1800-266-0018
        """
    }
    
    return confirmation


def optimize_service_center_load(all_bookings):
    """
    Optimize bookings across service centers to balance load
    Used by Master Agent for fleet-wide scheduling
    """
    
    center_load = {}
    
    for booking in all_bookings:
        if booking["status"] in ["Auto-booked", "Recommended"]:
            center = booking["service_center"]
            center_load[center] = center_load.get(center, 0) + 1
    
    # Check if any center is overloaded
    overloaded = {k: v for k, v in center_load.items() if v > 10}
    
    recommendations = []
    if overloaded:
        for center, count in overloaded.items():
            recommendations.append({
                "center": center,
                "current_load": count,
                "status": "OVERLOADED",
                "action": "Redirect new bookings to alternative centers"
            })
    
    return {
        "center_load": center_load,
        "overloaded_centers": list(overloaded.keys()),
        "recommendations": recommendations,
        "total_bookings": len([b for b in all_bookings if b["status"] != "No action"])
    }


def get_service_center_details(center_name):
    """Get detailed information about a service center"""
    
    for location, centers in SERVICE_CENTERS.items():
        for center in centers:
            if center["name"] == center_name:
                return {
                    **center,
                    "address": f"{center['location']}, India",
                    "phone": "+91-80-1234-5678",
                    "working_hours": "9:00 AM - 7:00 PM",
                    "working_days": "Monday - Saturday",
                    "facilities": [
                        "Waiting lounge with WiFi",
                        "Beverage counter",
                        "Real-time service tracking",
                        "Genuine parts only",
                        "Trained technicians"
                    ]
                }
    
    return None


def calculate_optimal_service_time(vehicle_id, risk, customer_preference=None):
    """
    Calculate optimal service time considering:
    - Customer preference
    - Service center load
    - Urgency
    - Weather (in production)
    """
    
    if customer_preference:
        # Try to match customer preference
        return customer_preference
    
    # Default recommendations based on urgency
    if risk > 70:
        return "Next available (ASAP)"
    elif risk > 55:
        return "Within 3-5 days"
    else:
        return "Within 2 weeks"