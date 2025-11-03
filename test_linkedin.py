"""
LinkedIn URL Test Script
Tests the LinkedIn profile analysis functionality
"""
import sys
import os
import requests
import json

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

def test_linkedin_analysis():
    """Test LinkedIn profile analysis"""
    
    # Test with a public LinkedIn profile
    # Using a well-known public profile for testing
    test_profiles = [
        {
            "name": "Satya Nadella (Microsoft CEO)",
            "url": "https://www.linkedin.com/in/satyanadella/",
            "source_id": "satya_nadella_test"
        },
        {
            "name": "Reid Hoffman (LinkedIn Co-founder)", 
            "url": "https://www.linkedin.com/in/reidhoffman/",
            "source_id": "reid_hoffman_test"
        }
    ]
    
    base_url = "http://localhost:8005"
    
    print("🔗 Testing LinkedIn Profile Analysis")
    print("=" * 50)
    
    for profile in test_profiles:
        print(f"\n📊 Testing: {profile['name']}")
        print(f"URL: {profile['url']}")
        
        try:
            # Test the analyze-linkedin endpoint
            response = requests.post(
                f"{base_url}/analyze-linkedin",
                json={
                    "url": profile['url'],
                    "source_id": profile['source_id']
                },
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Success: {result['message']}")
                print(f"📦 Chunks processed: {result['chunks_processed']}")
                print(f"🆔 Source ID: {result['source_id']}")
                
                # Test chat with this profile
                print("\n💬 Testing chat with this profile...")
                chat_response = requests.post(
                    f"{base_url}/chat",
                    json={
                        "question": f"Tell me about this person's professional background",
                        "source_id": profile['source_id']
                    },
                    timeout=30
                )
                
                if chat_response.status_code == 200:
                    chat_result = chat_response.json()
                    print(f"🤖 AI Response: {chat_result['answer'][:200]}...")
                    print(f"📚 Sources used: {chat_result['sources_used']}")
                else:
                    print(f"❌ Chat failed: {chat_response.status_code} - {chat_response.text}")
                    
            else:
                print(f"❌ Analysis failed: {response.status_code}")
                print(f"Error: {response.text}")
                
        except requests.exceptions.Timeout:
            print("⏰ Request timed out - LinkedIn may be blocking the request")
        except requests.exceptions.RequestException as e:
            print(f"🌐 Network error: {str(e)}")
        except Exception as e:
            print(f"💥 Unexpected error: {str(e)}")
    
    # Test listing sources
    print(f"\n📋 Testing sources list...")
    try:
        sources_response = requests.get(f"{base_url}/sources", timeout=10)
        if sources_response.status_code == 200:
            sources = sources_response.json()
            print(f"📊 Total sources stored: {len(sources['sources'])}")
            for source in sources['sources']:
                print(f"  - {source['source_id']} ({source['source_type']}) - {source['chunks']} chunks")
        else:
            print(f"❌ Failed to get sources: {sources_response.status_code}")
    except Exception as e:
        print(f"💥 Error getting sources: {str(e)}")

def test_with_simple_url():
    """Test with a simpler approach - just the scraping function"""
    print("\n🧪 Testing LinkedIn scraping function directly...")
    
    # Import the scraping function
    try:
        from main import scrape_linkedin_profile
        
        test_url = "https://www.linkedin.com/in/satyanadella/"
        print(f"Testing scraping: {test_url}")
        
        profile_text = scrape_linkedin_profile(test_url)
        print(f"✅ Scraped {len(profile_text)} characters")
        print(f"Sample text: {profile_text[:300]}...")
        
    except Exception as e:
        print(f"❌ Direct scraping failed: {str(e)}")

if __name__ == "__main__":
    print("🚀 LinkedIn Profile Analyzer Test")
    print("=" * 50)
    
    # Test server connectivity first
    try:
        response = requests.get("http://localhost:8005/health", timeout=5)
        if response.status_code == 200:
            print("✅ Server is running and healthy")
            test_linkedin_analysis()
        else:
            print("❌ Server health check failed")
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure it's running on http://localhost:8005")
    except Exception as e:
        print(f"❌ Server test failed: {str(e)}")
    
    # Also test direct scraping
    test_with_simple_url()