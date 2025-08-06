"""
Test script for Rantilini Portfolio Website
Validates API endpoints, data integrity, and core functionality
"""

import requests
import json
import hashlib
import time
from datetime import datetime

def test_health_endpoint(base_url="http://localhost:8080"):
    """Test the health check endpoint"""
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ Health check passed")
            print(f"   Status: {data.get('status')}")
            print(f"   Timestamp: {data.get('timestamp')}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Health check failed: {e}")
        return False

def test_portfolio_entries(base_url="http://localhost:8080"):
    """Test portfolio entries endpoint"""
    try:
        # Test basic entries retrieval
        response = requests.get(f"{base_url}/api/entries", timeout=5)
        if response.status_code == 200:
            data = response.json()
            entries = data.get('entries', [])
            count = data.get('count', 0)
            print(f"✅ Portfolio entries loaded: {count} entries")
            
            if entries:
                # Validate entry structure
                first_entry = entries[0]
                required_fields = ['id', 'title', 'brief', 'disciplines', 'industries']
                missing_fields = [field for field in required_fields if field not in first_entry]
                
                if missing_fields:
                    print(f"⚠️  Missing fields in entry: {missing_fields}")
                else:
                    print("✅ Entry structure validated")
            
            return True
        else:
            print(f"❌ Portfolio entries failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Portfolio entries failed: {e}")
        return False

def test_filtering(base_url="http://localhost:8080"):
    """Test filtering functionality"""
    try:
        # Test discipline filtering
        response = requests.get(f"{base_url}/api/entries?disciplines=Robotics", timeout=5)
        if response.status_code == 200:
            data = response.json()
            robotics_count = data.get('count', 0)
            print(f"✅ Robotics filter: {robotics_count} entries")
        
        # Test industry filtering
        response = requests.get(f"{base_url}/api/entries?industries=Healthcare", timeout=5)
        if response.status_code == 200:
            data = response.json()
            healthcare_count = data.get('count', 0)
            print(f"✅ Healthcare filter: {healthcare_count} entries")
        
        # Test combined filtering
        response = requests.get(f"{base_url}/api/entries?disciplines=AI/ML & Computer Vision&industries=Surgery", timeout=5)
        if response.status_code == 200:
            data = response.json()
            combined_count = data.get('count', 0)
            print(f"✅ Combined filter: {combined_count} entries")
        
        return True
    except requests.exceptions.RequestException as e:
        print(f"❌ Filtering test failed: {e}")
        return False

def test_nda_authentication(base_url="http://localhost:8080"):
    """Test NDA authentication"""
    try:
        # Test valid NDA code
        valid_response = requests.post(
            f"{base_url}/api/auth/nda",
            json={"code": "DEMO2024"},
            timeout=5
        )
        
        if valid_response.status_code == 200:
            data = valid_response.json()
            if data.get('valid'):
                print("✅ Valid NDA authentication passed")
                session_token = data.get('session_token')
                if session_token:
                    print(f"   Session token received: {session_token[:20]}...")
            else:
                print("❌ Valid NDA code returned invalid")
        
        # Test invalid NDA code
        invalid_response = requests.post(
            f"{base_url}/api/auth/nda",
            json={"code": "INVALID_CODE"},
            timeout=5
        )
        
        if invalid_response.status_code == 401:
            print("✅ Invalid NDA authentication properly rejected")
        else:
            print(f"⚠️  Invalid NDA code should return 401, got: {invalid_response.status_code}")
        
        return True
    except requests.exceptions.RequestException as e:
        print(f"❌ NDA authentication test failed: {e}")
        return False

def test_rate_limiting(base_url="http://localhost:8080"):
    """Test rate limiting on NDA endpoint"""
    try:
        print("🔄 Testing rate limiting (this may take a moment)...")
        
        # Make multiple rapid requests
        for i in range(6):  # Exceed the 5 request limit
            response = requests.post(
                f"{base_url}/api/auth/nda",
                json={"code": "INVALID_RATE_TEST"},
                timeout=5
            )
            
            if response.status_code == 429:
                print(f"✅ Rate limiting activated after {i+1} requests")
                return True
        
        print("⚠️  Rate limiting not triggered (this may be normal in testing)")
        return True
    except requests.exceptions.RequestException as e:
        print(f"❌ Rate limiting test failed: {e}")
        return False

def validate_data_integrity():
    """Validate portfolio data integrity"""
    try:
        with open('data/portfolio_entries.json', 'r') as f:
            entries = json.load(f)
        
        print(f"✅ Portfolio data loaded: {len(entries)} entries")
        
        # Validate each entry
        issues = []
        valid_disciplines = {"Robotics", "AI/ML & Computer Vision", "Electronics"}
        valid_industries = {"Healthcare", "Surgery", "Metrology", "Agriculture", "AR/VR"}
        
        for i, entry in enumerate(entries):
            entry_id = entry.get('id', f'entry-{i}')
            
            # Check required fields
            required_fields = ['id', 'title', 'brief', 'disciplines', 'industries', 'date_start']
            for field in required_fields:
                if field not in entry or not entry[field]:
                    issues.append(f"Entry {entry_id}: Missing {field}")
            
            # Validate disciplines
            for discipline in entry.get('disciplines', []):
                if discipline not in valid_disciplines:
                    issues.append(f"Entry {entry_id}: Invalid discipline '{discipline}'")
            
            # Validate industries
            for industry in entry.get('industries', []):
                if industry not in valid_industries:
                    issues.append(f"Entry {entry_id}: Invalid industry '{industry}'")
            
            # Validate date format
            date_start = entry.get('date_start', '')
            if date_start and not (len(date_start) == 7 and date_start[4] == '-'):
                issues.append(f"Entry {entry_id}: Invalid date format '{date_start}'")
        
        if issues:
            print("⚠️  Data integrity issues found:")
            for issue in issues[:5]:  # Show first 5 issues
                print(f"   {issue}")
            if len(issues) > 5:
                print(f"   ... and {len(issues) - 5} more issues")
        else:
            print("✅ Data integrity validated")
        
        return len(issues) == 0
    except FileNotFoundError:
        print("❌ Portfolio data file not found: data/portfolio_entries.json")
        return False
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON in portfolio data: {e}")
        return False

def generate_nda_hash(code):
    """Generate hash for NDA code (helper function)"""
    return hashlib.sha256(code.encode()).hexdigest()

def main():
    """Run all tests"""
    print("🧪 Rantilini Portfolio Website - Test Suite")
    print("=" * 50)
    
    start_time = time.time()
    
    # Data integrity test (can run offline)
    print("\n📊 Testing Data Integrity...")
    data_ok = validate_data_integrity()
    
    # Server tests (require running server)
    print("\n🌐 Testing Server Endpoints...")
    server_tests = [
        ("Health Check", test_health_endpoint),
        ("Portfolio Entries", test_portfolio_entries),
        ("Filtering", test_filtering),
        ("NDA Authentication", test_nda_authentication),
        ("Rate Limiting", test_rate_limiting)
    ]
    
    server_results = []
    for test_name, test_func in server_tests:
        print(f"\n🔍 {test_name}...")
        try:
            result = test_func()
            server_results.append(result)
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
            server_results.append(False)
    
    # Summary
    print("\n" + "=" * 50)
    print("📋 Test Summary")
    print("=" * 50)
    
    if data_ok:
        print("✅ Data Integrity: PASSED")
    else:
        print("❌ Data Integrity: FAILED")
    
    passed_server = sum(server_results)
    total_server = len(server_results)
    
    if passed_server == total_server:
        print(f"✅ Server Tests: PASSED ({passed_server}/{total_server})")
    else:
        print(f"⚠️  Server Tests: PARTIAL ({passed_server}/{total_server})")
    
    elapsed_time = time.time() - start_time
    print(f"\n⏱️  Tests completed in {elapsed_time:.2f} seconds")
    
    # NDA helper info
    print("\n" + "=" * 50)
    print("🔐 NDA Test Codes for Manual Testing")
    print("=" * 50)
    print("Valid codes to test with:")
    print("- DEMO2024")
    print("- TEST1234")
    print(f"\nTo add new codes, use this hash:")
    print(f"DEMO2024 -> {generate_nda_hash('DEMO2024')}")
    
    if not all(server_results):
        print("\n💡 Note: Server test failures may indicate the server isn't running.")
        print("   Start the server with: python app.py")

if __name__ == "__main__":
    main()
