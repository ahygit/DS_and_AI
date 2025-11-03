"""
LinkedIn Profile Test Data Creator
Creates sample LinkedIn profile data for testing
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from main import store_resume_vectors

def create_sample_linkedin_profiles():
    """Create sample LinkedIn profile data"""
    
    sample_profiles = [
        {
            "source_id": "elon_musk_linkedin",
            "source_type": "linkedin",
            "content": """
            Elon Musk
            CEO at Tesla, SpaceX, X (Twitter)
            Austin, Texas, United States

            About
            Entrepreneur and business magnate focused on advancing sustainable energy and space exploration. 
            CEO of Tesla, the world's most valuable automaker focused on accelerating sustainable transport and energy. 
            Founder and CEO of SpaceX, developing technologies to make life multiplanetary.
            Owner of X (formerly Twitter), working to create an everything app.

            Experience
            
            CEO & Product Architect
            Tesla · Full-time
            Oct 2008 - Present · 16 yrs 1 mo
            Palo Alto, California, United States
            Leading the world's transition to sustainable energy through electric vehicles, energy storage, and solar panels.
            - Scaled Tesla from startup to world's most valuable automaker ($800B+ market cap)
            - Launched Model S, 3, X, Y with industry-leading range and performance
            - Built global Supercharger network with 50,000+ charging stations
            - Achieved 1.8M+ vehicle deliveries in 2023

            Founder, CEO & Chief Engineer
            SpaceX · Full-time
            May 2002 - Present · 22 yrs 6 mos
            Hawthorne, California, United States
            Designing, manufacturing and launching advanced rockets and spacecraft.
            - First private company to send humans to International Space Station
            - Developed reusable Falcon 9 rockets, reducing launch costs by 90%
            - Created Starship for Mars colonization missions
            - Launched 5,000+ Starlink satellites for global internet coverage

            Owner & CTO
            X (Twitter) · Full-time
            Oct 2022 - Present · 2 yrs 1 mo
            San Francisco, California, United States
            Acquired Twitter for $44 billion and rebranded to X.
            - Implementing vision for "everything app" combining social media, payments, commerce
            - Reduced content moderation team while maintaining platform safety
            - Introduced X Premium subscription service

            Education
            University of Pennsylvania - The Wharton School
            Bachelor of Science in Economics · (1992 - 1997)

            University of Pennsylvania
            Bachelor of Arts in Physics · (1992 - 1997)

            Skills
            Entrepreneurship · Strategic Planning · Product Development · Aerospace Engineering
            Electric Vehicles · Renewable Energy · Software Engineering · Manufacturing
            Leadership · Innovation · Space Technology · Artificial Intelligence
            """
        },
        {
            "source_id": "satya_nadella_linkedin", 
            "source_type": "linkedin",
            "content": """
            Satya Nadella
            Chairman and CEO at Microsoft
            Redmond, Washington, United States

            About
            Chairman and CEO of Microsoft, focused on empowering every person and organization 
            on the planet to achieve more. Leading Microsoft's transformation to a cloud-first, 
            mobile-first world with AI at the center of everything we do.

            Experience
            
            Chairman and Chief Executive Officer
            Microsoft · Full-time
            Feb 2014 - Present · 10 yrs 9 mos
            Redmond, Washington, United States
            Leading Microsoft's mission to empower every person and organization to achieve more.
            - Grew Microsoft market cap from $300B to $3+ trillion under leadership
            - Transformed Microsoft to cloud-first strategy with Azure becoming #2 cloud platform
            - Launched Microsoft 365, Teams, and AI-powered Copilot across products
            - Achieved record revenues of $200+ billion annually

            Executive Vice President, Cloud and Enterprise
            Microsoft · Full-time
            Jul 2013 - Feb 2014 · 8 mos
            Led the transformation of Microsoft's enterprise services including Windows Server, 
            System Center, SQL Server, and Microsoft Azure.

            Senior Vice President, R&D
            Microsoft Online Services Division · Full-time
            Mar 2011 - Jul 2013 · 2 yrs 5 mos
            Responsible for the company's Online Services Division including Bing search engine.

            Vice President
            Microsoft Business Division · Full-time
            Jan 2007 - Mar 2011 · 4 yrs 3 mos
            Led Microsoft Office division including Office 365 cloud transition.

            Education
            University of Chicago Booth School of Business
            Master of Business Administration (MBA) · (1994 - 1996)

            University of Wisconsin-Milwaukee
            Master of Science in Computer Science · (1988 - 1990)

            Manipal Institute of Technology
            Bachelor of Engineering in Electrical Engineering · (1984 - 1988)

            Skills
            Cloud Computing · Artificial Intelligence · Leadership · Strategic Planning
            Enterprise Software · Digital Transformation · Product Management
            Software Engineering · Business Development · Innovation Management
            """
        }
    ]
    
    print("Creating sample LinkedIn profile data...")
    
    for profile in sample_profiles:
        try:
            chunks_processed = store_resume_vectors(
                text=profile["content"],
                source_id=profile["source_id"],
                source_type=profile["source_type"]
            )
            print(f"✅ Processed {profile['source_id']}: {chunks_processed} chunks")
        except Exception as e:
            print(f"❌ Error processing {profile['source_id']}: {str(e)}")
    
    print("\nSample LinkedIn profile data creation completed!")
    print("\nYou can now test the application with these questions:")
    print("- What companies has Elon Musk founded?")
    print("- Tell me about Satya Nadella's education background")
    print("- What is Elon's experience with SpaceX?")
    print("- How did Satya transform Microsoft?")
    print("- Compare the leadership styles of both executives")

if __name__ == "__main__":
    create_sample_linkedin_profiles()