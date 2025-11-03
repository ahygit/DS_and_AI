"""
Sample resume processing script for testing the resume analyzer
Creates sample resume data for testing purposes
"""

import os
import sys
import uuid
from pathlib import Path

# Add the app directory to the Python path
sys.path.append(str(Path(__file__).parent.parent / "app"))

from main import store_resume_vectors, ensure_collection, embed

def create_sample_resumes():
    """Create sample resume data for testing"""
    
    sample_resumes = [
        {
            "source_id": "john_doe_software",
            "source_type": "resume",
            "content": """
            John Doe
            Senior Software Engineer
            Email: john.doe@email.com
            Phone: (555) 123-4567
            LinkedIn: linkedin.com/in/johndoe

            PROFESSIONAL SUMMARY
            Experienced Senior Software Engineer with 8+ years of expertise in full-stack development, 
            cloud architecture, and team leadership. Proven track record of delivering scalable 
            applications using Python, JavaScript, and AWS services.

            TECHNICAL SKILLS
            - Programming Languages: Python, JavaScript, TypeScript, Java, C++
            - Frameworks: React, Node.js, Django, Flask, Express.js
            - Cloud Platforms: AWS (EC2, S3, Lambda, RDS), Azure, Google Cloud
            - Databases: PostgreSQL, MongoDB, Redis, DynamoDB
            - DevOps: Docker, Kubernetes, Jenkins, GitHub Actions
            - Machine Learning: TensorFlow, PyTorch, Scikit-learn

            PROFESSIONAL EXPERIENCE

            Senior Software Engineer | TechCorp Inc. | 2020 - Present
            - Led development of microservices architecture serving 2M+ users
            - Implemented CI/CD pipelines reducing deployment time by 60%
            - Mentored 5 junior developers and conducted code reviews
            - Built RESTful APIs using Python/Django with 99.9% uptime
            - Optimized database queries resulting in 40% performance improvement

            Software Engineer | StartupXYZ | 2018 - 2020
            - Developed React-based frontend applications with responsive design
            - Created automated testing suites achieving 90% code coverage
            - Collaborated with cross-functional teams in Agile environment
            - Implemented real-time data processing using Apache Kafka

            Junior Developer | WebSolutions Ltd. | 2016 - 2018
            - Built customer-facing web applications using JavaScript and PHP
            - Participated in requirements gathering and technical design sessions
            - Fixed bugs and implemented feature requests

            EDUCATION
            Bachelor of Science in Computer Science
            University of Technology | 2012 - 2016
            GPA: 3.8/4.0

            CERTIFICATIONS
            - AWS Certified Solutions Architect
            - Certified Kubernetes Administrator (CKA)
            - Scrum Master Certification

            PROJECTS
            - E-commerce Platform: Built scalable e-commerce solution handling 100K+ transactions
            - Data Analytics Dashboard: Created real-time analytics platform using React and D3.js
            - Machine Learning Model: Developed recommendation system improving user engagement by 25%
            """
        },
        {
            "source_id": "sarah_smith_marketing",
            "source_type": "resume",
            "content": """
            Sarah Smith
            Marketing Manager
            Email: sarah.smith@email.com
            Phone: (555) 987-6543

            PROFESSIONAL SUMMARY
            Results-driven Marketing Manager with 6+ years of experience in digital marketing, 
            brand management, and campaign optimization. Expertise in data-driven marketing 
            strategies that drive customer acquisition and revenue growth.

            CORE COMPETENCIES
            - Digital Marketing Strategy
            - Social Media Management
            - Content Marketing & SEO
            - Email Marketing Automation
            - Google Analytics & Data Analysis
            - Brand Management
            - Campaign Optimization
            - Marketing Automation Tools (HubSpot, Marketo)

            PROFESSIONAL EXPERIENCE

            Marketing Manager | GrowthCorp | 2021 - Present
            - Increased website traffic by 150% through SEO optimization and content strategy
            - Managed $500K annual marketing budget across multiple channels
            - Led rebranding initiative resulting in 30% increase in brand recognition
            - Implemented marketing automation workflows increasing lead conversion by 45%
            - Coordinated cross-channel campaigns generating $2M in additional revenue

            Digital Marketing Specialist | BrandBuilders | 2019 - 2021
            - Developed and executed social media strategies across platforms
            - Created content calendar and managed influencer partnerships
            - Optimized PPC campaigns achieving 25% reduction in cost-per-acquisition
            - Analyzed marketing performance metrics and prepared monthly reports

            Marketing Coordinator | LocalBiz Agency | 2018 - 2019
            - Assisted in campaign planning and execution for B2B clients
            - Managed social media accounts with 50K+ followers
            - Created marketing materials and coordinated trade show participation

            EDUCATION
            Bachelor of Arts in Marketing
            State University | 2014 - 2018
            Magna Cum Laude, GPA: 3.7/4.0

            CERTIFICATIONS
            - Google Analytics Certified
            - Google Ads Certified
            - HubSpot Content Marketing Certification
            - Facebook Blueprint Certification

            ACHIEVEMENTS
            - Increased organic search rankings for 20+ keywords to first page
            - Grew email subscriber list from 5K to 25K in 18 months
            - Won "Marketing Campaign of the Year" award in 2022
            """
        }
    ]
    
    print("Creating sample resume data...")
    
    for resume in sample_resumes:
        try:
            chunks_processed = store_resume_vectors(
                text=resume["content"],
                source_id=resume["source_id"],
                source_type=resume["source_type"]
            )
            print(f"✅ Processed {resume['source_id']}: {chunks_processed} chunks")
        except Exception as e:
            print(f"❌ Error processing {resume['source_id']}: {str(e)}")
    
    print("\nSample resume data creation completed!")
    print("\nYou can now test the application with these sample questions:")
    print("- What is John Doe's experience with cloud platforms?")
    print("- Tell me about Sarah Smith's marketing achievements")
    print("- What programming languages does John know?")
    print("- How much marketing budget did Sarah manage?")

if __name__ == "__main__":
    create_sample_resumes()