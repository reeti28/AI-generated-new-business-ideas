from flask import Blueprint, request, jsonify
import random

business_ideas_bp = Blueprint('business_ideas', __name__)

# Sample business idea templates for different categories
BUSINESS_IDEA_TEMPLATES = {
    "technology": [
        "A {technology} platform that helps {target_audience} {action} by {solution}",
        "An AI-powered {technology} solution for {target_audience} to {action}",
        "A mobile app using {technology} to connect {target_audience} with {service}"
    ],
    "sustainability": [
        "An eco-friendly {product} that helps {target_audience} reduce {environmental_impact}",
        "A sustainable {service} platform for {target_audience} to {action}",
        "A green technology solution that enables {target_audience} to {environmental_action}"
    ],
    "healthcare": [
        "A digital health platform that helps {target_audience} {health_action}",
        "A telemedicine solution for {target_audience} to access {healthcare_service}",
        "A health monitoring app that enables {target_audience} to {health_monitoring_action}"
    ],
    "education": [
        "An online learning platform that helps {target_audience} learn {subject}",
        "An educational app that enables {target_audience} to {learning_action}",
        "A virtual tutoring service for {target_audience} to improve {skill}"
    ],
    "finance": [
        "A fintech solution that helps {target_audience} {financial_action}",
        "A digital banking platform for {target_audience} to {banking_service}",
        "An investment app that enables {target_audience} to {investment_action}"
    ]
}

VARIABLES = {
    "technology": ["blockchain", "AI", "IoT", "VR/AR", "machine learning", "cloud computing"],
    "target_audience": ["small businesses", "students", "elderly people", "working professionals", "entrepreneurs", "parents"],
    "action": ["manage their finances", "improve productivity", "learn new skills", "connect with others", "solve problems", "save time"],
    "solution": ["automated workflows", "personalized recommendations", "real-time analytics", "community features", "expert guidance"],
    "product": ["packaging", "clothing", "furniture", "transportation", "energy system"],
    "service": ["delivery", "consulting", "marketplace", "subscription"],
    "environmental_impact": ["carbon footprint", "waste", "energy consumption", "water usage"],
    "environmental_action": ["recycle efficiently", "use renewable energy", "reduce waste"],
    "health_action": ["monitor vital signs", "track fitness goals", "manage chronic conditions"],
    "healthcare_service": ["specialist consultations", "mental health support", "preventive care"],
    "health_monitoring_action": ["track symptoms", "monitor medication", "analyze health trends"],
    "subject": ["programming", "languages", "business skills", "creative arts"],
    "learning_action": ["practice skills", "collaborate on projects", "get personalized feedback"],
    "skill": ["communication", "technical skills", "problem-solving"],
    "financial_action": ["budget effectively", "invest wisely", "save money"],
    "banking_service": ["manage accounts", "transfer money", "apply for loans"],
    "investment_action": ["diversify portfolios", "track market trends", "make informed decisions"]
}

def generate_business_idea(category, prompt=""):
    """Generate a business idea based on category and optional prompt"""
    if category not in BUSINESS_IDEA_TEMPLATES:
        category = "technology"  # default fallback
    
    template = random.choice(BUSINESS_IDEA_TEMPLATES[category])
    
    # Fill in the template with random variables
    filled_template = template
    for var_type, options in VARIABLES.items():
        if f"{{{var_type}}}" in filled_template:
            filled_template = filled_template.replace(f"{{{var_type}}}", random.choice(options))
    
    # If prompt is provided, try to incorporate it
    if prompt:
        filled_template = f"{filled_template}. This solution specifically addresses: {prompt}"
    
    return filled_template

@business_ideas_bp.route('/generate', methods=['POST'])
def generate_ideas():
    """Generate business ideas based on user input"""
    try:
        data = request.get_json()
        category = data.get('category', 'technology')
        prompt = data.get('prompt', '')
        num_ideas = min(data.get('num_ideas', 3), 10)  # Limit to 10 ideas max
        
        ideas = []
        for i in range(num_ideas):
            idea = generate_business_idea(category, prompt)
            ideas.append({
                'id': i + 1,
                'idea': idea,
                'category': category
            })
        
        return jsonify({
            'success': True,
            'ideas': ideas,
            'prompt': prompt,
            'category': category
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@business_ideas_bp.route('/categories', methods=['GET'])
def get_categories():
    """Get available categories for business idea generation"""
    return jsonify({
        'success': True,
        'categories': list(BUSINESS_IDEA_TEMPLATES.keys())
    })

