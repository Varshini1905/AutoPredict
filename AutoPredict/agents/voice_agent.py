"""
Enhanced Voice Agent with conversational capabilities
Simulates natural language interaction for customer engagement
"""
from datetime import datetime
import random

# Customer database simulation
CUSTOMER_DATABASE = {
    "HERO_SPL_1001": {
        "name": "Rajesh Kumar",
        "phone": "+91-98765-43210",
        "preferred_time": "Morning (9-11 AM)",
        "language": "English",
        "location": "Bangalore"
    },
    "HERO_XTR_2045": {
        "name": "Priya Sharma",
        "phone": "+91-98765-43211",
        "preferred_time": "Afternoon (2-4 PM)",
        "language": "Hindi",
        "location": "Delhi"
    },
    "HERO_HF_3321": {
        "name": "Amit Patel",
        "phone": "+91-98765-43212",
        "preferred_time": "Evening (5-7 PM)",
        "language": "Gujarati",
        "location": "Ahmedabad"
    },
    "HERO_EV_9007": {
        "name": "Sanjay Reddy",
        "phone": "+91-98765-43213",
        "preferred_time": "Morning (8-10 AM)",
        "language": "Telugu",
        "location": "Hyderabad"
    },
    "HERO_GLM_7782": {
        "name": "Kavita Singh",
        "phone": "+91-98765-43214",
        "preferred_time": "Afternoon (1-3 PM)",
        "language": "Hindi",
        "location": "Mumbai"
    }
}


def generate_voice_message(vehicle_id, issue, risk):
    """
    Generate contextual voice message based on risk level
    Uses persuasive language to encourage proactive maintenance
    """
    
    # Get customer info
    customer = CUSTOMER_DATABASE.get(vehicle_id, {
        "name": "Valued Customer",
        "location": "your area"
    })
    customer_name = customer.get("name", "Valued Customer")
    
    if risk > 80:
        return (
            f"🔴 **URGENT ALERT for {customer_name}**\n\n"
            f"Good morning! This is AutoPredict from Hero MotoCorp. "
            f"Our AI system has detected **{issue.lower()}** in your vehicle {vehicle_id}. "
            f"The risk level is critically high at **{risk}%**.\n\n"
            f"⚠️ **IMMEDIATE ACTION REQUIRED!** Continuing to ride may cause complete engine failure "
            f"and potentially dangerous situations on the road.\n\n"
            f"✅ We've already reserved a **PRIORITY SLOT** for you at our nearest service center "
            f"tomorrow at 10:30 AM. Our technician will have all necessary parts ready to minimize your wait time.\n\n"
            f"💰 Estimated cost: ₹8,000-15,000 (includes parts & labor)\n"
            f"⏱️ Service duration: 4-8 hours\n\n"
            f"📞 Shall I confirm this booking? Reply 'YES' or call us at 1800-266-0018."
        )
    
    elif risk > 70:
        return (
            f"🟠 **CRITICAL NOTICE for {customer_name}**\n\n"
            f"Hello! This is your Hero AutoPredict assistant. "
            f"We've identified **{issue.lower()}** in your {vehicle_id}. "
            f"Current risk assessment: **{risk}%**.\n\n"
            f"🚗 While your vehicle is still operational, we **strongly recommend** servicing within 24-48 hours "
            f"to prevent complete breakdown. The issue will worsen rapidly if not addressed.\n\n"
            f"✅ I've found an available slot for you:\n"
            f"📅 **Tomorrow at 10:30 AM**\n"
            f"📍 **Bosch Auto Service, Whitefield**\n"
            f"💰 **Estimated cost: ₹4,000-8,000**\n"
            f"⏱️ **Duration: 2-4 hours**\n\n"
            f"💡 **Why act now?**\n"
            f"• Prevent expensive emergency repairs (can cost 3x more)\n"
            f"• Avoid being stranded on the road\n"
            f"• Maintain vehicle warranty coverage\n\n"
            f"Would you like me to book this for you? This will take just 30 seconds."
        )
    
    elif risk > 55:
        return (
            f"🟡 **PREVENTIVE MAINTENANCE REMINDER for {customer_name}**\n\n"
            f"Hi! Your Hero AutoPredict system has detected **{issue.lower()}** (Risk: **{risk}%**).\n\n"
            f"✨ **Good news** - we caught this early! A simple preventive service in the next 7-10 days "
            f"will keep your vehicle running smoothly and avoid any unexpected breakdowns.\n\n"
            f"📊 **What we detected:**\n"
            f"• Early warning signs in engine performance\n"
            f"• Minor deviations from optimal operating parameters\n"
            f"• Opportunity to prevent major issues\n\n"
            f"💰 **Estimated cost: ₹3,000-6,000**\n"
            f"⏱️ **Service time: 1-2 hours**\n\n"
            f"🗓️ I can schedule a convenient time for you at your preferred service center. "
            f"When works best for you?\n"
            f"• Weekday morning (9-11 AM)\n"
            f"• Weekday afternoon (2-4 PM)\n"
            f"• Weekend slot\n\n"
            f"Reply with your preference or call 1800-266-0018."
        )
    
    elif risk > 40:
        return (
            f"🟢 **ROUTINE CHECK-IN for {customer_name}**\n\n"
            f"Hello! Your vehicle {vehicle_id} is operating well, but we've noticed some minor "
            f"**{issue.lower()}** patterns.\n\n"
            f"ℹ️ **Status:** No urgent action needed right now.\n\n"
            f"📋 **Recommendation:** Include this check in your next scheduled maintenance visit. "
            f"It's always better to address minor issues before they develop into bigger problems.\n\n"
            f"📅 Your next service is recommended in approximately 15-20 days based on your usage patterns.\n\n"
            f"Would you like to pre-book your service slot now? We're offering:\n"
            f"• 10% discount for advance booking\n"
            f"• Priority service lane\n"
            f"• Free vehicle pickup & drop\n\n"
            f"Let us know how we can help!"
        )
    
    else:
        return (
            f"✅ **ALL CLEAR for {customer_name}**\n\n"
            f"Great news! Your {vehicle_id} is running perfectly. All systems are healthy and "
            f"operating within optimal parameters.\n\n"
            f"📊 **Current Status:**\n"
            f"• Engine performance: Excellent ✅\n"
            f"• All sensors: Normal ✅\n"
            f"• No fault codes detected ✅\n\n"
            f"🛡️ **We're continuously monitoring your vehicle** 24/7 and will notify you immediately "
            f"if anything changes.\n\n"
            f"📅 **Next recommended service:** After 1000 km or 30 days, whichever comes first.\n\n"
            f"🏍️ Keep riding safe! Thank you for trusting Hero MotoCorp.\n\n"
            f"For any queries, call: 1800-266-0018"
        )


def get_conversation_history(vehicle_id):
    """
    Simulate conversation history with customer
    In production, this would fetch from conversation database
    """
    
    # Predefined conversation templates
    conversations = {
        "HERO_SPL_1001": [
            "[2025-12-15 14:30] AI Agent: Hello Rajesh, this is AutoPredict. We've detected early engine wear in your vehicle.",
            "[2025-12-15 14:31] Customer: How serious is it? Can I still use my bike?",
            "[2025-12-15 14:31] AI Agent: Current risk is 68%. You can continue daily commute, but avoid long trips. Recommend service within 5-7 days.",
            "[2025-12-15 14:32] Customer: What will it cost me?",
            "[2025-12-15 14:32] AI Agent: Estimated ₹4,000-6,000 including parts and labor. Much cheaper than waiting for complete failure.",
            "[2025-12-15 14:35] Customer: Ok, makes sense. Book service for next weekend please.",
            "[2025-12-15 14:35] AI Agent: Perfect! Booked Saturday 10 AM at Bosch Auto, Whitefield. SMS confirmation sent to +91-98765-43210.",
            "[2025-12-15 14:36] Customer: Thanks! You guys are really proactive.",
            "[2025-12-15 14:36] AI Agent: Thank you Rajesh! We're here to keep you safe on the road. See you Saturday!"
        ],
        "HERO_XTR_2045": [
            "[2025-12-16 09:15] AI Agent: Good morning Priya! Routine check-in - your vehicle is in excellent health.",
            "[2025-12-16 09:16] Customer: That's great to hear! When is my next service due?",
            "[2025-12-16 09:16] AI Agent: Based on your usage pattern, recommend service in 15 days or after 500 km.",
            "[2025-12-16 09:17] Customer: Can I get a reminder closer to the date?",
            "[2025-12-16 09:17] AI Agent: Absolutely! I'll send you reminders at 7 days before and 3 days before.",
            "[2025-12-16 09:18] Customer: Perfect, thank you!",
            "[2025-12-16 09:18] AI Agent: My pleasure! Enjoy your ride and stay safe."
        ],
        "HERO_HF_3321": [
            "[2025-12-14 16:45] AI Agent: URGENT ALERT Amit! Critical engine overheating detected. Risk: 85%.",
            "[2025-12-14 16:46] Customer: Oh no! What should I do right now?",
            "[2025-12-14 16:46] AI Agent: Stop riding IMMEDIATELY if possible. Park safely and let engine cool. Risk of complete failure is very high.",
            "[2025-12-14 16:47] Customer: I'm home now, bike is parked. What next?",
            "[2025-12-14 16:47] AI Agent: Excellent. DO NOT ride it. I'm booking emergency service for tomorrow morning 8 AM. Is that okay?",
            "[2025-12-14 16:48] Customer: Yes please! How much will this cost?",
            "[2025-12-14 16:48] AI Agent: Estimated ₹8,000-12,000. Likely coolant system failure. Better than total engine damage (₹40,000+).",
            "[2025-12-14 16:49] Customer: Fair enough. Please book it.",
            "[2025-12-14 16:49] AI Agent: Done! Priority slot confirmed. Technician will have parts ready. Free pickup arranged.",
            "[2025-12-14 16:50] Customer: Thanks for catching this early!",
            "[2025-12-14 16:50] AI Agent: That's exactly why we monitor 24/7! We've got your back.",
            "[2025-12-15 11:30] AI Agent: Service completed! Coolant leak repaired, thermostat replaced. Vehicle is safe now.",
            "[2025-12-15 11:31] Customer: Excellent work! Bike running smooth again.",
            "[2025-12-15 11:31] AI Agent: Great to hear! We'll monitor closely over next few days. Call if any concerns."
        ],
        "HERO_EV_9007": [
            "[2025-12-16 08:45] AI Agent: Good morning Sanjay! Your EV is performing excellently.",
            "[2025-12-16 08:46] Customer: Good to know! How's the battery health?",
            "[2025-12-16 08:46] AI Agent: Battery health: 96%. Charging cycles optimal. Expected life: 8+ years at current usage.",
            "[2025-12-16 08:47] Customer: That's fantastic! Any tips to maintain this?",
            "[2025-12-16 08:47] AI Agent: Yes! Avoid 100% charges daily (80-90% is best). Occasional full charges are fine.",
            "[2025-12-16 08:48] Customer: Got it, thanks!",
            "[2025-12-16 08:48] AI Agent: You're welcome! Keep enjoying your emission-free ride!"
        ],
        "HERO_GLM_7782": [
            "[2025-12-15 13:20] AI Agent: Hi Kavita! Detected minor vibration anomaly. Risk: 45%.",
            "[2025-12-15 13:21] Customer: Is this serious?",
            "[2025-12-15 13:21] AI Agent: Not urgent, but good to check. Possibly loose mounting or early bearing wear.",
            "[2025-12-15 13:22] Customer: When should I get it checked?",
            "[2025-12-15 13:22] AI Agent: Within 2-3 weeks is fine. Can include in your regular service.",
            "[2025-12-15 13:23] Customer: My regular service is due next month anyway.",
            "[2025-12-15 13:23] AI Agent: Perfect timing! I'll add this to your service checklist. No extra visit needed.",
            "[2025-12-15 13:24] Customer: That's convenient, thank you!",
            "[2025-12-15 13:24] AI Agent: Happy to help! We'll keep monitoring in the meantime."
        ]
    }
    
    # Return conversation or generate generic one
    return conversations.get(vehicle_id, [
        "[Recent] AI Agent: Hello! Your vehicle health is being monitored continuously.",
        "[Recent] AI Agent: We'll alert you proactively if any issues are detected.",
        "[Recent] AI Agent: No action required at this time. All systems normal.",
        "[Recent] AI Agent: Thank you for choosing Hero MotoCorp!"
    ])


def simulate_voice_call_response(vehicle_id, customer_response):
    """
    Simulate interactive voice conversation
    In production, this would integrate with telephony API (Twilio, etc.)
    """
    
    responses = {
        "YES": "Excellent! Your service is confirmed. You'll receive SMS and email confirmation within 2 minutes. See you soon!",
        "NO": "I understand. Would you like to select a different date, or shall I call you back in 48 hours?",
        "LATER": "No problem. I'll follow up with you in 48 hours. Meanwhile, please avoid long trips and high speeds.",
        "MORE INFO": "I'd be happy to explain! The issue we detected can worsen quickly if not addressed. Shall I send you a detailed report via email?",
        "COST": "Estimated service cost is ₹3,500-6,500 depending on parts needed. This includes labor, parts, and taxes. Final cost will be confirmed after inspection.",
        "ALTERNATIVE": "Sure! I have slots available at 3 nearby service centers. Which area is most convenient for you?",
        "WEEKEND": "Perfect! We have slots on Saturday at 9 AM or Sunday at 11 AM. Which works better?",
        "URGENT": "I understand this is urgent. Let me check for same-day service... Yes! We have an emergency slot today at 4 PM. Shall I book it?",
        "CANCEL": "I understand. Your booking is cancelled. Please call us at 1800-266-0018 when you're ready to reschedule.",
        "HELP": "I can help with: booking service, explaining issues, checking costs, finding service centers, or answering technical questions. What would you like to know?"
    }
    
    return responses.get(customer_response.upper(), 
                        "I didn't quite catch that. Could you please say YES, NO, MORE INFO, or HELP?")


def generate_sms_notification(vehicle_id, issue, risk):
    """Generate SMS text for customer notification"""
    
    customer = CUSTOMER_DATABASE.get(vehicle_id, {})
    name = customer.get("name", "Customer")
    
    if risk > 70:
        return (
            f"URGENT: Hero AutoPredict Alert\n"
            f"Hi {name}, {issue} detected in {vehicle_id}. Risk: {risk}%.\n"
            f"Service booked: Tomorrow 10:30 AM.\n"
            f"Confirmation: SMS sent.\n"
            f"Call: 1800-266-0018"
        )
    else:
        return (
            f"Hero AutoPredict: {issue} detected (Risk: {risk}%).\n"
            f"Hi {name}, recommend service within 7 days.\n"
            f"Reply BOOK to schedule.\n"
            f"Call: 1800-266-0018"
        )


def generate_email_notification(vehicle_id, issue, risk):
    """Generate detailed email notification"""
    
    customer = CUSTOMER_DATABASE.get(vehicle_id, {})
    name = customer.get("name", "Valued Customer")
    
    return {
        "subject": f"🚨 Hero AutoPredict Alert - Service Recommended for {vehicle_id}",
        "body": f"""
Dear {name},

Our AI-powered vehicle health monitoring system has detected an issue that requires your attention:

═══════════════════════════════════════════════
VEHICLE HEALTH ALERT
═══════════════════════════════════════════════

Vehicle ID: {vehicle_id}
Issue Detected: {issue}
Risk Level: {risk}% {"🔴 CRITICAL" if risk > 70 else "🟡 MODERATE" if risk > 55 else "🟢 LOW"}
Detection Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

═══════════════════════════════════════════════
RECOMMENDED ACTION
═══════════════════════════════════════════════

{"⚠️ URGENT: Schedule service within 24 hours to prevent breakdown" if risk > 70 else "📅 Schedule preventive maintenance within 7 days"}

═══════════════════════════════════════════════
YOUR RESERVED SERVICE SLOT
═══════════════════════════════════════════════

📅 Date: Tomorrow
⏰ Time: 10:30 AM
📍 Location: Bosch Auto Service Center, Whitefield
💰 Estimated Cost: ₹4,000 - 8,000
⏱️ Duration: 2-4 hours

═══════════════════════════════════════════════
WHAT HAPPENS NEXT?
═══════════════════════════════════════════════

1. Click the link below to confirm or reschedule
2. Our service advisor will call you to confirm
3. Free pickup available if needed
4. All parts will be ready when you arrive
5. Real-time service updates via SMS

[CONFIRM BOOKING] [RESCHEDULE] [CALL ME]

═══════════════════════════════════════════════
WHY ACT NOW?
═══════════════════════════════════════════════

✓ Prevent expensive emergency repairs
✓ Maintain vehicle warranty coverage
✓ Ensure your safety on the road
✓ Avoid unexpected breakdowns

═══════════════════════════════════════════════
NEED HELP?
═══════════════════════════════════════════════

📞 Call: 1800-266-0018 (24/7 support)
💬 WhatsApp: +91-70000-12345
📧 Email: support@heromotocorp.com
🌐 Web: www.heromotocorp.com/autopredict

═══════════════════════════════════════════════

Thank you for trusting Hero MotoCorp. Your safety is our priority!

Best regards,
AutoPredict Team
Hero MotoCorp

---
This is an automated message from Hero AutoPredict AI System.
Your vehicle is monitored 24/7 for optimal performance and safety.
        """
    }


def get_multilingual_message(vehicle_id, issue, risk, language="English"):
    """
    Generate message in customer's preferred language
    In production, this would use translation API
    """
    
    # Simplified demo - just Hindi and English
    if language == "Hindi" and risk > 70:
        return (
            f"🔴 **आपातकालीन सूचना**\n\n"
            f"नमस्ते! यह Hero AutoPredict है। "
            f"आपकी गाड़ी {vehicle_id} में {issue} की समस्या पाई गई है। "
            f"जोखिम स्तर: {risk}%\n\n"
            f"कृपया 24 घंटे में सर्विस करवाएं।\n"
            f"बुकिंग: कल सुबह 10:30 बजे\n\n"
            f"संपर्क: 1800-266-0018"
        )
    
    # Default to English
    return generate_voice_message(vehicle_id, issue, risk)