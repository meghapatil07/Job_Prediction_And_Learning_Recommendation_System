import streamlit as st
import os
from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_CONFIG
import json

# Clear any proxy settings that might interfere
os.environ.pop('HTTP_PROXY', None)
os.environ.pop('HTTPS_PROXY', None)

# Initialize OpenAI client with the API key from config
try:
    if OPENAI_API_KEY and OPENAI_API_KEY not in ['your-openai-api-key-here', 'PASTE_YOUR_OPENAI_API_KEY_HERE']:
        client = OpenAI(api_key=OPENAI_API_KEY)
        print(f"✅ OpenAI client initialized successfully with API key: {OPENAI_API_KEY[:20]}...")
    else:
        client = None
        print("❌ OpenAI API key not properly configured")
except Exception as e:
    print(f"❌ OpenAI client initialization error: {e}")
    client = None

def check_openai_availability():
    """Check if OpenAI API is properly configured and available"""
    if not client:
        return False
    
    try:
        # Test connection with a minimal request
        response = client.chat.completions.create(
            model=MODEL_CONFIG["model"],
            messages=[{"role": "user", "content": "Test"}],
            max_tokens=5,
            temperature=0.1
        )
        return True
    except Exception as e:
        print(f"❌ OpenAI availability check failed: {e}")
        return False

def get_career_roadmap(job_role):
    """Generate a comprehensive career roadmap using OpenAI API"""
    if not client:
        return "❌ AI Roadmap Generation Currently Unavailable - Please check your OpenAI API key configuration"
    
    try:
        prompt = f"""
        Create a comprehensive career roadmap for becoming a {job_role}. Make it detailed, actionable, and industry-specific.
        
        Structure your response with these sections:
        
        # 🎯 Career Roadmap: {job_role}
        
        ## 📚 LEARNING PHASES
        
        ### Phase 1: Foundation (0-3 months)
        - Core concepts and fundamental skills
        - Basic tools and technologies
        - Essential theoretical knowledge
        
        ### Phase 2: Intermediate (3-9 months)
        - Practical skills development
        - Hands-on experience with tools/frameworks
        - Real-world project experience
        
        ### Phase 3: Advanced (9-18 months)
        - Specialized skills and expertise
        - Complex problem-solving abilities
        - Leadership and collaboration skills
        
        ### Phase 4: Expert (18+ months)
        - Industry leadership and innovation
        - Mentoring and knowledge transfer
        - Strategic thinking and decision making
        
        ## 🛠️ ESSENTIAL TECHNICAL SKILLS
        - Programming languages and frameworks
        - Tools and platforms
        - Methodologies and best practices
        - Industry-specific technologies
        
        ## 🎯 CAREER MILESTONES & PROGRESSION
        
        ### Entry Level (0-2 years)
        - Required skills and qualifications
        - Typical responsibilities
        - Expected salary range
        
        ### Mid-Level (2-5 years)
        - Advanced skills needed
        - Leadership responsibilities
        - Career advancement opportunities
        
        ### Senior Level (5+ years)
        - Expert-level expectations
        - Strategic responsibilities
        - Industry influence and recognition
        
        ## 📜 CERTIFICATIONS & CREDENTIALS
        - Industry-recognized certifications
        - Professional development courses
        - Continuing education requirements
        
        ## 💡 SUCCESS TIPS
        - Industry networking strategies
        - Portfolio development advice
        - Interview preparation guidance
        - Continuous learning approaches
        
        Make it specific to {job_role} with current industry trends and requirements.
        Use emojis, bullet points, and clear formatting for readability.
        """
        
        response = client.chat.completions.create(
            model=MODEL_CONFIG["model"],
            messages=[
                {"role": "system", "content": "You are an expert career counselor and industry mentor with deep knowledge across all technical and professional fields. Provide comprehensive, actionable, and current career guidance."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=MODEL_CONFIG["max_tokens"],
            temperature=MODEL_CONFIG["temperature"]
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"❌ Error generating roadmap: {str(e)}. Please check your API key and internet connection."

def get_project_ideas(job_role):
    """Generate comprehensive project ideas using OpenAI API"""
    if not client:
        return "❌ AI Project Generation Currently Unavailable - Please check your OpenAI API key configuration"
    
    try:
        prompt = f"""
        Generate 8-10 comprehensive project ideas for someone learning to become a {job_role}.
        Make them portfolio-worthy and industry-relevant.
        
        For each project, provide:
        
        ## 🎯 PROJECT [Number]: [Project Name]
        
        **📝 Description:** [2-3 sentences explaining the project]
        
        **⚡ Key Skills Developed:**
        - [Skill 1]
        - [Skill 2]
        - [Skill 3]
        
        **🔧 Technologies/Tools:**
        - [Technology 1]
        - [Technology 2]
        - [Technology 3]
        
        **⏱️ Estimated Time:** [X weeks/months]
        
        **📊 Difficulty Level:** [Beginner/Intermediate/Advanced]
        
        **🎁 Portfolio Value:** [Why this project is valuable for portfolio]
        
        **📋 Key Features to Implement:**
        - [Feature 1]
        - [Feature 2]
        - [Feature 3]
        
        **🚀 Extension Ideas:**
        - [How to expand the project further]
        
        ---
        
        Mix projects across difficulty levels:
        - 3-4 Beginner projects (perfect for starting out)
        - 3-4 Intermediate projects (show growing skills)
        - 2-3 Advanced projects (demonstrate expertise)
        
        Make them directly relevant to {job_role} career path and current industry demands.
        """
        
        response = client.chat.completions.create(
            model=MODEL_CONFIG["model"],
            messages=[
                {"role": "system", "content": "You are a senior technical mentor and project architect who designs practical, industry-relevant projects for career development. Focus on projects that build real skills and impressive portfolios."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=MODEL_CONFIG["max_tokens"],
            temperature=MODEL_CONFIG["temperature"]
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"❌ Error generating project ideas: {str(e)}. Please check your API key and internet connection."

def get_learning_resources(job_role):
    """Generate comprehensive learning resources using OpenAI API"""
    if not client:
        return "❌ AI Resource Generation Currently Unavailable - Please check your OpenAI API key configuration"
    
    try:
        prompt = f"""
        Provide comprehensive, up-to-date learning resources for someone wanting to become a {job_role}.
        Focus on high-quality, current resources with practical value.
        
        # 📚 Complete Learning Resource Guide: {job_role}
        
        ## 🎓 ONLINE COURSES & PLATFORMS
        
        ### Free Resources
        - **YouTube Channels:** [Specific channels with subscriber counts and focus areas]
        - **Free Courses:** [Platform names and specific course titles]
        - **Open Courseware:** [University and organization free courses]
        
        ### Premium Platforms
        - **Coursera:** [Specific courses and specializations]
        - **Udemy:** [Highly-rated courses with instructor names]
        - **Pluralsight:** [Learning paths and expert-led courses]
        - **edX:** [University partnerships and MicroMasters programs]
        
        ## 📖 ESSENTIAL BOOKS & DOCUMENTATION
        
        ### Technical Books
        - [Book titles with authors and why they're essential]
        - [Specific chapters or sections to focus on]
        
        ### Official Documentation
        - [Framework and tool documentation links]
        - [Best practices and style guides]
        
        ## 🏆 CERTIFICATION PATHS
        
        ### Entry-Level Certifications
        - [Certification names, providers, and validity]
        - [Estimated study time and costs]
        
        ### Professional Certifications
        - [Advanced certifications for career growth]
        - [Industry recognition and career impact]
        
        ### Specialized Certifications
        - [Niche certifications for specialization]
        - [Emerging technology certifications]
        
        ## 💻 HANDS-ON PRACTICE PLATFORMS
        
        ### Coding Challenges
        - [Platform names with specific challenge types]
        - [Skill levels and progression paths]
        
        ### Sandbox Environments
        - [Practice environments and playgrounds]
        - [Free and paid options]
        
        ### Open Source Contribution
        - [Beginner-friendly projects to contribute to]
        - [How to get started with contributions]
        
        ## 🌐 PROFESSIONAL COMMUNITIES
        
        ### Online Communities
        - [Professional forums and discussion groups]
        - [Discord servers and Slack communities]
        
        ### Professional Networks
        - [LinkedIn groups and professional associations]
        - [Local meetups and networking events]
        
        ### Industry Events
        - [Conferences, workshops, and webinars]
        - [Virtual and in-person networking opportunities]
        
        ## 📰 STAYING CURRENT
        
        ### Industry News & Trends
        - [Blogs and newsletters to follow]
        - [Industry publications and journals]
        
        ### Podcasts
        - [Specific podcast names and why they're valuable]
        - [Episode topics that are most relevant]
        
        ### Social Media & Thought Leaders
        - [Twitter accounts and LinkedIn profiles to follow]
        - [Industry influencers and their areas of expertise]
        
        ## 💡 LEARNING STRATEGY
        - [Recommended learning path and sequence]
        - [Time allocation and study schedule suggestions]
        - [How to balance theory with practical application]
        
        Focus on resources that are current, reputable, and directly applicable to {job_role}.
        Include both free and paid options with clear value propositions.
        """
        
        response = client.chat.completions.create(
            model=MODEL_CONFIG["model"],
            messages=[
                {"role": "system", "content": "You are an educational consultant and learning strategist with expertise in curating high-quality, current learning resources across all technical and professional domains. Provide comprehensive, actionable guidance."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=MODEL_CONFIG["max_tokens"],
            temperature=MODEL_CONFIG["temperature"]
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"❌ Error generating learning resources: {str(e)}. Please check your API key and internet connection."

