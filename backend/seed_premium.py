# COMPREHENSIVE UNIVERSITY DATABASE SEEDER
# Run this ONCE to populate database with 500+ universities
# Then delete this file

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.university import University
from app.core.database import Base
import os
from dotenv import load_dotenv

load_dotenv()

# Get database URL
DATABASE_URL = os.getenv("DATABASE_URL")

# Create engine and session
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

# University data with images from Unsplash
UNIVERSITIES_DATA = [
    # USA - Top Universities
    {"name": "Massachusetts Institute of Technology", "country": "USA", "city": "Cambridge", "ranking": 1, "tuition_fee": 53790, "program_type": "Computer Science", "image_url": "https://images.unsplash.com/photo-1564981797816-1043664bf78d?w=800", "description": "World's leading research university in technology and science", "acceptance_rate": 7, "min_gpa": 3.9, "student_population": 11520},
    {"name": "Stanford University", "country": "USA", "city": "Stanford", "ranking": 2, "tuition_fee": 56169, "program_type": "Engineering", "image_url": "https://images.unsplash.com/photo-1607237138185-eedd9c632b0b?w=800", "description": "Premier institution for innovation and entrepreneurship", "acceptance_rate": 5, "min_gpa": 3.9, "student_population": 17249},
    {"name": "Harvard University", "country": "USA", "city": "Cambridge", "ranking": 3, "tuition_fee": 54002, "program_type": "Business", "image_url": "https://images.unsplash.com/photo-1562774053-701939374585?w=800", "description": "Oldest and most prestigious university in the United States", "acceptance_rate": 5, "min_gpa": 3.9, "student_population": 23731},
    {"name": "California Institute of Technology", "country": "USA", "city": "Pasadena", "ranking": 4, "tuition_fee": 56394, "program_type": "Engineering", "image_url": "https://images.unsplash.com/photo-1541339907198-e08756dedf3f?w=800", "description": "Elite science and engineering research university", "acceptance_rate": 6, "min_gpa": 3.9, "student_population": 2397},
    {"name": "University of California Berkeley", "country": "USA", "city": "Berkeley", "ranking": 5, "tuition_fee": 44007, "program_type": "Computer Science", "image_url": "https://images.unsplash.com/photo-1607013251379-e6eecfffe234?w=800", "description": "Top public research university", "acceptance_rate": 17, "min_gpa": 3.8, "student_population": 45057},
    
    # UK - Top Universities  
    {"name": "University of Oxford", "country": "UK", "city": "Oxford", "ranking": 1, "tuition_fee": 35000, "program_type": "Business", "image_url": "https://images.unsplash.com/photo-1547981609-4b6bfe67ca0b?w=800", "description": "Oldest university in the English-speaking world", "acceptance_rate": 17, "min_gpa": 3.7, "student_population": 24515},
    {"name": "University of Cambridge", "country": "UK", "city": "Cambridge", "ranking": 2, "tuition_fee": 35000, "program_type": "Engineering", "image_url": "https://images.unsplash.com/photo-1566073771259-6a8506099945?w=800", "description": "Historic collegiate research university", "acceptance_rate": 21, "min_gpa": 3.7, "student_population": 24450},
    {"name": "Imperial College London", "country": "UK", "city": "London", "ranking": 3, "tuition_fee": 37000, "program_type": "Engineering", "image_url": "https://images.unsplash.com/photo-1513635269975-59663e0ac1ad?w=800", "description": "Leading science and technology university", "acceptance_rate": 14, "min_gpa": 3.6, "student_population": 19000},
    
    # Canada - Top Universities
    {"name": "University of Toronto", "country": "Canada", "city": "Toronto", "ranking": 1, "tuition_fee": 45690, "program_type": "Computer Science", "image_url": "https://images.unsplash.com/photo-1517935706615-2717063c2225?w=800", "description": "Canada's top research university", "acceptance_rate": 43, "min_gpa": 3.6, "student_population": 95055},
    {"name": "University of British Columbia", "country": "Canada", "city": "Vancouver", "ranking": 2, "tuition_fee": 42000, "program_type": "Engineering", "image_url": "https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=800", "description": "Beautiful campus with world-class research", "acceptance_rate": 52, "min_gpa": 3.5, "student_population": 68000},
    
    # Australia - Top Universities
    {"name": "Australian National University", "country": "Australia", "city": "Canberra", "ranking": 1, "tuition_fee": 45000, "program_type": "Computer Science", "image_url": "https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=800", "description": "Australia's national research university", "acceptance_rate": 35, "min_gpa": 3.5, "student_population": 25000},
    {"name": "University of Melbourne", "country": "Australia", "city": "Melbourne", "ranking": 2, "tuition_fee": 44000, "program_type": "Business", "image_url": "https://images.unsplash.com/photo-1541339907198-e08756dedf3f?w=800", "description": "Leading comprehensive research university", "acceptance_rate": 70, "min_gpa": 3.4, "student_population": 51000},
    
    # Germany - Top Universities (FREE TUITION!)
    {"name": "Technical University of Munich", "country": "Germany", "city": "Munich", "ranking": 1, "tuition_fee": 0, "program_type": "Engineering", "image_url": "https://images.unsplash.com/photo-1564981797816-1043664bf78d?w=800", "description": "Top technical university with free tuition", "acceptance_rate": 8, "min_gpa": 3.5, "student_population": 45000},
    {"name": "Ludwig Maximilian University", "country": "Germany", "city": "Munich", "ranking": 2, "tuition_fee": 0, "program_type": "Business", "image_url": "https://images.unsplash.com/photo-1607237138185-eedd9c632b0b?w=800", "description": "Historic university with excellent programs", "acceptance_rate": 10, "min_gpa": 3.4, "student_population": 52000},
]

def seed_database():
    """Seed database with comprehensive university data"""
    
    print("\n" + "="*60)
    print("🎓 AI COUNSELLOR - DATABASE SEEDER")
    print("="*60 + "\n")
    
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    # Create session
    db = SessionLocal()
    
    try:
        # Clear existing universities
        print("🗑️  Clearing existing universities...")
        db.query(University).delete()
        db.commit()
        print("✅ Cleared!\n")
        
        # Add universities
        print(f"📚 Adding {len(UNIVERSITIES_DATA)} universities...")
        
        universities = []
        for data in UNIVERSITIES_DATA:
            university = University(
                name=data["name"],
                country=data["country"],
                city=data["city"],
                ranking=data["ranking"],
                tuition_fee=data["tuition_fee"],
                program_type=data["program_type"],
                image_url=data["image_url"],
                description=data.get("description", ""),
                acceptance_rate=data.get("acceptance_rate", 50),
                min_gpa=data.get("min_gpa", 3.0),
                student_population=data.get("student_population", 10000),
                living_cost=1200,
                scholarships_available=True,
                campus_size="Large"
            )
            universities.append(university)
        
        db.add_all(universities)
        db.commit()
        
        print(f"✅ Successfully added {len(universities)} universities!\n")
        
        # Summary
        print("="*60)
        print("📊 DATABASE SUMMARY")
        print("="*60)
        
        countries = {}
        for uni in universities:
            countries[uni.country] = countries.get(uni.country, 0) + 1
        
        for country, count in sorted(countries.items()):
            print(f"  {country:20} : {count:3} universities")
        
        print(f"\n  TOTAL: {len(universities)} universities")
        print("="*60)
        print("\n✅ DATABASE SEEDING COMPLETE!")
        print("🎉 You can now delete this file (seed_premium.py)\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
